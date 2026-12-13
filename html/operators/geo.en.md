# Geometry and coordinates

Geometry and coordinates — the GeographicLib C, H3, minmea, rtree.c and Shapelib libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo`.

Choose the representation that fits the task: geographic coordinates, grid cells, indexed rectangles or file geometry. H3 accepts angles in radians; ellipsoidal geodesic operations use degrees and distances in meters.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| GeographicLib C | [Help](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2) · [Example](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L2042) | Solve direct and inverse geodesic problems on an initialized ellipsoid; distances are meters and angular inputs are degrees. |
| H3 | [Help](../../docs/core_catalog/bindings/geospatial_h3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/geospatial_h3.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L2664) | H3 indexes locations on a hierarchical hexagonal grid; its coordinate API uses radians. |
| minmea | [Help](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2) · [Example](../../docs/core_catalog/bindings/help/geospatial_minmea.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L3746) | Parse NMEA navigation messages and convert the parser fixed-point values to native floating point. |
| rtree.c | [Help](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2) · [Example](../../docs/core_catalog/bindings/help/geospatial_rtree.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L4182) | Index axis-aligned rectangles and query their intersections; tree ownership is separate from application item ownership. |
| Shapelib | [Help](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L4471) | Read and write shapefiles and their DBF attribute tables through explicit handles. |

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

- [`geo\radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2814)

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

  **Call shape [`radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2814):**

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

  **C implementation:** [latLng.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-109)

  Source: [h3api.h.in:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-364) · [LMX adapter: geo.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2809) · [edge.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_18a4a69943cea89d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:364 (h3: radsToDegs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-364) · [LMX adapter: geo.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2809)

- [`geo\degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2805)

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

  **Call shape [`degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2805):**

  ```lm2
  geo\h3\degsToRads(input_degrees)
  ```

  **C implementation:** [latLng.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-101)

  Source: [h3api.h.in:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-356) · [LMX adapter: geo.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2800) · [index.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_3932e2695b69a859).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:356 (h3: degsToRads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-356) · [LMX adapter: geo.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2800)

- [`geo\cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3165)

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

  **Call shape [`cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3165):**

  ```lm2
  geo\h3\cellToLatLng(input_h3 input_g)
  ```

  **C implementation:** [h3Index.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1195)

  Source: [h3api.h.in:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-243) · [LMX adapter: geo.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3158) · [index.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_a55975fb79c71cfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:243 (h3: cellToLatLng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-243) · [LMX adapter: geo.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3158)

- [`geo\geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2096)

  Solve the direct geodesic problem.

  **Upstream example:**

  ```c
     struct geod_geodesic g;
     double lat, lon;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_direct(&g, 40.64, -73.78, 45.0, 10e6, &lat, &lon, 0);
     printf("%.5f %.5f\n", lat, lon);
  ```

  **Call shape [`geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2096):**

  ```lm2
  geo\geodesic\geod_direct(input_g input_lat1 input_lon1 input_azi1 input_s12 input_plat2 input_plon2 input_pazi2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  g must have been initialized with a call to geod_init().  `lat1`
  should be in the range [−90°, 90°].  The values of `lon2`
  and `azi2` returned are in the range [−180°, 180°].  Any of
  the "return" arguments `plat2`, etc., may be replaced by 0, if you do not
  need some quantities computed.

  If either point is at a pole, the azimuth is defined by keeping the
  longitude fixed, writing `lat` = ±(90° − ε), and
  taking the limit ε → 0+.  An arc length greater that 180°
  signifies a geodesic which is not a shortest path.  (For a prolate
  ellipsoid, an additional condition is necessary for a shortest path: the
  longitudinal extent must not exceed of 180°.)

  Example, determine the point 10000 km NE of JFK:
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-692)

  Source: [geodesic.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-147) · [LMX adapter: geo.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2076) · [geodesic.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-183) · [LMX adapter: geo.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2076)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_0c21c2a7b33f129b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:183 (geodesic: geod_direct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-183) · [LMX adapter: geo.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2076)

- [`geo\geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2438)

  Initialize a geod_geodesicline object in terms of the direct geodesic problem.

  **Call shape [`geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2438):**

  ```lm2
  geo\geodesic\geod_directline(input_l input_g input_lat1 input_lon1 input_azi1 input_s12 input_caps)
  ```

  **C implementation:** [geodesic.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-438)

  Source: [geodesic.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-354) · [LMX adapter: geo.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2416) · [geodesic.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-375) · [LMX adapter: geo.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2416)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_56093e955659ac4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:375 (geodesic: geod_directline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-375) · [LMX adapter: geo.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2416)

- [`geo\geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2194)

  The general direct geodesic problem.

  **Result:** `a12` arc length from point 1 to point 2 (degrees).

  **Call shape [`geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2194):**

  ```lm2
  geo\geodesic\geod_gendirect(input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  g must have been initialized with a call to geod_init().  `lat1`
  should be in the range [−90°, 90°].  The function value \e
  a12 equals `s12_a12` if `flags` & ::GEOD_ARCMODE.  Any of the "return"
  arguments, `plat2`, etc., may be replaced by 0, if you do not need some
  quantities computed.

  With `flags` & ::GEOD_LONG_UNROLL bit set, the longitude is "unrolled" so
  that the quantity `lon2` − `lon1` indicates how many times and in
  what sense the geodesic encircles the ellipsoid.
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-668)

  Source: [geodesic.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-187) · [LMX adapter: geo.lm2:2159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2159) · [geodesic.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-225) · [LMX adapter: geo.lm2:2159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2159)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_ff5d23aa23cd4fa2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:225 (geodesic: geod_gendirect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-225) · [LMX adapter: geo.lm2:2159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2159)

- [`geo\geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2495)

  Initialize a geod_geodesicline object in terms of the direct geodesic problem specified in terms of either distance or arc length.

  **Call shape [`geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2495):**

  ```lm2
  geo\geodesic\geod_gendirectline(input_l input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_caps)
  ```

  **C implementation:** [geodesic.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-429)

  Source: [geodesic.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-381) · [LMX adapter: geo.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2469) · [geodesic.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-406) · [LMX adapter: geo.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2469)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_a095513452939bb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:406 (geodesic: geod_gendirectline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-406) · [LMX adapter: geo.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2469)

- [`geo\geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2154)

  The general inverse geodesic calculation.

  **Result:** `a12` arc length from point 1 to point 2 (degrees).

  **Call shape [`geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2154):**

  ```lm2
  geo\geodesic\geod_geninverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  g must have been initialized with a call to geod_init().  `lat1` and
  lat2 should be in the range [−90°, 90°].  Any of the
  "return" arguments `ps12`, etc., may be replaced by 0, if you do not need
  some quantities computed.
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1054)

  Source: [geodesic.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-276) · [LMX adapter: geo.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2125) · [geodesic.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-303) · [LMX adapter: geo.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_526003efb9fc7595).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:303 (geodesic: geod_geninverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-303) · [LMX adapter: geo.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2125)

- [`geo\geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2381)

  The general position function.

  **Result:** `a12` arc length from point 1 to point 2 (degrees).

  **Upstream example:**

  ```c
     struct geod_geodesic g;
     struct geod_geodesicline l;
     double lat[101], lon[101];
     int i;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_inverseline(&l, &g, 40.64, -73.78, 1.36, 103.99,
                      GEOD_LATITUDE | GEOD_LONGITUDE);
     for (i = 0; i <= 100; ++i) {
       geod_genposition(&l, GEOD_ARCMODE, i * l.a13 * 0.01,
                        lat + i, lon + i, 0, 0, 0, 0, 0, 0);
       printf("%.5f %.5f\n", lat[i], lon[i]);
     }
  ```

  **Call shape [`geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2381):**

  ```lm2
  geo\geodesic\geod_genposition(input_l input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  l must have been initialized with a call to geod_lineinit() with \e
  caps |= ::GEOD_DISTANCE_IN.  The value `azi2` returned is in the range
  [−180°, 180°].  Any of the "return" arguments `plat2`,
  etc., may be replaced by 0, if you do not need some quantities
  computed.  Requesting a value which `l` is not capable of computing
  is not an error; the corresponding argument will not be altered.

  With `flags` & ::GEOD_LONG_UNROLL bit set, the longitude is "unrolled" so
  that the quantity `lon2` − `lon1` indicates how many times and in
  what sense the geodesic encircles the ellipsoid.

  Example, compute way points between JFK and Singapore Changi Airport using
  geod_genposition().  In this example, the points are evenly spaced in arc
  length (and so only approximately equally spaced in distance).  This is
  faster than using geod_position() and would be appropriate if drawing the
  path on a map.
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-445)

  Source: [geodesic.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-486) · [LMX adapter: geo.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2344) · [geodesic.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-550) · [LMX adapter: geo.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2344)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_d523970b980f6516).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:550 (geodesic: geod_genposition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-550) · [LMX adapter: geo.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2344)

- [`geo\geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2537)

  Specify position of point 3 in terms of either distance or arc length.

  **Call shape [`geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2537):**

  ```lm2
  geo\geodesic\geod_gensetdistance(input_l input_flags input_s13_a13)
  ```

  **C implementation:** [geodesic.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-655)

  Source: [geodesic.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-569) · [LMX adapter: geo.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2523) · [geodesic.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-584) · [LMX adapter: geo.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2523)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_6d51b443b7581cfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:584 (geodesic: geod_gensetdistance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-584) · [LMX adapter: geo.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2523)

- [`geo\geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2396)

  Initialize a geod_geodesic object.

  **Upstream usage excerpt:**

  ```c
  int main(void) {
    double a = 6378137, f = 1/298.257223563; /* WGS84 */
    double lat1, lon1, azi1, lat2, lon2, azi2, s12;
    struct geod_geodesic g;

    geod_init(&g, a, f);
    while (scanf("%lf %lf %lf %lf", &lat1, &lon1, &azi1, &s12) == 4) {
      geod_direct(&g, lat1, lon1, azi1, s12, &lat2, &lon2, &azi2);
      printf("%.15f %.15f %.15f\n", lat2, lon2, azi2);
    }
    return 0;
  }
  ```

  Supply numeric strings on standard input. The source comment lists supported formats. Example license — MIT.

  **Call shape [`geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2396):**

  ```lm2
  geo\geodesic\geod_init(input_g input_a input_f)
  ```

  **C implementation:** [geodesic.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-302)

  Source: [geodesic.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-138) · [LMX adapter: geo.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2386) · [geodesic.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-145) · [LMX adapter: geo.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2386)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_aa25a8704ef3bb24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:145 (geodesic: geod_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-145) · [LMX adapter: geo.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2386)

- [`geo\geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2120)

  Solve the inverse geodesic problem.

  **Upstream example:**

  ```c
     struct geod_geodesic g;
     double s12;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, 0, 0);
     printf("%.3f\n", s12);
  ```

  **Call shape [`geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2120):**

  ```lm2
  geo\geodesic\geod_inverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  g must have been initialized with a call to geod_init().  `lat1` and
  lat2 should be in the range [−90°, 90°].  The values of
  azi1 and `azi2` returned are in the range [−180°, 180°].
  Any of the "return" arguments, `ps12`, etc., may be replaced by 0, if you
  do not need some quantities computed.

  If either point is at a pole, the azimuth is defined by keeping the
  longitude fixed, writing `lat` = ±(90° − ε), and
  taking the limit ε → 0+.

  The solution to the inverse problem is found using Newton's method.  If
  this fails to converge (this is very unlikely in geodetic applications
  but does occur for very eccentric ellipsoids), then the bisection method
  is used to refine the solution.

  Example, determine the distance between JFK and Singapore Changi Airport:
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1085)

  Source: [geodesic.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-233) · [LMX adapter: geo.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2100) · [geodesic.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-271) · [LMX adapter: geo.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2100)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_1ddf2392ac9cac68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:271 (geodesic: geod_inverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-271) · [LMX adapter: geo.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2100)

  <a id="scenario-geodesic-equator-roundtrip"></a>
  **An equatorial distance and its reverse calculation**

  On the WGS84 ellipsoid, take equatorial points at longitudes 0° and 1°. The inverse geodesic problem finds their distance and initial direction. Feed both into the direct problem to reconstruct the second point.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/geo.lm2"
  include: "../bindings/math.lm2"

  GeodesicEquatorRoundtrip:
      return: int
      run:
          geo\geodesic\struct_geod_geodesic: earth
          double: distance := 0.0
          double: bearing := 0.0
          double: endBearing := 0.0
          double: latitude := 0.0
          double: longitude := 0.0
          geo\geod_init(@earth 6378137.0 1.0 / 298.257223563)
          geo\geod_inverse(@earth 0.0 0.0 0.0 1.0 @distance @bearing @endBearing)
          Standard\assert(math\fabs(distance - 111319.49079327357) < 1e-6)
          Standard\assert(math\fabs(bearing - 90.0) < 1e-12)
          geo\geod_direct(@earth 0.0 0.0 bearing distance @latitude @longitude @endBearing)
          Standard\assert(math\fabs(latitude) < 1e-12)
          Standard\assert(math\fabs(longitude - 1.0) < 1e-12)
          Standard\puts("equatorial distance = 111319.491 m; endpoint = (0, 1)")
          return: 0
  ```

  The distance is approximately 111,319.491 m and the initial direction is 90°, due east. The direct calculation returns latitude 0° and longitude 1°.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-equator-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-equator-roundtrip.lm3&lang=en&ref=main#line-1)

- [`geo\geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2464)

  Initialize a geod_geodesicline object in terms of the inverse geodesic problem.

  **Call shape [`geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2464):**

  ```lm2
  geo\geodesic\geod_inverseline(input_l input_g input_lat1 input_lon1 input_lat2 input_lon2 input_caps)
  ```

  **C implementation:** [geodesic.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1068)

  Source: [geodesic.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-412) · [LMX adapter: geo.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2442) · [geodesic.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-432) · [LMX adapter: geo.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2442)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_ca37107106eb5591).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:432 (geodesic: geod_inverseline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-432) · [LMX adapter: geo.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2442)

- [`geo\geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2518)

  Initialize a geod_geodesicline object.

  **Call shape [`geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2518):**

  ```lm2
  geo\geodesic\geod_lineinit(input_l input_g input_lat1 input_lon1 input_azi1 input_caps)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  g must have been initialized with a call to geod_init().  `lat1`
  should be in the range [−90°, 90°].

  The ::geod_mask values are:
  - `caps` |= ::GEOD_LATITUDE for the latitude `lat2`; this is
  added automatically,
  - `caps` |= ::GEOD_LONGITUDE for the latitude `lon2`,
  - `caps` |= ::GEOD_AZIMUTH for the latitude `azi2`; this is
  added automatically,
  - `caps` |= ::GEOD_DISTANCE for the distance `s12`,
  - `caps` |= ::GEOD_REDUCEDLENGTH for the reduced length `m12`,
  - `caps` |= ::GEOD_GEODESICSCALE for the geodesic scales `M12`
  and `M21`,
  - `caps` |= ::GEOD_AREA for the area `S12`,
  - `caps` |= ::GEOD_DISTANCE_IN permits the length of the
  geodesic to be given in terms of `s12`; without this capability the
  length can only be specified in terms of arc length.
  .
  A value of `caps` = 0 is treated as ::GEOD_LATITUDE | ::GEOD_LONGITUDE |
  ::GEOD_AZIMUTH | ::GEOD_DISTANCE_IN (to support the solution of the
  "standard" direct problem).

  When initialized by this function, point 3 is undefined (l->s13 = l->a13 =
  NaN).
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-419)

  Source: [geodesic.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-310) · [LMX adapter: geo.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2500) · [geodesic.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-349) · [LMX adapter: geo.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2500)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_7596259e58406e18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:349 (geodesic: geod_lineinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-349) · [LMX adapter: geo.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2500)

- [`geo\geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2302)

  Add an edge to the polygon or polyline.

  **Call shape [`geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2302):**

  ```lm2
  geo\geodesic\geod_polygon_addedge(input_g input_p input_azi input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  g and `p` must have been initialized with calls to geod_init() and
  geod_polygon_init(), respectively.  The same `g` must be used for all the
  points and edges in a polygon.  This does nothing if no points have been
  added yet.  The `lat` and `lon` fields of `p` give the location of the
  new vertex.
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1847)

  Source: [geodesic.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-637) · [LMX adapter: geo.lm2:2290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2290) · [geodesic.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-653) · [LMX adapter: geo.lm2:2290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2290)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_27244952222eeab7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:653 (geodesic: geod_polygon_addedge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-653) · [LMX adapter: geo.lm2:2290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2290)

- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2318)

  Add a point to the polygon or polyline.

  **Upstream usage excerpt:**

  ```c
    struct geod_polygon p;
    geod_init(&g, a, f);
    geod_polygon_init(&p, 0);

    while (scanf("%lf %lf", &lat, &lon) == 2)
      geod_polygon_addpoint(&g, &p, lat, lon);
    n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
    printf("%d %.8f %.3f\n", n, P, A);
    return 0;
  }
  ```

  Supply numeric strings on standard input. The source comment lists supported formats. Example license — MIT.

  **Call shape [`geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2318):**

  ```lm2
  geo\geodesic\geod_polygon_addpoint(input_g input_p input_lat input_lon)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  g and `p` must have been initialized with calls to geod_init() and
  geod_polygon_init(), respectively.  The same `g` must be used for all the
  points and edges in a polygon.  `lat` should be in the range
  [−90°, 90°].

  An example of the use of this function is given in the documentation for
  geod_polygon_compute().
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1826)

  Source: [geodesic.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-615) · [LMX adapter: geo.lm2:2306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2306) · [geodesic.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-633) · [LMX adapter: geo.lm2:2306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2306)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_80429e3911b491b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:633 (geodesic: geod_polygon_addpoint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-633) · [LMX adapter: geo.lm2:2306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2306)

- [`geo\geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2569)

  Clear the polygon, allowing a new polygon to be started.

  **Call shape [`geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2569):**

  ```lm2
  geo\geodesic\geod_polygon_clear(input_p)
  ```

  **C implementation:** [geodesic.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1819)

  Source: [geodesic.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-608) · [LMX adapter: geo.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2562) · [geodesic.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-613) · [LMX adapter: geo.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2562)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_d7459d3e8916986e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:613 (geodesic: geod_polygon_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-613) · [LMX adapter: geo.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2562)

- [`geo\geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2285)

  Return the results for a polygon.

  **Result:** the number of points.

  The area and perimeter are accumulated at two times the standard floating
  point precision to guard against the loss of accuracy with many-sided
  polygons.  Arbitrarily complex polygons are allowed.  In the case of
  self-intersecting polygons the area is accumulated "algebraically", e.g.,
  the areas of the 2 loops in a figure-8 polygon will partially cancel.
  There's no need to "close" the polygon by repeating the first vertex.  Set

  **Upstream example:**

  ```c
     double A, P;
     int n;
     struct geod_geodesic g;
     struct geod_polygon p;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_polygon_init(&p, 0);

     geod_polygon_addpoint(&g, &p,  0,  0);
     geod_polygon_addpoint(&g, &p,  0, 90);
     geod_polygon_addpoint(&g, &p, 90,  0);
     n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
     printf("%d %.8f %.3f\n", n, P, A);
  ```

  **Call shape [`geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2285):**

  ```lm2
  geo\geodesic\geod_polygon_compute(input_g input_p input_reverse input_sign input_pA input_pP)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pA or `pP` to zero, if you do not want the corresponding quantity
  returned.

  More points can be added to the polygon after this call.

  Example, compute the perimeter and area of the geodesic triangle with
  vertices (0°N,0°E), (0°N,90°E), (90°N,0°E).
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1868)

  Source: [geodesic.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-657) · [LMX adapter: geo.lm2:2261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2261) · [geodesic.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-702) · [LMX adapter: geo.lm2:2261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2261)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_3b3aaeb3065dffda).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:702 (geodesic: geod_polygon_compute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-702) · [LMX adapter: geo.lm2:2261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2261)

  <a id="scenario-geodesic-spherical-triangle"></a>
  **The area of a spherical triangle**

  On a sphere of radius 6,371 km, form a triangle from equatorial longitudes 0° and 90° and the North Pole. Add its vertices to a polygon; geod_polygon_compute closes the contour and computes its surface area and perimeter.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/geo.lm2"
  include: "../bindings/math.lm2"

  GeodesicSphericalTriangle:
      return: int
      run:
          double: radius := 6371000.0
          double: pi := 3.14159265358979323846
          geo\geodesic\struct_geod_geodesic: sphere
          geo\geodesic\struct_geod_polygon: triangle
          double: area := 0.0
          double: perimeter := 0.0
          geo\geod_init(@sphere radius 0.0)
          geo\geod_polygon_init(@triangle 0)
          geo\geod_polygon_addpoint(@sphere @triangle 0.0 0.0)
          geo\geod_polygon_addpoint(@sphere @triangle 0.0 90.0)
          geo\geod_polygon_addpoint(@sphere @triangle 90.0 0.0)
          geo\geodesic\unsigned_GEOD_DLL: vertices := geo\geod_polygon_compute(@sphere @triangle 0 1 @area @perimeter)
          Standard\assert(vertices = 3)
          Standard\assert(math\fabs(area / (0.5 * pi * radius * radius) - 1.0) < 1e-12)
          Standard\assert(math\fabs(perimeter / (1.5 * pi * radius) - 1.0) < 1e-12)
          Standard\puts("vertices = 3; area = pi*R^2/2; perimeter = 3*pi*R/2")
          return: 0
  ```

  The contour has three vertices and covers one eighth of the sphere, with area πR²/2. Each side is a quarter of a great circle, so the perimeter is 3πR/2.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-spherical-triangle.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-spherical-triangle.lm3&lang=en&ref=main#line-1)

- [`geo\geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2557)

  Initialize a geod_polygon object.

  **Upstream usage excerpt:**

  ```c
    double lat, lon, A, P;
    int n;
    struct geod_geodesic g;
    struct geod_polygon p;
    geod_init(&g, a, f);
    geod_polygon_init(&p, 0);

    while (scanf("%lf %lf", &lat, &lon) == 2)
      geod_polygon_addpoint(&g, &p, lat, lon);
    n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
    printf("%d %.8f %.3f\n", n, P, A);
    return 0;
  }
  ```

  Supply numeric strings on standard input. The source comment lists supported formats. Example license — MIT.

  **Call shape [`geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2557):**

  ```lm2
  geo\geodesic\geod_polygon_init(input_p input_polylinep)
  ```

  **C implementation:** [geodesic.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1814)

  Source: [geodesic.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-587) · [LMX adapter: geo.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2542) · [geodesic.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-606) · [LMX adapter: geo.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2542)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_8080e962e56ab2a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:606 (geodesic: geod_polygon_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-606) · [LMX adapter: geo.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2542)

- [`geo\geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2225)

  Return the results assuming a tentative final test point is added via an azimuth and distance; however, the data for the test point is not saved. This lets you report a running result for the perimeter and area as the user moves the mouse cursor. Ordinary floating point arithmetic is used to accumulate the data for the test point; thus the area and perimeter returned are less accurate than if geod_polygon_addedge() and geod_polygon_compute() are used.

  **Result:** the number of points.
  ********************************************************************

  **Call shape [`geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2225):**

  ```lm2
  geo\geodesic\geod_polygon_testedge(input_g input_p input_azi input_s input_reverse input_sign input_pA input_pP)
  ```

  **C implementation:** [geodesic.c:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1932)

  Source: [geodesic.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-739) · [LMX adapter: geo.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2199) · [geodesic.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-764) · [LMX adapter: geo.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2199)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_9f42006a5ac78ac8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:764 (geodesic: geod_polygon_testedge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-764) · [LMX adapter: geo.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2199)

- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2256)

  Return the results assuming a tentative final test point is added; however, the data for the test point is not saved. This lets you report a running result for the perimeter and area as the user moves the mouse cursor. Ordinary floating point arithmetic is used to accumulate the data for the test point; thus the area and perimeter returned are less accurate than if geod_polygon_addpoint() and geod_polygon_compute() are used.

  **Result:** the number of points.

  **Call shape [`geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2256):**

  ```lm2
  geo\geodesic\geod_polygon_testpoint(input_g input_p input_lat input_lon input_reverse input_sign input_pA input_pP)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  lat should be in the range [−90°, 90°].
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1893)

  Source: [geodesic.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-707) · [LMX adapter: geo.lm2:2229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2229) · [geodesic.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-733) · [LMX adapter: geo.lm2:2229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2229)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_b1ad9400e99ac427).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:733 (geodesic: geod_polygon_testpoint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-733) · [LMX adapter: geo.lm2:2229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2229)

- [`geo\geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2071)

  A simple interface for computing the area of a geodesic polygon.

  **Upstream example:**

  ```c
     double
       lats[] = {-72.9, -71.9, -74.9, -74.3, -77.5, -77.4, -71.7, -65.9, -65.7,
                 -66.6, -66.9, -69.8, -70.0, -71.0, -77.3, -77.9, -74.7},
       lons[] = {-74, -102, -102, -131, -163, 163, 172, 140, 113,
                  88, 59, 25, -4, -14, -33, -46, -61};
     struct geod_geodesic g;
     double A, P;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_polygonarea(&g, lats, lons, (sizeof lats) / (sizeof lats[0]), &A, &P);
     printf("%.0f %.2f\n", A, P);
  ```

  **Call shape [`geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2071):**

  ```lm2
  geo\geodesic\geod_polygonarea(input_g input_lats input_lons input_n input_pA input_pP)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  lats should be in the range [−90°, 90°].

  Arbitrarily complex polygons are allowed.  In the case self-intersecting
  of polygons the area is accumulated "algebraically", e.g., the areas of
  the 2 loops in a figure-8 polygon will partially cancel.  There's no need
  to "close" the polygon by repeating the first vertex.  The area returned
  is signed with counter-clockwise traversal being treated as positive.

  Example, compute the area of Antarctica:
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1974)

  Source: [geodesic.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-770) · [LMX adapter: geo.lm2:2055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2055) · [geodesic.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-803) · [LMX adapter: geo.lm2:2055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2055)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_5d48fa951877e053).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:803 (geodesic: geod_polygonarea)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-803) · [LMX adapter: geo.lm2:2055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2055)

- [`geo\geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2339)

  Compute the position along a geod_geodesicline.

  **Upstream example:**

  ```c
     struct geod_geodesic g;
     double s12, azi1, lat[101], lon[101];
     int i;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, &azi1, 0);
     for (i = 0; i < 101; ++i) {
       geod_direct(&g, 40.64, -73.78, azi1, i * s12 * 0.01, lat + i, lon + i, 0);
       printf("%.5f %.5f\n", lat[i], lon[i]);
     }
  ```

  **Call shape [`geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2339):**

  ```lm2
  geo\geodesic\geod_position(input_l input_s12 input_plat2 input_plon2 input_pazi2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  l must have been initialized with a call, e.g., to geod_lineinit(),
  with `caps` |= ::GEOD_DISTANCE_IN (or `caps` = 0).  The values of \e
  lon2 and `azi2` returned are in the range [−180°, 180°].
  Any of the "return" arguments `plat2`, etc., may be replaced by 0, if you
  do not need some quantities computed.

  Example, compute way points between JFK and Singapore Changi Airport
  the "obvious" way using geod_direct():
  A faster way using geod_position():
  ********************************************************************

  </details>

  **C implementation:** [geodesic.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-662)

  Source: [geodesic.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-438) · [LMX adapter: geo.lm2:2323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2323) · [geodesic.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-483) · [LMX adapter: geo.lm2:2323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2323)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_d166686d72f355ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:483 (geodesic: geod_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-483) · [LMX adapter: geo.lm2:2323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2323)

- [`geo\geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2411)

  Specify position of point 3 in terms of distance.

  **Call shape [`geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2411):**

  ```lm2
  geo\geodesic\geod_setdistance(input_l input_s13)
  ```

  **C implementation:** [geodesic.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-643)

  Source: [geodesic.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-557) · [LMX adapter: geo.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2401) · [geodesic.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-567) · [LMX adapter: geo.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2401)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_9ede2e257a1b2a28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [C source: geodesic.h:567 (geodesic: geod_setdistance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=en#line-567) · [LMX adapter: geo.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2401)

- [`geo\latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L3549)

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

  **Call shape [`latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L3549):**

  ```lm2
  geo\h3\latLngToCell(input_g input_res input_out)
  ```

  **C implementation:** [h3Index.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1042)

  Source: [h3api.h.in:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-234) · [LMX adapter: geo.lm2:3540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3540) · [index.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_d81ed50642d3e02d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:234 (h3: latLngToCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-234) · [LMX adapter: geo.lm2:3540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3540)

- [`geo\minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4014)

  Convert a raw coordinate to a floating point DD.DDD... value. Returns NaN for "unknown" values.

  **Upstream usage excerpt:**

  ```c
          printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
                  minmea_rescale(&frame.latitude, 1000),
                  minmea_rescale(&frame.longitude, 1000),
                  minmea_rescale(&frame.speed, 1000));
          printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
                  minmea_tocoord(&frame.latitude),
                  minmea_tocoord(&frame.longitude),
                  minmea_tofloat(&frame.speed));
      }
      else {
          printf(INDENT_SPACES "$xxRMC sentence is not parsed\n");
      }
  } break;
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4014):**

  ```lm2
  geo\minmea\minmea_tocoord(input_f)
  ```

  **Implementation in header:** [minmea.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-293) · [LMX adapter: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4007)

  Source: [minmea.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-289) · [LMX adapter: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4007) · [minmea.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-293) · [LMX adapter: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4007)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_d7ad54cddeb8a504).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:293 (minmea: minmea_tocoord)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-293) · [LMX adapter: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4007)

- [`geo\vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3176)

  **Call shape [`vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3176):**

  ```lm2
  geo\h3\vertexToLatLng(input_vertex input_point)
  ```

  **C implementation:** [vertex.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-364)

  Source: [h3api.h.in:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-815) · [LMX adapter: geo.lm2:3169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3169)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_5f918e1cda055832).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:815 (h3: vertexToLatLng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-815) · [LMX adapter: geo.lm2:3169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3169)

<a id="example-capi_3932e2695b69a859"></a>
### LMX example · `degsToRads`

The input coordinates use degrees and H3 expects radians. Convert the latitude of a point on the equator.

```lm2
EquatorLatitude:
    return: double
    run:
        double: degrees := 0.0
        return: geo\h3\degsToRads(degrees)
```

A latitude of zero stays zero. Apply the same conversion to longitude when preparing the coordinate pair.

[`degsToRads`](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_3932e2695b69a859) · [Reference inputs](../../docs/core_catalog/bindings/geospatial_h3.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/geospatial_h3.help.lm2#L60)

**Practical examples**

- [Aggregating an H3 cell to its parent](../../docs/core_catalog/bindings/help/geospatial_h3.md#scenario-more_science_cell_parent_aggregation)

<a id="example-capi_526003efb9fc7595"></a>
### LMX example · `geod_geninverse`

On a WGS84 model both points have latitude and longitude 0°. Supply storage for the distance and null C pointers for the other output fields.

```lm2
SamePlace:
    const: @geo\geodesic\struct_geod_geodesic: earth
    @double: distance
    @double: azimuthA
    @double: azimuthB
    @double: reducedLength
    @double: scaleA
    @double: scaleB
    @double: area
    return: geo\geodesic\double_GEOD_DLL
    run:
        double: latA := 0.0
        double: lonA := 0.0
        double: latB := 0.0
        double: lonB := 0.0
        return: geo\geodesic\geod_geninverse(earth latA lonA latB lonB distance azimuthA azimuthB reducedLength scaleA scaleB area)
```

The returned arc length is 0°. The separate distance output is measured in metres and is also zero.

[`geod_geninverse`](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_526003efb9fc7595) · [Reference inputs](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2#L99) · [Call check](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2#L129)

**Practical examples**

- [An equatorial distance and its reverse calculation](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#scenario-geodesic-equator-roundtrip)
- [The area of a spherical triangle](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#scenario-geodesic-spherical-triangle)

<a id="purpose-intersection"></a>
## Intersections and collisions

An R-tree selects objects by intersection of their bounding rectangles. Application data remains associated with inserted items while the tree stores the spatial index.

| Arguments | Meaning and use |
| --- | --- |
| `hTree`, `hDiskTree`, `hSBN`, `tr` | Spatial search tree in memory or on disk. |
| `padfBoundsMin`, `padfBoundsMax`, `min`, `max` | Minimum/maximum query-box coordinates along each axis. |
| `pnShapeCount` | Destination for the number of matching shapes. |
| `iter`, `udata` | Callback processing matching R-tree items and user data. |

- [`geo\SHPTreeFindLikelyShapes`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_d3c56df7173035f8)

  **Call form `SHPTreeFindLikelyShapes`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shptree.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-570)

  Source: [shapefil.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-372) · [LMX description: geospatial_shapelib.lmx:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-130) · [shptree.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-570)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_d3c56df7173035f8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:372 (shapelib: SHPTreeFindLikelyShapes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-372) · [LMX description: geospatial_shapelib.lmx:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-130)

- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1e152f7c09b5ebbe)

  **Call form `SHPSearchDiskTreeEx`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shptree.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-911)

  Source: [shapefil.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-389) · [LMX description: geospatial_shapelib.lmx:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1e152f7c09b5ebbe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:389 (shapelib: SHPSearchDiskTreeEx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-389) · [LMX description: geospatial_shapelib.lmx:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-127)

- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f0a5bf44ffab8850)

  **Call form `SHPSearchDiskTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shptree.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-889)

  Source: [shapefil.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-378) · [LMX description: geospatial_shapelib.lmx:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-126)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f0a5bf44ffab8850).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:378 (shapelib: SHPSearchDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-378) · [LMX description: geospatial_shapelib.lmx:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-126)

- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_791a9652eb0b7669)

  **Call form `SBNSearchDiskTreeInteger`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [sbnsearch.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-957)

  Source: [shapefil.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-413) · [LMX description: geospatial_shapelib.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_791a9652eb0b7669).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:413 (shapelib: SBNSearchDiskTreeInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-413) · [LMX description: geospatial_shapelib.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-101)

- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f530265a350a0308)

  **Call form `SBNSearchDiskTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [sbnsearch.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-858)

  Source: [shapefil.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-408) · [LMX description: geospatial_shapelib.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f530265a350a0308).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:408 (shapelib: SBNSearchDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-408) · [LMX description: geospatial_shapelib.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-100)

- [`geo\rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4213)

  rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.

  **Call shape [`rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4213):**

  ```lm2
  geo\rtree\rtree_search(input_tr input_min input_max input_iter input_udata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returning false from the iter will stop the search.

  </details>

  **C implementation:** [rtree.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-578)

  Source: [rtree.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-62) · [LMX adapter: geo.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4198) · [rtree.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-66) · [LMX adapter: geo.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4198)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_56aedb6d5e9b2e25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:66 (rtree: rtree_search)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-66) · [LMX adapter: geo.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4198)

  <a id="scenario-more_science_rectangle_search"></a>
  **Finding objects in a rectangle**

  Insert two rectangles with IDs 7 and 9 into an R-tree. Query [0.5,0.5]–[1.5,1.5] intersects only the first; a callback counts matches and their IDs.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/geospatial_rtree.lm2"

  RectangleSearch:
      return: int
      run:
          @geo\rtree\struct_rtree: tree := geo\rtree_new()
          Standard\assert(tree != 0)
          [2]double: amin := [0, 0]
          [2]double: amax := [1, 1]
          [2]double: bmin := [3, 3]
          [2]double: bmax := [4, 4]
          [2]double: qmin := [0.5, 0.5]
          [2]double: qmax := [1.5, 1.5]
          int: first := 7
          int: second := 9
          [2]int: result := [0, 0]
          Standard\assert(geo\rtree_insert(tree @amin[0] @amax[0] @first))
          Standard\assert(geo\rtree_insert(tree @bmin[0] @bmax[0] @second))
          Standard\assert(geo\rtree_count(tree) = 2)
          geo\rtree_search(tree @qmin[0] @qmax[0] RtreeNative\collectMatchedIds() @result[0])
          Standard\assert(result[0] = 1 && result[1] = 7)
          geo\rtree_free(tree)
          Standard\puts("R-tree: 2 objects; query matched ID 7")
          return: 0
  ```

  The tree contains two objects and the query returns one object with ID 7. It stores pointers to application data, so the local IDs remain alive until the tree is freed.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_rectangle_search.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_rectangle_search.lm3&lang=en&ref=main#line-1)

- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5216)

  **Call shape [`SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5216):**

  ```lm2
  geo\shapelib\SHPCheckBoundsOverlap(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <a id="worked-capi_37a064636768b6f6"></a>
  **LMX example · `SHPCheckBoundsOverlap`**

  Compare the result of `SHPCheckBoundsOverlap` with a reference value `expected` of the same type.

  ```lm2
  int: observed := geo\shapelib\SHPCheckBoundsOverlap(inputDoublePtr1 inputDoublePtr2 inputDoublePtr3 inputDoublePtr4 inputInt5)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [shptree.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-240)

  Source: [shapefil.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-374) · [LMX adapter: geo.lm2:5203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5203) · [shptree.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-240)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_37a064636768b6f6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:374 (shapelib: SHPCheckBoundsOverlap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-374) · [LMX adapter: geo.lm2:5203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5203)

<a id="purpose-shapes"></a>
## Shapes and bounds

Grid operations use cell indexes and boundaries; shapefile operations use geometry objects and open files. Geometry objects and file handles have separate release operations.

| Arguments | Meaning and use |
| --- | --- |
| `h3`, `origin`, `destination`, `edge` | H3 cell indices or a directed edge between cells. |
| `polygon`, `geoPolygon`, `gp`, `res` | Polygon with coordinates in radians and H3 resolution from 0 to 15. |
| `out`, `gb`, `originDestination`, `edges`, `size` | Destinations for boundaries, cell pairs, edges or required element count. |
| `h3Set`, `numHexes` | Cell array and element count when reconstructing the set’s boundary. |

- [`geo\cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3081)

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

  **Call shape [`cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3081):**

  ```lm2
  geo\h3\cellToBoundary(input_h3 input_gp)
  ```

  **C implementation:** [h3Index.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1211)

  Source: [h3api.h.in:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-251) · [LMX adapter: geo.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3074) · [index.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=en#line-40)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_8a2a8688257b6f2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:251 (h3: cellToBoundary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-251) · [LMX adapter: geo.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3074)

- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2828)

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

  **Call shape [`cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2828):**

  ```lm2
  geo\h3\cellsToDirectedEdge(input_origin input_destination input_out)
  ```

  **C implementation:** [directedEdge.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-132)

  Source: [h3api.h.in:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-709) · [LMX adapter: geo.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2819) · [edge.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=en#line-30)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_bba38623cb312db4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:709 (h3: cellsToDirectedEdge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-709) · [LMX adapter: geo.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2819)

- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3521)

  **Call shape [`cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3521):**

  ```lm2
  geo\h3\cellsToLinkedMultiPolygon(input_h3Set input_numHexes input_out)
  ```

  **C implementation:** [algos.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-1193)

  Source: [h3api.h.in:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-343) · [LMX adapter: geo.lm2:3512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3512)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_753a9c285912854e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:343 (h3: cellsToLinkedMultiPolygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-343) · [LMX adapter: geo.lm2:3512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3512)

- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3583)

  **Call shape [`destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3583):**

  ```lm2
  geo\h3\destroyLinkedMultiPolygon(input_polygon)
  ```

  **C implementation:** [linkedGeo.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlinkedGeo.c&lang=en#line-112)

  Source: [h3api.h.in:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-348) · [LMX adapter: geo.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3578)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_9ee9eb243831f7d9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:348 (h3: destroyLinkedMultiPolygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-348) · [LMX adapter: geo.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3578)

- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3070)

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

  **Call shape [`directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3070):**

  ```lm2
  geo\h3\directedEdgeToBoundary(input_edge input_gb)
  ```

  **C implementation:** [directedEdge.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-258)

  Source: [h3api.h.in:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-770) · [LMX adapter: geo.lm2:3063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3063) · [edge.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=en#line-34)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_39b7c8592f8646ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:770 (h3: directedEdgeToBoundary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-770) · [LMX adapter: geo.lm2:3063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3063)

- [`geo\directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3094)

  **Call shape [`directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3094):**

  ```lm2
  geo\h3\directedEdgeToCells(input_edge input_originDestination)
  ```

  **C implementation:** [directedEdge.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-214)

  Source: [h3api.h.in:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-750) · [LMX adapter: geo.lm2:3086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3086)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_221d20f1c61f282c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:750 (h3: directedEdgeToCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-750) · [LMX adapter: geo.lm2:3086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3086)

- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3105)

  **Call shape [`getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3105):**

  ```lm2
  geo\h3\getDirectedEdgeDestination(input_edge input_out)
  ```

  **C implementation:** [directedEdge.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-172)

  Source: [h3api.h.in:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-739) · [LMX adapter: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_50729cf5a7c770b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:739 (h3: getDirectedEdgeDestination)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-739) · [LMX adapter: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3111)

  **Call shape [`getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3111):**

  ```lm2
  geo\h3\getDirectedEdgeOrigin(input_edge input_out)
  ```

  **C implementation:** [directedEdge.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-156)

  Source: [h3api.h.in:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-729) · [LMX adapter: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_b0cec00ece02e716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:729 (h3: getDirectedEdgeOrigin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-729) · [LMX adapter: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3595)

  **Call shape [`greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3595):**

  ```lm2
  geo\h3\greatCircleDistanceKm(input_a input_b)
  ```

  **C implementation:** [latLng.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-199)

  Source: [h3api.h.in:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-377) · [LMX adapter: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_76877a60f679d8ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:377 (h3: greatCircleDistanceKm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-377) · [LMX adapter: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

- [`geo\greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3601)

  **Call shape [`greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3601):**

  ```lm2
  geo\h3\greatCircleDistanceM(input_a input_b)
  ```

  **C implementation:** [latLng.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-211)

  Source: [h3api.h.in:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-381) · [LMX adapter: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_23d24954330c976f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:381 (h3: greatCircleDistanceM)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-381) · [LMX adapter: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3607)

  **Call shape [`greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3607):**

  ```lm2
  geo\h3\greatCircleDistanceRads(input_a input_b)
  ```

  **C implementation:** [latLng.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-171)

  Source: [h3api.h.in:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-372) · [LMX adapter: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_bee0d31ea285f2ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:372 (h3: greatCircleDistanceRads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-372) · [LMX adapter: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

- [`geo\isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2732)

  **Call shape [`isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2732):**

  ```lm2
  geo\h3\isValidDirectedEdge(input_edge)
  ```

  **C implementation:** [directedEdge.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-189)

  Source: [h3api.h.in:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-719) · [LMX adapter: geo.lm2:2727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2727)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_ca90ebd573a554e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:719 (h3: isValidDirectedEdge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-719) · [LMX adapter: geo.lm2:2727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2727)

- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3455)

  **Call shape [`maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3455):**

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

  **C implementation:** [algos.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-880)

  Source: [h3api.h.in:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-313) · [LMX adapter: geo.lm2:3443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3443)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_184917989a2e6a8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:313 (h3: maxPolygonToCellsSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-313) · [LMX adapter: geo.lm2:3443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3443)

- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3471)

  **Call shape [`maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3471):**

  ```lm2
  geo\h3\maxPolygonToCellsSizeExperimental(input_polygon input_res input_flags input_out)
  ```

  **C implementation:** [polyfill.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=en#line-732)

  Source: [h3api.h.in:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-329) · [LMX adapter: geo.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3459)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_c219833ef68684a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:329 (h3: maxPolygonToCellsSizeExperimental)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-329) · [LMX adapter: geo.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3459)

- [`geo\originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3128)

  **Call shape [`originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3128):**

  ```lm2
  geo\h3\originToDirectedEdges(input_origin input_edges)
  ```

  **C implementation:** [directedEdge.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-234)

  Source: [h3api.h.in:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-761) · [LMX adapter: geo.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3121)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_e0a76693bbd8bf53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:761 (h3: originToDirectedEdges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-761) · [LMX adapter: geo.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3121)

- [`geo\polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L3438)

  **Call shape [`polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L3438):**

  ```lm2
  geo\h3\polygonToCells(input_geoPolygon input_res input_flags input_out)
  ```

  **C implementation:** [algos.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-1004)

  Source: [h3api.h.in:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-318) · [LMX adapter: geo.lm2:3426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3426)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_e050cc2764f77753).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:318 (h3: polygonToCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-318) · [LMX adapter: geo.lm2:3426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3426)

- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3421)

  **Call shape [`polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3421):**

  ```lm2
  geo\h3\polygonToCellsExperimental(input_polygon input_res input_flags input_size input_out)
  ```

  **C implementation:** [polyfill.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=en#line-700)

  Source: [h3api.h.in:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-333) · [LMX adapter: geo.lm2:3407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3407)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_1db77bd830cba99e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:333 (h3: polygonToCellsExperimental)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-333) · [LMX adapter: geo.lm2:3407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3407)

- [`geo\reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3117)

  **Call shape [`reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3117):**

  ```lm2
  geo\h3\reverseDirectedEdge(input_edge input_out)
  ```

  **C implementation:** [directedEdge.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-301)

  Source: [h3api.h.in:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-780) · [LMX adapter: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_fc3faceedced63bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:780 (h3: reverseDirectedEdge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-780) · [LMX adapter: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

- [`geo\rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4307)

  rtree_rect returns the MBR.

  **Call shape [`rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4307):**

  ```lm2
  geo\rtree\rtree_rect(input_tr input_min input_max)
  ```

  **C implementation:** [rtree.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-801)

  Source: [rtree.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-101) · [LMX adapter: geo.lm2:4298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4298) · [rtree.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-102) · [LMX adapter: geo.lm2:4298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4298)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_2c0a805aa5987e82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:102 (rtree: rtree_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-102) · [LMX adapter: geo.lm2:4298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4298)

<a id="purpose-mesh"></a>
## Grid-cell vertices

| Arguments | Meaning and use |
| --- | --- |
| `origin`, `vertexNum` | H3 cell index and its local vertex number. |
| `vertex`, `edge`, `v1`, `v2` | Vertex/edge index or vertex numbers when converting representations. |
| `out`, `vertexes` | Destination for one vertex index or a cell’s vertex array. |

- [`geo\cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L2985)

  **Call shape [`cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L2985):**

  ```lm2
  geo\h3\cellToVertex(input_origin input_vertexNum input_out)
  ```

  **C implementation:** [vertex.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-213)

  Source: [h3api.h.in:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-788) · [LMX adapter: geo.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2976)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_3afc2e979db3e655).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:788 (h3: cellToVertex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-788) · [LMX adapter: geo.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2976)

- [`geo\cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3139)

  **Call shape [`cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3139):**

  ```lm2
  geo\h3\cellToVertexes(input_origin input_vertexes)
  ```

  **C implementation:** [vertex.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-301)

  Source: [h3api.h.in:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-797) · [LMX adapter: geo.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3132)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_64e6a615579121e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:797 (h3: cellToVertexes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-797) · [LMX adapter: geo.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3132)

- [`geo\edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3153)

  **Call shape [`edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3153):**

  ```lm2
  geo\h3\edgeToVertexes(input_edge input_v1 input_v2)
  ```

  **C implementation:** [vertex.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-327)

  Source: [h3api.h.in:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-806) · [LMX adapter: geo.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3144)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_72b0185b62bb82c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:806 (h3: edgeToVertexes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-806) · [LMX adapter: geo.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3144)

- [`geo\isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L2775)

  **Call shape [`isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L2775):**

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

  **C implementation:** [vertex.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-396)

  Source: [h3api.h.in:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-823) · [LMX adapter: geo.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2770)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_503af3039c6f7c7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:823 (h3: isValidVertex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-823) · [LMX adapter: geo.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2770)

<a id="purpose-measures"></a>
## Distances, areas and orientation

Area, length and distance use the units of the selected representation. Ellipsoid parameters define the Earth's shape for geodesic calculations.

| Arguments | Meaning and use |
| --- | --- |
| `h`, `h3`, `edge`, `origin` | H3 cell, edge or origin cell whose metric is computed. |
| `res` | H3 resolution 0–15 for average area/length. |
| `k` | Neighborhood radius in grid steps rather than physical units. |
| `out`, `length`, `distance`, `distances` | Result destinations; Km/M/Rads suffixes specify units, areas use their squares, and grid distance counts steps. |

- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L3357)

  **Call shape [`getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L3357):**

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

  **C implementation:** [latLng.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-266)

  Source: [h3api.h.in:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-419) · [LMX adapter: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_aea13d36c02cf902).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:419 (h3: getHexagonEdgeLengthAvgM)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-419) · [LMX adapter: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L3351)

  **Call shape [`getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L3351):**

  ```lm2
  geo\h3\getHexagonEdgeLengthAvgKm(input_res input_out)
  ```

  **C implementation:** [latLng.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-253)

  Source: [h3api.h.in:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-416) · [LMX adapter: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_0ef3b135ec9247be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:416 (h3: getHexagonEdgeLengthAvgKm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-416) · [LMX adapter: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

- [`geo\edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3230)

  **Call shape [`edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3230):**

  ```lm2
  geo\h3\edgeLengthRads(input_edge input_length)
  ```

  **C implementation:** [latLng.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-294)

  Source: [h3api.h.in:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-427) · [LMX adapter: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_7a345aaa22f0f387).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:427 (h3: edgeLengthRads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-427) · [LMX adapter: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

- [`geo\edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3224)

  **Call shape [`edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3224):**

  ```lm2
  geo\h3\edgeLengthM(input_edge input_length)
  ```

  **C implementation:** [latLng.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-331)

  Source: [h3api.h.in:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-433) · [LMX adapter: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_54ac056232976556).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:433 (h3: edgeLengthM)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-433) · [LMX adapter: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

- [`geo\edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3218)

  **Call shape [`edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3218):**

  ```lm2
  geo\h3\edgeLengthKm(input_edge input_length)
  ```

  **C implementation:** [latLng.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-318)

  Source: [h3api.h.in:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-430) · [LMX adapter: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_125de1f9af5be43f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:430 (h3: edgeLengthKm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-430) · [LMX adapter: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

- [`geo\cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3241)

  **Call shape [`cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3241):**

  ```lm2
  geo\h3\cellAreaKm2(input_h input_out)
  ```

  **C implementation:** [area.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-210)

  Source: [h3api.h.in:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-405) · [LMX adapter: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_3e51d32ced145ca7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:405 (h3: cellAreaKm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-405) · [LMX adapter: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

- [`geo\cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3247)

  **Call shape [`cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3247):**

  ```lm2
  geo\h3\cellAreaM2(input_h input_out)
  ```

  **C implementation:** [area.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-225)

  Source: [h3api.h.in:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-408) · [LMX adapter: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_333076c0a581afb8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:408 (h3: cellAreaM2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-408) · [LMX adapter: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

- [`geo\cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3253)

  **Call shape [`cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3253):**

  ```lm2
  geo\h3\cellAreaRads2(input_h input_out)
  ```

  **C implementation:** [area.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-120)

  Source: [h3api.h.in:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-401) · [LMX adapter: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2103ceac69c8bbee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:401 (h3: cellAreaRads2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-401) · [LMX adapter: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L3339)

  **Call shape [`getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L3339):**

  ```lm2
  geo\h3\getHexagonAreaAvgKm2(input_res input_out)
  ```

  **C implementation:** [latLng.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-223)

  Source: [h3api.h.in:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-390) · [LMX adapter: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_8ab747714572200e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:390 (h3: getHexagonAreaAvgKm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-390) · [LMX adapter: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L3345)

  **Call shape [`getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L3345):**

  ```lm2
  geo\h3\getHexagonAreaAvgM2(input_res input_out)
  ```

  **C implementation:** [latLng.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-238)

  Source: [h3api.h.in:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-393) · [LMX adapter: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_89ee8c7c1488fff2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:393 (h3: getHexagonAreaAvgM2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-393) · [LMX adapter: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

- [`geo\gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3001)

  **Call shape [`gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3001):**

  ```lm2
  geo\h3\gridDiskDistances(input_origin input_k input_out input_distances)
  ```

  **C implementation:** [algos.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-222)

  Source: [h3api.h.in:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-290) · [LMX adapter: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_df231f6cd707e666).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:290 (h3: gridDiskDistances)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-290) · [LMX adapter: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3009)

  **Call shape [`gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3009):**

  ```lm2
  geo\h3\gridDiskDistancesSafe(input_origin input_k input_out input_distances)
  ```

  **C implementation:** [algos.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-328)

  Source: [h3api.h.in:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-273) · [LMX adapter: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_b1ac80c3058d483a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:273 (h3: gridDiskDistancesSafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-273) · [LMX adapter: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3017)

  **Call shape [`gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3017):**

  ```lm2
  geo\h3\gridDiskDistancesUnsafe(input_origin input_k input_out input_distances)
  ```

  **C implementation:** [algos.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-671)

  Source: [h3api.h.in:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-267) · [LMX adapter: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2f19d7530c33aa03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:267 (h3: gridDiskDistancesUnsafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-267) · [LMX adapter: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

- [`geo\gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L2869)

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

  **Call shape [`gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L2869):**

  ```lm2
  geo\h3\gridDistance(input_origin input_h3 input_distance)
  ```

  **C implementation:** [localij.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-597)

  Source: [h3api.h.in:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-831) · [LMX adapter: geo.lm2:2860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2860) · [distance.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fdistance.c&lang=en#line-65)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_5baf05c450c4bb59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:831 (h3: gridDistance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-831) · [LMX adapter: geo.lm2:2860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2860)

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

- [`geo\rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4357)

  rtree_clone makes an instant copy of the btree.

  **Call shape [`rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4357):**

  ```lm2
  geo\rtree\rtree_clone(input_tr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This operation uses shadowing / copy-on-write.

  </details>

  **C implementation:** [rtree.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-792)

  Source: [rtree.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-25) · [LMX adapter: geo.lm2:4351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4351) · [rtree.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-28) · [LMX adapter: geo.lm2:4351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4351)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_e17f29fd21dfb122).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:28 (rtree: rtree_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-28) · [LMX adapter: geo.lm2:4351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4351)

- [`geo\rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4346)

  rtree_count returns the number of items in the rtree.

  **Call shape [`rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4346):**

  ```lm2
  geo\rtree\rtree_count(input_tr)
  ```

  **C implementation:** [rtree.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-627)

  Source: [rtree.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-77) · [LMX adapter: geo.lm2:4339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4339) · [rtree.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-78) · [LMX adapter: geo.lm2:4339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4339)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_d9aef1298360f406).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:78 (rtree: rtree_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-78) · [LMX adapter: geo.lm2:4339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4339)

- [`geo\rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4272)

  rtree_delete deletes an item from the rtree.

  **Call shape [`rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4272):**

  ```lm2
  geo\rtree\rtree_delete(input_tr input_min input_max input_data)
  ```

  <a id="worked-capi_7a3095ca44af00de"></a>
  **LMX example · `rtree_delete`**

  Record the answer from `rtree_delete` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := geo\rtree\rtree_delete(tr min max data)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This searches the tree for an item that is contained within the provided
  rectangle, and perform a binary comparison of its data to the provided
  data. The first item that is found is deleted.

  Returns false if the system is out of memory.

  </details>

  **C implementation:** [rtree.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-778)

  Source: [rtree.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-80) · [LMX adapter: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259) · [rtree.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-87) · [LMX adapter: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_7a3095ca44af00de).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:87 (rtree: rtree_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-87) · [LMX adapter: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259)

- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4254)

  rtree_delete_with_comparator deletes an item from the rtree. This searches the tree for an item that is contained within the provided rectangle, and perform a comparison of its data to the provided data using a compare function. The first item that is found is deleted.

  **Call shape [`rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4254):**

  ```lm2
  geo\rtree\rtree_delete_with_comparator(input_tr input_min input_max input_data input_compare input_udata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns false if the system is out of memory.

  </details>

  **C implementation:** [rtree.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-784)

  Source: [rtree.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-89) · [LMX adapter: geo.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4234) · [rtree.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-95) · [LMX adapter: geo.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4234)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_884a07bfa7f092bb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:95 (rtree: rtree_delete_with_comparator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-95) · [LMX adapter: geo.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4234)

- [`geo\rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4366)

  rtree_free frees an rtree

  **Call shape [`rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4366):**

  ```lm2
  geo\rtree\rtree_free(input_tr)
  ```

  **C implementation:** [rtree.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-544)

  Source: [rtree.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-22) · [LMX adapter: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361) · [rtree.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-23) · [LMX adapter: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_249f3d97d609fe05).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:23 (rtree: rtree_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-23) · [LMX adapter: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361)

- [`geo\rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4281)

  rtree_insert inserts an item into the rtree.

  **Call shape [`rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4281):**

  ```lm2
  geo\rtree\rtree_insert(input_tr input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This operation performs a copy of the data that is pointed to in the second
  and third arguments. The R-tree expects a rectangle, which is two arrays of
  doubles. The first N values as the minimum corner of the rect, and the next
  N values as the maximum corner of the rect, where N is the number of
  dimensions.

  When inserting points, the max coordinates is optional (set to NULL).

  Returns false if the system is out of memory.

  </details>

  **C implementation:** [rtree.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-482)

  Source: [rtree.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-48) · [LMX adapter: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259) · [rtree.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-59) · [LMX adapter: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_4d096ee227d83779).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:59 (rtree: rtree_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-59) · [LMX adapter: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259)

- [`geo\rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4334)

  rtree_new returns a new rtree

  **Call shape [`rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4334):**

  ```lm2
  geo\rtree\rtree_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns NULL if the system is out of memory.

  </details>

  **C implementation:** [rtree.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-470)

  Source: [rtree.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-11) · [LMX adapter: geo.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4328) · [rtree.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-14) · [LMX adapter: geo.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4328)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_ccc9036738a89c4a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:14 (rtree: rtree_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-14) · [LMX adapter: geo.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4328)

- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4193)

  rtree_new returns a new rtree using a custom allocator

  **Call shape [`rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4193):**

  ```lm2
  geo\rtree\rtree_new_with_allocator(input_malloc input_free)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns NULL if the system is out of memory.

  </details>

  **C implementation:** [rtree.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-457)

  Source: [rtree.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-17) · [LMX adapter: geo.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4185) · [rtree.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-20) · [LMX adapter: geo.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4185)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_5fe0027fb179e342).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:20 (rtree: rtree_new_with_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-20) · [LMX adapter: geo.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4185)

- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4372)

  deprecated

  **Call shape [`rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4372):**

  ```lm2
  geo\rtree\rtree_opt_relaxed_atomics(input_tr)
  ```

  **C implementation:** [rtree.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-809)

  Source: [rtree.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-808) · [rtree.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-105) · [LMX adapter: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_2a90151301899328).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:106 (rtree: rtree_opt_relaxed_atomics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-106) · [LMX adapter: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361)

- [`geo\rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4229)

  rtree_scan iterates over every item in the rtree.

  **Call shape [`rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4229):**

  ```lm2
  geo\rtree\rtree_scan(input_tr input_iter input_udata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returning false from the iter will stop the scan.

  </details>

  **C implementation:** [rtree.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-617)

  Source: [rtree.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-70) · [LMX adapter: geo.lm2:4218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4218) · [rtree.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-73) · [LMX adapter: geo.lm2:4218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4218)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_06279c98eef81c4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:73 (rtree: rtree_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-73) · [LMX adapter: geo.lm2:4218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4218)

- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4324)

  rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.

  **Call shape [`rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4324):**

  ```lm2
  geo\rtree\rtree_set_item_callbacks(input_tr input_clone input_free)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These callbacks are optional but may be needed by programs that require
  copy-on-write support by using the rtree_clone function.

  The clone function should return true if the clone succeeded or false if the
  system is out of memory.

  </details>

  **C implementation:** [rtree.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-474)

  Source: [rtree.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-30) · [LMX adapter: geo.lm2:4312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4312) · [rtree.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-38) · [LMX adapter: geo.lm2:4312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4312)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_28d05c0f42570c11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:38 (rtree: rtree_set_item_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-38) · [LMX adapter: geo.lm2:4312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4312)

- [`geo\rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4293)

  rtree_set_udata sets the user-defined data.

  **Call shape [`rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4293):**

  ```lm2
  geo\rtree\rtree_set_udata(input_tr input_udata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called once after rtree_new() and is only used for
  the item callbacks as defined in rtree_set_item_callbacks().

  </details>

  **C implementation:** [rtree.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-131)

  Source: [rtree.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-42) · [LMX adapter: geo.lm2:4286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4286) · [rtree.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-46) · [LMX adapter: geo.lm2:4286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4286)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_12f5649112263d49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:46 (rtree: rtree_set_udata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-46) · [LMX adapter: geo.lm2:4286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4286)

<a id="example-capi_d9aef1298360f406"></a>
#### LMX example · `rtree_count`

Insert two disjoint rectangles into a spatial index, from (0, 0) to (1, 1) and from (2, 2) to (3, 3). Query its size.

```lm2
IndexedObjects:
    const: @geo\rtree\struct_rtree: tree
    return: size_t
    run:
        return: geo\rtree\rtree_count(tree)
```

The count is 2. Each object contributes one entry regardless of its area.

[`rtree_count`](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_d9aef1298360f406) · [Reference inputs](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2#L61)

**Practical examples**

- [Finding objects in a rectangle](../../docs/core_catalog/bindings/help/geospatial_rtree.md#scenario-more_science_rectangle_search)

<a id="family-attributes"></a>
### Attribute tables

| Arguments | Meaning and use |
| --- | --- |
| `hDBF`, `psDBF` | Open DBF attribute table. |
| `iShape`, `hEntity`, `iField` | Zero-based record and field indices. |
| `pszFieldName`, `eType`, `chType`, `nWidth`, `nDecimals` | Field name/type, storage width and decimal places. |
| `pValue`, `bIsDeleted`, `panMap` | Field value, deleted-record flag and field permutation. |
| `pszDBFFile`, `pszFilename`, `pszAccess`, `pszCodePage`, `psHooks` | File, access mode, code page and file-I/O callbacks. |

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L4877)

  **Call shape [`DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L4877):**

  ```lm2
  geo\shapelib\DBFWriteAttributeDirectly(input_psDBF input_hEntity input_iField input_pValue)
  ```

  **C implementation:** [dbfopen.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1516)

  Source: [shapefil.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-556) · [LMX adapter: geo.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4866)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5972e37d939055b3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:556 (shapelib: DBFWriteAttributeDirectly)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-556) · [LMX adapter: geo.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4866)

- [`geo\DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L4988)

  **Call shape [`DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L4988):**

  ```lm2
  geo\shapelib\DBFCloneEmpty(input_psDBF input_pszFilename)
  ```

  **C implementation:** [dbfopen.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1747)

  Source: [shapefil.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-566) · [LMX adapter: geo.lm2:4981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4981)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_118b2ecd01496d0c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:566 (shapelib: DBFCloneEmpty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-566) · [LMX adapter: geo.lm2:4981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4981)

- [`geo\DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L4683)

  **Upstream usage excerpt:**

  ```c
  if (i < argc - 2 && strcmp(argv[i], "-s") == 0)
  {
      const char *field = argv[i + 1];
      const int width = atoi(argv[i + 2]);
      const int decimals = 0;
      if (DBFAddField(hDBF, field, FTString, width, decimals) == -1)
      {
          printf("DBFAddField(%s,FTString,%d,0) failed.\n", field, width);
          DBFClose(hDBF);
          return 4;
      }
      i += 2;
  }
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L4683):**

  ```lm2
  geo\shapelib\DBFAddField(input_hDBF input_pszFieldName input_eType input_nWidth input_nDecimals)
  ```

  **C implementation:** [dbfopen.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-786)

  Source: [shapefil.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-505) · [LMX adapter: geo.lm2:4670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4670) · [dbfcreate.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfcreate.c&lang=en#line-48)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e62ed04d199d72a8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:505 (shapelib: DBFAddField)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-505) · [LMX adapter: geo.lm2:4670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4670)

- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4701)

  **Call shape [`DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4701):**

  ```lm2
  geo\shapelib\DBFAddNativeFieldType(input_hDBF input_pszFieldName input_chType input_nWidth input_nDecimals)
  ```

  **C implementation:** [dbfopen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-831)

  Source: [shapefil.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-508) · [LMX adapter: geo.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4688)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_6311a53e49a54560).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:508 (shapelib: DBFAddNativeFieldType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-508) · [LMX adapter: geo.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4688)

- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L4755)

  **Call shape [`DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L4755):**

  ```lm2
  geo\shapelib\DBFAlterFieldDefn(input_psDBF input_iField input_pszFieldName input_chType input_nWidth input_nDecimals)
  ```

  **C implementation:** [dbfopen.c:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2191)

  Source: [shapefil.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-516) · [LMX adapter: geo.lm2:4740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4740)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f2143ce33fd2ba06).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:516 (shapelib: DBFAlterFieldDefn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-516) · [LMX adapter: geo.lm2:4740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4740)

- [`geo\DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L4498)

  **Upstream usage excerpt:**

  ```c
  // Do we have the correct number of arguments?
  if (DBFGetFieldCount(hDBF) != argc - 2)
  {
      printf("Got %d fields, but require %d\n", argc - 2,
             DBFGetFieldCount(hDBF));
      DBFClose(hDBF);
      return 3;
  }

  const int iRecord = DBFGetRecordCount(hDBF);

  SHPDate date;
  char boolean;
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L4498):**

  ```lm2
  geo\shapelib\DBFClose(input_hDBF)
  ```

  **C implementation:** [dbfopen.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-594)

  Source: [shapefil.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-569) · [LMX adapter: geo.lm2:4494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4494) · [dbfadd.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-41)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_69b74a21db160888).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:569 (shapelib: DBFClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-569) · [LMX adapter: geo.lm2:4494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4494)

- [`geo\DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L4653)

  **Upstream usage excerpt:**

  ```c
             "[-l field_name]]...\n");
      return 1;
  }

  // Create the database.
  DBFHandle hDBF = DBFCreate(argv[1]);
  if (hDBF == NULL)
  {
      printf("DBFCreate(%s) failed.\n", argv[1]);
      return 2;
  }

  // Loop over the field definitions adding new fields.
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L4653):**

  ```lm2
  geo\shapelib\DBFCreate(input_pszDBFFile)
  ```

  **C implementation:** [dbfopen.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-643)

  Source: [shapefil.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-496) · [LMX adapter: geo.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4648) · [dbfcreate.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfcreate.c&lang=en#line-33)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_43432f4ea6b843f3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:496 (shapelib: DBFCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-496) · [LMX adapter: geo.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4648)

- [`geo\DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L4644)

  **Call shape [`DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L4644):**

  ```lm2
  geo\shapelib\DBFCreateEx(input_pszDBFFile input_pszCodePage)
  ```

  **C implementation:** [dbfopen.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-654)

  Source: [shapefil.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-497) · [LMX adapter: geo.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4637)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1f800c34a0e6a274).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:497 (shapelib: DBFCreateEx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-497) · [LMX adapter: geo.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4637)

- [`geo\DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5101)

  **Call shape [`DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5101):**

  ```lm2
  geo\shapelib\DBFCreateLL(input_pszDBFFile input_pszCodePage input_psHooks)
  ```

  **C implementation:** [dbfopen.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-670)

  Source: [shapefil.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-499) · [LMX adapter: geo.lm2:5091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5091)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_bbbc9d39eeb277e8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:499 (shapelib: DBFCreateLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-499) · [LMX adapter: geo.lm2:5091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5091)

- [`geo\DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4725)

  **Call shape [`DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4725):**

  ```lm2
  geo\shapelib\DBFDeleteField(input_hDBF input_iField)
  ```

  **C implementation:** [dbfopen.c:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1917)

  Source: [shapefil.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-512) · [LMX adapter: geo.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4718)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e112e7e5653669c7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:512 (shapelib: DBFDeleteField)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-512) · [LMX adapter: geo.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4718)

- [`geo\DBFGetCodePage`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9ad92e988e9cfd97)

  **Call form `DBFGetCodePage`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [dbfopen.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1904)

  Source: [shapefil.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-573) · [LMX description: geospatial_shapelib.lmx:58](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9ad92e988e9cfd97).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:573 (shapelib: DBFGetCodePage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-573) · [LMX description: geospatial_shapelib.lmx:58](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-58)

- [`geo\DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L4615)

  **Upstream usage excerpt:**

  ```c
      printf("DBFOpen(%s,\"rb+\") failed.\n", argv[1]);
      return 2;
  }

  // Do we have the correct number of arguments?
  if (DBFGetFieldCount(hDBF) != argc - 2)
  {
      printf("Got %d fields, but require %d\n", argc - 2,
             DBFGetFieldCount(hDBF));
      DBFClose(hDBF);
      return 3;
  }

  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L4615):**

  ```lm2
  geo\shapelib\DBFGetFieldCount(input_psDBF)
  ```

  **C implementation:** [dbfopen.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1304)

  Source: [shapefil.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-503) · [LMX adapter: geo.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4610) · [dbfadd.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_cf7b23ed3f7790a9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:503 (shapelib: DBFGetFieldCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-503) · [LMX adapter: geo.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4610)

- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L4977)

  **Call shape [`DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L4977):**

  ```lm2
  geo\shapelib\DBFGetFieldIndex(input_psDBF input_pszFieldName)
  ```

  **C implementation:** [dbfopen.c:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1824)

  Source: [shapefil.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-524) · [LMX adapter: geo.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4970)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_d524bfcb5be7ea8c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:524 (shapelib: DBFGetFieldIndex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-524) · [LMX adapter: geo.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4970)

- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5043)

  **Upstream usage excerpt:**

  ```c
  // Loop assigning the new field values.
  for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
  {
      if (strcmp(argv[i + 2], "") == 0)
          DBFWriteNULLAttribute(hDBF, iRecord, i);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
          DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
      {
          if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                          &date.day))
          {
              DBFWriteDateAttribute(hDBF, iRecord, i, &date);
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5043):**

  ```lm2
  geo\shapelib\DBFGetFieldInfo(input_psDBF input_iField input_pszFieldName input_pnWidth input_pnDecimals)
  ```

  **C implementation:** [dbfopen.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1328)

  Source: [shapefil.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-520) · [LMX adapter: geo.lm2:5030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5030) · [dbfadd.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_dd4e9e59dd08320b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:520 (shapelib: DBFGetFieldInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-520) · [LMX adapter: geo.lm2:5030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5030)

- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5000)

  **Upstream usage excerpt:**

  ```c

  if (bHeader)
  {
      for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
      {
          const char chNativeType = DBFGetNativeFieldType(hDBF, i);
          const DBFFieldType eType =
              DBFGetFieldInfo(hDBF, i, szTitle, &nWidth, &nDecimals);

          const char *pszTypeName = NULL;
          if (eType == FTString)
              pszTypeName = "String";
          else if (eType == FTInteger)
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5000):**

  ```lm2
  geo\shapelib\DBFGetNativeFieldType(input_hDBF input_iField)
  ```

  **C implementation:** [dbfopen.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1808)

  Source: [shapefil.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-571) · [LMX adapter: geo.lm2:4993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4993) · [dbfdump.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-87)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_7dd94e292b6d6e8d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:571 (shapelib: DBFGetNativeFieldType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-571) · [LMX adapter: geo.lm2:4993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4993)

- [`geo\DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L4620)

  **Upstream usage excerpt:**

  ```c
             DBFGetFieldCount(hDBF));
      DBFClose(hDBF);
      return 3;
  }

  const int iRecord = DBFGetRecordCount(hDBF);

  SHPDate date;
  char boolean;

  // Loop assigning the new field values.
  for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
  {
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L4620):**

  ```lm2
  geo\shapelib\DBFGetRecordCount(input_psDBF)
  ```

  <a id="worked-capi_f8c7fffdff3fb2f1"></a>
  **LMX example · `DBFGetRecordCount`**

  Compare the result of `DBFGetRecordCount` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := geo\shapelib\DBFGetRecordCount(psDBF)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [dbfopen.c:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1315)

  Source: [shapefil.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-504) · [LMX adapter: geo.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4610) · [dbfadd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f8c7fffdff3fb2f1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:504 (shapelib: DBFGetRecordCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-504) · [LMX adapter: geo.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4610)

- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L5025)

  **Upstream usage excerpt:**

  ```c
  /*      Print the record according to the type and formatting           */
  /*      information implicit in the DBF field description.              */
  /* -------------------------------------------------------------------- */
  if (!bRaw)
  {
      if (DBFIsAttributeNULL(hDBF, iRecord, i))
      {
          if (eType == FTString)
              sprintf(szFormat, "%%-%ds", nWidth);
          else
              sprintf(szFormat, "%%%ds", nWidth);

          printf(szFormat, "(NULL)");
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L5025):**

  ```lm2
  geo\shapelib\DBFIsAttributeNULL(input_hDBF input_iShape input_iField)
  ```

  **C implementation:** [dbfopen.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1286)

  Source: [shapefil.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-537) · [LMX adapter: geo.lm2:5016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5016) · [dbfdump.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-160)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1cd9ebcaca83029b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:537 (shapelib: DBFIsAttributeNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-537) · [LMX adapter: geo.lm2:5016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5016)

- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L5011)

  **Upstream usage excerpt:**

  ```c
          }

          fflush(stdout);
      }

      if (DBFIsRecordDeleted(hDBF, iRecord))
          printf("(DELETED)");

      printf("\n");
  }

  DBFClose(hDBF);
  free(panWidth);
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L5011):**

  ```lm2
  geo\shapelib\DBFIsRecordDeleted(input_psDBF input_iShape)
  ```

  **C implementation:** [dbfopen.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1845)

  Source: [shapefil.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-562) · [LMX adapter: geo.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5004) · [dbfdump.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_19f0b0ac9cd76dc8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:562 (shapelib: DBFIsRecordDeleted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-562) · [LMX adapter: geo.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5004)

- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4829)

  **Call shape [`DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4829):**

  ```lm2
  geo\shapelib\DBFMarkRecordDeleted(input_psDBF input_iShape input_bIsDeleted)
  ```

  **C implementation:** [dbfopen.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1869)

  Source: [shapefil.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-563) · [LMX adapter: geo.lm2:4820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4820)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_2ed6d5cb1774045e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:563 (shapelib: DBFMarkRecordDeleted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-563) · [LMX adapter: geo.lm2:4820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4820)

- [`geo\DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L4633)

  Normally only 254 characters should be used. We tolerate 255 historically

  **Upstream usage excerpt:**

  ```c
  {
      printf("dbfadd xbase_file field_values\n");
      return EXIT_FAILURE;
  }

  DBFHandle hDBF = DBFOpen(argv[1], "r+b");
  if (hDBF == NULL)
  {
      printf("DBFOpen(%s,\"rb+\") failed.\n", argv[1]);
      return 2;
  }

  // Do we have the correct number of arguments?
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L4633):**

  ```lm2
  geo\shapelib\DBFOpen(input_pszDBFFile input_pszAccess)
  ```

  **C implementation:** [dbfopen.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-304)

  Source: [shapefil.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-488) · [LMX adapter: geo.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4625) · [shapefil.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-491) · [LMX adapter: geo.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4625)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5bac70c4629dca64).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:491 (shapelib: DBFOpen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-491) · [LMX adapter: geo.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4625)

- [`geo\DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5087)

  **Call shape [`DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5087):**

  ```lm2
  geo\shapelib\DBFOpenLL(input_pszDBFFile input_pszAccess input_psHooks)
  ```

  **C implementation:** [dbfopen.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-337)

  Source: [shapefil.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-493) · [LMX adapter: geo.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5077)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_ed7a8a5e03b1f371).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:493 (shapelib: DBFOpenLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-493) · [LMX adapter: geo.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5077)

- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4783)

  **Call shape [`DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4783):**

  ```lm2
  geo\shapelib\DBFReadDateAttribute(input_hDBF input_iShape input_iField)
  ```

  **C implementation:** [dbfopen.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1195)

  Source: [shapefil.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-535) · [LMX adapter: geo.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4774)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_bfa5338d8e437c00).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:535 (shapelib: DBFReadDateAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-535) · [LMX adapter: geo.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4774)

- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4796)

  **Upstream usage excerpt:**

  ```c
      break;

  case FTDouble:
      sprintf(szFormat, "%%%d.%dlf", nWidth, nDecimals);
      printf(szFormat,
             DBFReadDoubleAttribute(hDBF, iRecord, i));
      break;

  case FTLogical:
      sprintf(szFormat, "%%-%ds", nWidth);
      printf(szFormat,
             DBFReadLogicalAttribute(hDBF, iRecord, i));
      break;
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4796):**

  ```lm2
  geo\shapelib\DBFReadDoubleAttribute(input_hDBF input_iShape input_iField)
  ```

  **C implementation:** [dbfopen.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1151)

  Source: [shapefil.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-529) · [LMX adapter: geo.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4787) · [dbfdump.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-189)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_3510e59544563123).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:529 (shapelib: DBFReadDoubleAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-529) · [LMX adapter: geo.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4787)

- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4809)

  **Upstream usage excerpt:**

  ```c
      break;

  case FTInteger:
      sprintf(szFormat, "%%%dd", nWidth);
      printf(szFormat,
             DBFReadIntegerAttribute(hDBF, iRecord, i));
      break;

  case FTDouble:
      sprintf(szFormat, "%%%d.%dlf", nWidth, nDecimals);
      printf(szFormat,
             DBFReadDoubleAttribute(hDBF, iRecord, i));
      break;
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4809):**

  ```lm2
  geo\shapelib\DBFReadIntegerAttribute(input_hDBF input_iShape input_iField)
  ```

  **C implementation:** [dbfopen.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1133)

  Source: [shapefil.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-527) · [LMX adapter: geo.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4800) · [dbfdump.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-183)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_716cc2a20e8c852a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:527 (shapelib: DBFReadIntegerAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-527) · [LMX adapter: geo.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4800)

- [`geo\DBFReadLogicalAttribute`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e6eb346035c2fa30)

  **Call form `DBFReadLogicalAttribute`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **Upstream usage excerpt:**

  ```c
                  break;

              case FTLogical:
                  sprintf(szFormat, "%%-%ds", nWidth);
                  printf(szFormat,
                         DBFReadLogicalAttribute(hDBF, iRecord, i));
                  break;

              default:
                  break;
          }
      }
  }
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **C implementation:** [dbfopen.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1183)

  Source: [shapefil.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-534) · [LMX description: geospatial_shapelib.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-72) · [dbfdump.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-195)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e6eb346035c2fa30).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:534 (shapelib: DBFReadLogicalAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-534) · [LMX description: geospatial_shapelib.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-72)

- [`geo\DBFReadStringAttribute`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_bbb4707e8936138d)

  **Call form `DBFReadStringAttribute`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **Upstream usage excerpt:**

  ```c
  {
      case FTString:
      case FTDate:
          sprintf(szFormat, "%%-%ds", nWidth);
          printf(szFormat,
                 DBFReadStringAttribute(hDBF, iRecord, i));
          break;

      case FTInteger:
          sprintf(szFormat, "%%%dd", nWidth);
          printf(szFormat,
                 DBFReadIntegerAttribute(hDBF, iRecord, i));
          break;
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **C implementation:** [dbfopen.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1170)

  Source: [shapefil.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-532) · [LMX description: geospatial_shapelib.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-73) · [dbfdump.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=en#line-177)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_bbb4707e8936138d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:532 (shapelib: DBFReadStringAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-532) · [LMX description: geospatial_shapelib.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-73)

- [`geo\DBFReadTuple`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a6f5a02774453f3e)

  **Call form `DBFReadTuple`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [dbfopen.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1729)

  Source: [shapefil.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-558) · [LMX description: geospatial_shapelib.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a6f5a02774453f3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:558 (shapelib: DBFReadTuple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-558) · [LMX description: geospatial_shapelib.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-74)

- [`geo\DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L4713)

  **Call shape [`DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L4713):**

  ```lm2
  geo\shapelib\DBFReorderFields(input_psDBF input_panMap)
  ```

  **C implementation:** [dbfopen.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2045)

  Source: [shapefil.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-514) · [LMX adapter: geo.lm2:4706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4706)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_0abc0284029bac60).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:514 (shapelib: DBFReorderFields)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-514) · [LMX adapter: geo.lm2:4706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4706)

- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L4923)

  **Call shape [`DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L4923):**

  ```lm2
  geo\shapelib\DBFSetLastModifiedDate(input_psDBF input_nYYSince1900 input_nMM input_nDD)
  ```

  **C implementation:** [dbfopen.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-290)

  Source: [shapefil.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-575) · [LMX adapter: geo.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4913)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1f93d707183c4eb5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:575 (shapelib: DBFSetLastModifiedDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-575) · [LMX adapter: geo.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4913)

- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4735)

  **Call shape [`DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4735):**

  ```lm2
  geo\shapelib\DBFSetWriteEndOfFileChar(input_psDBF input_bWriteFlag)
  ```

  **C implementation:** [dbfopen.c:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2464)

  Source: [shapefil.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-578) · [LMX adapter: geo.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4729)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_623f678b414e0653).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:578 (shapelib: DBFSetWriteEndOfFileChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-578) · [LMX adapter: geo.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4729)

- [`geo\DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L4503)

  **Call shape [`DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L4503):**

  ```lm2
  geo\shapelib\DBFUpdateHeader(input_hDBF)
  ```

  **C implementation:** [dbfopen.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-256)

  Source: [shapefil.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-570) · [LMX adapter: geo.lm2:4494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4494)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_3c5a2d8e9b7ed53a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:570 (shapelib: DBFUpdateHeader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-570) · [LMX adapter: geo.lm2:4494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4494)

- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4939)

  **Upstream usage excerpt:**

  ```c
  else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
  {
      if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                      &date.day))
      {
          DBFWriteDateAttribute(hDBF, iRecord, i, &date);
      }
  }
  else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTLogical)
  {
      if (1 == sscanf(argv[i + 2], "%c", &boolean))
      {
          DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4939):**

  ```lm2
  geo\shapelib\DBFWriteDateAttribute(input_hDBF input_iShape input_iField input_dateFieldValue)
  ```

  **C implementation:** [dbfopen.c:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1653)

  Source: [shapefil.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-553) · [LMX adapter: geo.lm2:4928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4928) · [dbfadd.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b580c8c6eb4a9194).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:553 (shapelib: DBFWriteDateAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-553) · [LMX adapter: geo.lm2:4928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4928)

- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4893)

  **Upstream usage excerpt:**

  ```c
                  DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
              }
          }
          else

              DBFWriteDoubleAttribute(hDBF, iRecord, i, atof(argv[i + 2]));
      }

      DBFClose(hDBF);

      return 0;
  }
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4893):**

  ```lm2
  geo\shapelib\DBFWriteDoubleAttribute(input_hDBF input_iShape input_iField input_dFieldValue)
  ```

  **C implementation:** [dbfopen.c:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1586)

  Source: [shapefil.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-542) · [LMX adapter: geo.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4882) · [dbfadd.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e5c0acacfee7701e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:542 (shapelib: DBFWriteDoubleAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-542) · [LMX adapter: geo.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4882)

  <a id="scenario-more_science_attribute_table_roundtrip"></a>
  **Writing a Shapefile attribute table**

  Create a DBF attribute table with a numeric HEIGHT field and write 31.25. Close the table and reopen it for reading.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/geospatial_shapelib.lm2"

  AttributeTableRoundtrip:
      return: int
      run:
          geo\shapelib\DBFHandle: table := geo\DBFCreate("attributes.dbf")
          Standard\assert(table != 0)
          Standard\assert(geo\DBFAddField(table "HEIGHT" ShapelibNative\doubleField() 10 2) = 0)
          Standard\assert(geo\DBFWriteDoubleAttribute(table 0 0 31.25))
          geo\DBFClose(table)
          table := geo\DBFOpen("attributes.dbf" "rb")
          Standard\assert(table != 0)
          Standard\assert(geo\DBFGetRecordCount(table) = 1 && geo\DBFGetFieldCount(table) = 1)
          Standard\assert(geo\DBFReadDoubleAttribute(table 0 0) = 31.25)
          geo\DBFClose(table)
          Standard\assert(Standard\remove("attributes.dbf") = 0)
          Standard\puts("DBF: one record; HEIGHT = 31.25")
          return: 0
  ```

  The table has one record and one field, and the value reads back as 31.25. Close it and remove the temporary .dbf file.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_attribute_table_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_attribute_table_roundtrip.lm3&lang=en&ref=main#line-1)

- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4909)

  **Call shape [`DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4909):**

  ```lm2
  geo\shapelib\DBFWriteIntegerAttribute(input_hDBF input_iShape input_iField input_nFieldValue)
  ```

  **C implementation:** [dbfopen.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1599)

  Source: [shapefil.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-540) · [LMX adapter: geo.lm2:4898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4898)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9293fdbbd018212a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:540 (shapelib: DBFWriteIntegerAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-540) · [LMX adapter: geo.lm2:4898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4898)

- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4845)

  **Upstream usage excerpt:**

  ```c
      }
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTLogical)
      {
          if (1 == sscanf(argv[i + 2], "%c", &boolean))
          {
              DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
          }
      }
      else

          DBFWriteDoubleAttribute(hDBF, iRecord, i, atof(argv[i + 2]));
  }

  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4845):**

  ```lm2
  geo\shapelib\DBFWriteLogicalAttribute(input_hDBF input_iShape input_iField input_lFieldValue)
  ```

  **C implementation:** [dbfopen.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1639)

  Source: [shapefil.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-550) · [LMX adapter: geo.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4834) · [dbfadd.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a1fb3a21a8baaaf0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:550 (shapelib: DBFWriteLogicalAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-550) · [LMX adapter: geo.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4834)

- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4816)

  **Upstream usage excerpt:**

  ```c

  // Loop assigning the new field values.
  for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
  {
      if (strcmp(argv[i + 2], "") == 0)
          DBFWriteNULLAttribute(hDBF, iRecord, i);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
          DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
      {
          if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                          &date.day))
          {
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4816):**

  ```lm2
  geo\shapelib\DBFWriteNULLAttribute(input_hDBF input_iShape input_iField)
  ```

  **C implementation:** [dbfopen.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1628)

  Source: [shapefil.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-547) · [LMX adapter: geo.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4800) · [dbfadd.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e04316de78b858f3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:547 (shapelib: DBFWriteNULLAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-547) · [LMX adapter: geo.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4800)

- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4861)

  **Upstream usage excerpt:**

  ```c
  for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
  {
      if (strcmp(argv[i + 2], "") == 0)
          DBFWriteNULLAttribute(hDBF, iRecord, i);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
          DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
      {
          if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                          &date.day))
          {
              DBFWriteDateAttribute(hDBF, iRecord, i, &date);
          }
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4861):**

  ```lm2
  geo\shapelib\DBFWriteStringAttribute(input_hDBF input_iShape input_iField input_pszFieldValue)
  ```

  **C implementation:** [dbfopen.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1614)

  Source: [shapefil.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-544) · [LMX adapter: geo.lm2:4850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4850) · [dbfadd.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=en#line-56)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_3a6e4069fc0c46fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:544 (shapelib: DBFWriteStringAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-544) · [LMX adapter: geo.lm2:4850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4850)

- [`geo\DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L4769)

  **Call shape [`DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L4769):**

  ```lm2
  geo\shapelib\DBFWriteTuple(input_psDBF input_hEntity input_pRawTuple)
  ```

  **C implementation:** [dbfopen.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1677)

  Source: [shapefil.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-559) · [LMX adapter: geo.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4760)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5b96a251d6b58187).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:559 (shapelib: DBFWriteTuple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-559) · [LMX adapter: geo.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4760)

<a id="example-capi_cf7b23ed3f7790a9"></a>
#### LMX example · `DBFGetFieldCount`

An open DBF attribute table has a text field `NAME` and a numeric field `VALUE`. Count columns before reading rows.

```lm2
ColumnCount:
    const: geo\shapelib\DBFHandle: dbf
    return: int
    run:
        return: geo\shapelib\DBFGetFieldCount(dbf)
```

The result is 2. Adding rows does not change the number of fields.

[`DBFGetFieldCount`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_cf7b23ed3f7790a9) · [Reference inputs](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2#L60)

**Practical examples**

- [Writing a Shapefile attribute table](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#scenario-more_science_attribute_table_roundtrip)

<a id="family-geometry-files"></a>
### Geometry files and spatial trees

| Arguments | Meaning and use |
| --- | --- |
| `hSHP`, `psObject`, `hTree`, `hSBN`, `hDiskTree` | Open SHP, shape object and spatial index. |
| `nVertices`, `padfX`, `padfY`, `padfZ` | Vertex count and equally sized coordinate arrays. |
| `nParts`, `panPartStart`, `panPartType` | Shape-part count, part start indices and part types. |
| `nShapeType`, `nSHPType`, `iShape`, `nShapeId`, `panShapeId` | Shape type and IDs of objects to read/write. |
| `pszShapeFile`, `pszFilename`, `pszSBNFilename`, `pszAccess`, `psHooks` | Path, access mode and file-I/O callbacks. |

- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5264)

  **Call shape [`SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5264):**

  ```lm2
  geo\shapelib\SASetupDefaultHooks(input_psHooks)
  ```

  **C implementation:** [safileio.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=en#line-91)

  Source: [shapefil.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-154) · [LMX adapter: geo.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5260)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_47bba231084448d8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:154 (shapelib: SASetupDefaultHooks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-154) · [LMX adapter: geo.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5260)

- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5269)

  **Call shape [`SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5269):**

  ```lm2
  geo\shapelib\SASetupUtf8Hooks(input_psHooks)
  ```

  **C implementation:** [safileio.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=en#line-172)

  Source: [shapefil.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-156) · [LMX adapter: geo.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5260)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f8a996e87e68f258).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:156 (shapelib: SASetupUtf8Hooks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-156) · [LMX adapter: geo.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5260)

- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4532)

  **Call shape [`SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4532):**

  ```lm2
  geo\shapelib\SBNCloseDiskTree(input_hSBN)
  ```

  **C implementation:** [sbnsearch.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-498)

  Source: [shapefil.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-405) · [LMX adapter: geo.lm2:4528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4528)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_4c3a95578d51f3cf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:405 (shapelib: SBNCloseDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-405) · [LMX adapter: geo.lm2:4528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4528)

- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5198)

  **Call shape [`SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5198):**

  ```lm2
  geo\shapelib\SBNOpenDiskTree(input_pszSBNFilename input_psHooks)
  ```

  **C implementation:** [sbnsearch.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-123)

  Source: [shapefil.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-402) · [LMX adapter: geo.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5190)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_04ea363aa761df7f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:402 (shapelib: SBNOpenDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-402) · [LMX adapter: geo.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5190)

- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5306)

  **Call shape [`SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5306):**

  ```lm2
  geo\shapelib\SBNSearchFreeIds(input_panShapeId)
  ```

  **C implementation:** [sbnsearch.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-1015)

  Source: [shapefil.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-417) · [LMX adapter: geo.lm2:5302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5302)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_fbd910666f5636af).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:417 (shapelib: SBNSearchFreeIds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-417) · [LMX adapter: geo.lm2:5302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5302)

- [`geo\SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L4561)

  **Upstream usage excerpt:**

  ```c
  /* -------------------------------------------------------------------- */
  SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

  if (hSHPOut == NULL)
  {
      SHPClose(hSHP);
      printf("Unable to create:%s\n", argv[2]);
      exit(1);
  }

  /* -------------------------------------------------------------------- */
  /*  Skim over the list of shapes, printing all the vertices.            */
  /* -------------------------------------------------------------------- */
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L4561):**

  ```lm2
  geo\shapelib\SHPClose(input_hSHP)
  ```

  **C implementation:** [shpopen.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-896)

  Source: [shapefil.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-316) · [LMX adapter: geo.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4557) · [shprewind.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-56)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_68ee366bec06b40a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:316 (shapelib: SHPClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-316) · [LMX adapter: geo.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4557)

- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4605)

  **Call shape [`SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4605):**

  ```lm2
  geo\shapelib\SHPCloseDiskTree(input_hDiskTree)
  ```

  **C implementation:** [shptree.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-704)

  Source: [shapefil.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-386) · [LMX adapter: geo.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4601)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_8f4de9ef3c1ecd4a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:386 (shapelib: SHPCloseDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-386) · [LMX adapter: geo.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4601)

- [`geo\SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5278)

  **Call shape [`SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5278):**

  ```lm2
  geo\shapelib\SHPComputeExtents(input_psObject)
  ```

  **C implementation:** [shpopen.c:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1203)

  Source: [shapefil.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-304) · [LMX adapter: geo.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5274)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b2ed158928c6df30).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:304 (shapelib: SHPComputeExtents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-304) · [LMX adapter: geo.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5274)

- [`geo\SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5158)

  **Upstream usage excerpt:**

  ```c
  SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

  /* -------------------------------------------------------------------- */
  /*      Create output shapefile.                                        */
  /* -------------------------------------------------------------------- */
  SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

  if (hSHPOut == NULL)
  {
      SHPClose(hSHP);
      printf("Unable to create:%s\n", argv[2]);
      exit(1);
  }
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5158):**

  ```lm2
  geo\shapelib\SHPCreate(input_pszShapeFile input_nShapeType)
  ```

  **C implementation:** [shpopen.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-992)

  Source: [shapefil.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-292) · [LMX adapter: geo.lm2:5151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5151) · [shprewind.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_11a4e0339e3e6710).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:292 (shapelib: SHPCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-292) · [LMX adapter: geo.lm2:5151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5151)

- [`geo\SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5173)

  **Call shape [`SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5173):**

  ```lm2
  geo\shapelib\SHPCreateLL(input_pszShapeFile input_nShapeType input_psHooks)
  ```

  **C implementation:** [shpopen.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1008)

  Source: [shapefil.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-293) · [LMX adapter: geo.lm2:5163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5163)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_7eeca180b22e557a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:293 (shapelib: SHPCreateLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-293) · [LMX adapter: geo.lm2:5163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5163)

- [`geo\SHPCreateObject`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b3659026b8636f48)

  **Call form `SHPCreateObject`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **Upstream usage excerpt:**

  ```c

  /* -------------------------------------------------------------------- */
  /*      Write the new entity to the shape file.                         */
  /* -------------------------------------------------------------------- */
  SHPObject *psObject =
      SHPCreateObject(nShapeType, -1, nParts, panParts, NULL, nVertices,
                      padfX, padfY, padfZ, padfM);
  SHPWriteObject(hSHP, -1, psObject);
  SHPDestroyObject(psObject);

  SHPClose(hSHP);

  free(panParts);
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **C implementation:** [shpopen.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1238)

  Source: [shapefil.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-306) · [LMX description: geospatial_shapelib.lmx:112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-112) · [shpadd.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpadd.c&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b3659026b8636f48).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:306 (shapelib: SHPCreateObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-306) · [LMX description: geospatial_shapelib.lmx:112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-112)

- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_0566945f89c56218)

  **Call form `SHPCreateSimpleObject`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shpopen.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1376)

  Source: [shapefil.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-311) · [LMX description: geospatial_shapelib.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_0566945f89c56218).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:311 (shapelib: SHPCreateSimpleObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-311) · [LMX description: geospatial_shapelib.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-113)

- [`geo\SHPCreateTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_31ecc794d54302bf)

  **Call form `SHPCreateTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shptree.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-80)

  Source: [shapefil.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-361) · [LMX description: geospatial_shapelib.lmx:114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_31ecc794d54302bf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:361 (shapelib: SHPCreateTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-361) · [LMX description: geospatial_shapelib.lmx:114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-114)

- [`geo\SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5283)

  **Upstream usage excerpt:**

  ```c
  {
      SHPObject *psShape = SHPReadObject(hSHP, i);
      if (SHPRewindObject(hSHP, psShape))
          nInvalidCount++;
      SHPWriteObject(hSHPOut, -1, psShape);
      SHPDestroyObject(psShape);
  }

  SHPClose(hSHP);
  SHPClose(hSHPOut);

  printf("%d objects rewound.\n", nInvalidCount);

  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5283):**

  ```lm2
  geo\shapelib\SHPDestroyObject(input_psObject)
  ```

  **C implementation:** [shpopen.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2859)

  Source: [shapefil.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-303) · [LMX adapter: geo.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5274) · [shprewind.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_7a08f69b99bbac8d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:303 (shapelib: SHPDestroyObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-303) · [LMX adapter: geo.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5274)

- [`geo\SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5292)

  **Call shape [`SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5292):**

  ```lm2
  geo\shapelib\SHPDestroyTree(input_hTree)
  ```

  **C implementation:** [shptree.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-227)

  Source: [shapefil.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-363) · [LMX adapter: geo.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5288)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5b182e810949179a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:363 (shapelib: SHPDestroyTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-363) · [LMX adapter: geo.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5288)

- [`geo\SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5072)

  **Upstream usage excerpt:**

  ```c

  int nShapeType;
  int nEntities;
  double adfMinBound[4];
  double adfMaxBound[4];
  SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

  /* -------------------------------------------------------------------- */
  /*      Create output shapefile.                                        */
  /* -------------------------------------------------------------------- */
  SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

  if (hSHPOut == NULL)
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5072):**

  ```lm2
  geo\shapelib\SHPGetInfo(input_hSHP input_pnEntities input_pnShapeType input_padfMinBound input_padfMaxBound)
  ```

  **C implementation:** [shpopen.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-963)

  Source: [shapefil.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-295) · [LMX adapter: geo.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5060) · [shprewind.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9b7c26a8f172ed1b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:295 (shapelib: SHPGetInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-295) · [LMX adapter: geo.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5060)

- [`geo\SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L4665)

  will be NULL as it is not necessary to keep the SHX file open

  **Upstream usage excerpt:**

  ```c
  }

  /* -------------------------------------------------------------------- */
  /*      Open the passed shapefile.                                      */
  /* -------------------------------------------------------------------- */
  SHPHandle hSHP = SHPOpen(argv[1], "rb");

  if (hSHP == NULL)
  {
      printf("Unable to open:%s\n", argv[1]);
      exit(1);
  }

  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L4665):**

  ```lm2
  geo\shapelib\SHPOpen(input_pszShapeFile input_pszAccess)
  ```

  <a id="worked-capi_b18d30bf83dba872"></a>
  **LMX example · `SHPOpen`**

  Collect the inputs of `SHPOpen` in one method description.

  ```lm2
  ReadSHPOpen:
      const: @char: pszShapeFile
      const: @char: pszAccess
      return: geo\shapelib\SHPHandle
      run:
          return: geo\shapelib\SHPOpen(pszShapeFile pszAccess)
  ```

  Calling `run` yields a `SHPHandle` value that another method of the same input type can receive.

  **C implementation:** [shpopen.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-225)

  Source: [shapefil.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-272) · [LMX adapter: geo.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4657) · [shapefil.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-273) · [LMX adapter: geo.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4657)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b18d30bf83dba872).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:273 (shapelib: SHPOpen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-273) · [LMX adapter: geo.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4657)

- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5186)

  **Call shape [`SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5186):**

  ```lm2
  geo\shapelib\SHPOpenDiskTree(input_pszQIXFilename input_psHooks)
  ```

  **C implementation:** [shptree.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-674)

  Source: [shapefil.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-383) · [LMX adapter: geo.lm2:5178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5178)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_8a06921562df298b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:383 (shapelib: SHPOpenDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-383) · [LMX adapter: geo.lm2:5178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5178)

- [`geo\SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5115)

  **Call shape [`SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5115):**

  ```lm2
  geo\shapelib\SHPOpenLL(input_pszShapeFile input_pszAccess input_psHooks)
  ```

  **C implementation:** [shpopen.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-259)

  Source: [shapefil.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-275) · [LMX adapter: geo.lm2:5105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5105)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_8937de5c81c6209b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:275 (shapelib: SHPOpenLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-275) · [LMX adapter: geo.lm2:5105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5105)

- [`geo\SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5146)

  **Call shape [`SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5146):**

  ```lm2
  geo\shapelib\SHPOpenLLEx(input_pszShapeFile input_pszAccess input_psHooks input_bRestoreSHX)
  ```

  **C implementation:** [shpopen.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-630)

  Source: [shapefil.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-278) · [LMX adapter: geo.lm2:5134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5134)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_8c58646909f7a763).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:278 (shapelib: SHPOpenLLEx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-278) · [LMX adapter: geo.lm2:5134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5134)

- [`geo\SHPPartTypeName`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_991d29616347106a)

  **Call form `SHPPartTypeName`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **Upstream usage excerpt:**

  ```c
  for (int j = 0, iPart = 1; j < psShape->nVertices; j++)
  {
      const char *pszPartType = "";

      if (j == 0 && psShape->nParts > 0)
          pszPartType = SHPPartTypeName(psShape->panPartType[0]);

      const char *pszPlus;
      if (iPart < psShape->nParts && psShape->panPartStart[iPart] == j)
      {
          pszPartType = SHPPartTypeName(psShape->panPartType[iPart]);
          iPart++;
          pszPlus = "+";
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **C implementation:** [shpopen.c:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2828)

  Source: [shapefil.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-320) · [LMX description: geospatial_shapelib.lmx:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-122) · [shpdump.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpdump.c&lang=en#line-134)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_991d29616347106a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:320 (shapelib: SHPPartTypeName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-320) · [LMX description: geospatial_shapelib.lmx:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-122)

- [`geo\SHPReadObject`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_2fe98898c5771bee)

  **Call form `SHPReadObject`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **Upstream usage excerpt:**

  ```c
  /* -------------------------------------------------------------------- */
  int nInvalidCount = 0;

  for (int i = 0; i < nEntities; i++)
  {
      SHPObject *psShape = SHPReadObject(hSHP, i);
      if (SHPRewindObject(hSHP, psShape))
          nInvalidCount++;
      SHPWriteObject(hSHPOut, -1, psShape);
      SHPDestroyObject(psShape);
  }

  SHPClose(hSHP);
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **C implementation:** [shpopen.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1963)

  Source: [shapefil.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-299) · [LMX description: geospatial_shapelib.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-123) · [shprewind.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-68)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_2fe98898c5771bee).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:299 (shapelib: SHPReadObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-299) · [LMX description: geospatial_shapelib.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-123)

- [`geo\SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5129)

  **Call shape [`SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5129):**

  ```lm2
  geo\shapelib\SHPRestoreSHX(input_pszShapeFile input_pszAccess input_psHooks)
  ```

  **C implementation:** [shpopen.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-653)

  Source: [shapefil.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-282) · [LMX adapter: geo.lm2:5119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5119)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_55725f896c611139).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:282 (shapelib: SHPRestoreSHX)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-282) · [LMX adapter: geo.lm2:5119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5119)

- [`geo\SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5055)

  **Upstream usage excerpt:**

  ```c
  int nInvalidCount = 0;

  for (int i = 0; i < nEntities; i++)
  {
      SHPObject *psShape = SHPReadObject(hSHP, i);
      if (SHPRewindObject(hSHP, psShape))
          nInvalidCount++;
      SHPWriteObject(hSHPOut, -1, psShape);
      SHPDestroyObject(psShape);
  }

  SHPClose(hSHP);
  SHPClose(hSHPOut);
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5055):**

  ```lm2
  geo\shapelib\SHPRewindObject(input_hSHP input_psObject)
  ```

  **C implementation:** [shpopen.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2999)

  Source: [shapefil.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-314) · [LMX adapter: geo.lm2:5048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5048) · [shprewind.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_25914c3275f012fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:314 (shapelib: SHPRewindObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-314) · [LMX adapter: geo.lm2:5048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5048)

- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L4951)

  type. It is illegal to free at hand any of the pointer members of the SHPObject structure

  **Call shape [`SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L4951):**

  ```lm2
  geo\shapelib\SHPSetFastModeReadObject(input_hSHP input_bFastMode)
  ```

  **C implementation:** [shpopen.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-942)

  Source: [shpopen.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-941) · [shapefil.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-289) · [LMX adapter: geo.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4944)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a0282fee59cb9890).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:290 (shapelib: SHPSetFastModeReadObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-290) · [LMX adapter: geo.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4944)

- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5255)

  **Call shape [`SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5255):**

  ```lm2
  geo\shapelib\SHPTreeAddShapeId(input_hTree input_psObject)
  ```

  **C implementation:** [shptree.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-488)

  Source: [shapefil.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-367) · [LMX adapter: geo.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5248)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5f7510919ab37825).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:367 (shapelib: SHPTreeAddShapeId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-367) · [LMX adapter: geo.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5248)

- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5297)

  **Call shape [`SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5297):**

  ```lm2
  geo\shapelib\SHPTreeTrimExtraNodes(input_hTree)
  ```

  **C implementation:** [shptree.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-659)

  Source: [shapefil.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-369) · [LMX adapter: geo.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5288)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_85395151d9e10ae6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:369 (shapelib: SHPTreeTrimExtraNodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-369) · [LMX adapter: geo.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5288)

- [`geo\SHPTypeName`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_613f2e10d654faa4)

  **Call form `SHPTypeName`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **Upstream usage excerpt:**

  ```c
  int nShapeType;
  double adfMinBound[4];
  double adfMaxBound[4];
  SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

  printf("Shapefile Type: %s   # of Shapes: %d\n\n", SHPTypeName(nShapeType),
         nEntities);

  printf("File Bounds: (%.*g,%.*g,%.*g,%.*g)\n"
         "         to  (%.*g,%.*g,%.*g,%.*g)\n",
         nPrecision, adfMinBound[0], nPrecision, adfMinBound[1], nPrecision,
         adfMinBound[2], nPrecision, adfMinBound[3], nPrecision,
         adfMaxBound[0], nPrecision, adfMaxBound[1], nPrecision,
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **C implementation:** [shpopen.c:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2773)

  Source: [shapefil.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-319) · [LMX description: geospatial_shapelib.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-132) · [shpdump.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpdump.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_613f2e10d654faa4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:319 (shapelib: SHPTypeName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-319) · [LMX description: geospatial_shapelib.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=en#line-132)

- [`geo\SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L4566)

  **Call shape [`SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L4566):**

  ```lm2
  geo\shapelib\SHPWriteHeader(input_hSHP)
  ```

  **C implementation:** [shpopen.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-62)

  Source: [shapefil.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-317) · [LMX adapter: geo.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4557)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_6f7d8482a9651d68).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:317 (shapelib: SHPWriteHeader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-317) · [LMX adapter: geo.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4557)

- [`geo\SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L4965)

  **Upstream usage excerpt:**

  ```c
  for (int i = 0; i < nEntities; i++)
  {
      SHPObject *psShape = SHPReadObject(hSHP, i);
      if (SHPRewindObject(hSHP, psShape))
          nInvalidCount++;
      SHPWriteObject(hSHPOut, -1, psShape);
      SHPDestroyObject(psShape);
  }

  SHPClose(hSHP);
  SHPClose(hSHPOut);

  printf("%d objects rewound.\n", nInvalidCount);
  ```

  Provide SHP and DBF files. Pass the names, fields and coordinates as arguments. Example license — MIT.

  **Call shape [`SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L4965):**

  ```lm2
  geo\shapelib\SHPWriteObject(input_hSHP input_iShape input_psObject)
  ```

  **C implementation:** [shpopen.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1390)

  Source: [shapefil.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-300) · [LMX adapter: geo.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4956) · [shprewind.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_230f57fb958e9660).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:300 (shapelib: SHPWriteObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-300) · [LMX adapter: geo.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4956)

- [`geo\SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5228)

  **Call shape [`SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5228):**

  ```lm2
  geo\shapelib\SHPWriteTree(input_hTree input_pszFilename)
  ```

  **C implementation:** [shptree.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-1042)

  Source: [shapefil.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-365) · [LMX adapter: geo.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5221)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_4f9b22497cf685ed).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:365 (shapelib: SHPWriteTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-365) · [LMX adapter: geo.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5221)

- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5243)

  **Call shape [`SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5243):**

  ```lm2
  geo\shapelib\SHPWriteTreeLL(input_hTree input_pszFilename input_psHooks)
  ```

  **C implementation:** [shptree.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-1055)

  Source: [shapefil.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-393) · [LMX adapter: geo.lm2:5233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5233)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_82676b43bf6f6f65).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [C source: shapefil.h:393 (shapelib: SHPWriteTreeLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=en#line-393) · [LMX adapter: geo.lm2:5233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5233)

<a id="family-grid"></a>
### Geographic grid cells

| Arguments | Meaning and use |
| --- | --- |
| `h`, `h3`, `origin`, `start`, `end`, `destination`, `parent`, `child` | H3 cell indices for neighbors, paths and hierarchy. |
| `res`, `parentRes`, `childRes` | H3 resolution 0–15: lower for a parent, higher for a child. |
| `k` | Search radius in grid steps. |
| `h3Set`, `numHexes`, `compactedSet`, `numCompacted`, `children`, `out` | Input/output cell sets and counts; query the required result-array size with the corresponding size operation first. |
| `str`, `childPos` | Text H3 index or a child’s ordinal position in the hierarchy. |

- [`geo\areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L2855)

  **Call shape [`areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L2855):**

  ```lm2
  geo\h3\areNeighborCells(input_origin input_destination input_out)
  ```

  **C implementation:** [directedEdge.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-38)

  Source: [h3api.h.in:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-699) · [LMX adapter: geo.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2846)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_f066040a58337ee6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:699 (h3: areNeighborCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-699) · [LMX adapter: geo.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2846)

- [`geo\cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2912)

  **Call shape [`cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2912):**

  ```lm2
  geo\h3\cellToCenterChild(input_h input_childRes input_child)
  ```

  **C implementation:** [h3Index.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-536)

  Source: [h3api.h.in:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-616) · [LMX adapter: geo.lm2:2903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2903)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_24d3ff62be974c3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:616 (h3: cellToCenterChild)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-616) · [LMX adapter: geo.lm2:2903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2903)

- [`geo\cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L3045)

  **Call shape [`cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L3045):**

  ```lm2
  geo\h3\cellToChildPos(input_child input_parentRes input_out)
  ```

  **C implementation:** [h3Index.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1387)

  Source: [h3api.h.in:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-626) · [LMX adapter: geo.lm2:3036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3036)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_af917a3d95a1071f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:626 (h3: cellToChildPos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-626) · [LMX adapter: geo.lm2:3036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3036)

- [`geo\cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2925)

  **Call shape [`cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2925):**

  ```lm2
  geo\h3\cellToChildren(input_h input_childRes input_children)
  ```

  **C implementation:** [h3Index.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-499)

  Source: [h3api.h.in:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-606) · [LMX adapter: geo.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2916)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_ce305b84260d8c92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:606 (h3: cellToChildren)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-606) · [LMX adapter: geo.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2916)

- [`geo\cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L3058)

  **Call shape [`cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L3058):**

  ```lm2
  geo\h3\cellToChildrenSize(input_h input_childRes input_out)
  ```

  **C implementation:** [h3Index.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-460)

  Source: [h3api.h.in:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-602) · [LMX adapter: geo.lm2:3049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3049)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_35d29cbc456ab3eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:602 (h3: cellToChildrenSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-602) · [LMX adapter: geo.lm2:3049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3049)

- [`geo\cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L2898)

  **Call shape [`cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L2898):**

  ```lm2
  geo\h3\cellToLocalIj(input_origin input_h3 input_mode input_out)
  ```

  **C implementation:** [localij.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-536)

  Source: [h3api.h.in:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-853) · [LMX adapter: geo.lm2:2887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2887)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_44dcf5cef7bc75fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:853 (h3: cellToLocalIj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-853) · [LMX adapter: geo.lm2:2887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2887)

- [`geo\cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2938)

  **Call shape [`cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2938):**

  ```lm2
  geo\h3\cellToParent(input_h input_parentRes input_parent)
  ```

  **C implementation:** [h3Index.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-416)

  Source: [h3api.h.in:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-592) · [LMX adapter: geo.lm2:2929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2929)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_bd4a8e78ad46336b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:592 (h3: cellToParent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-592) · [LMX adapter: geo.lm2:2929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2929)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_cell_parent_aggregation.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_cell_parent_aggregation.lm3&lang=en&ref=main#line-1)

- [`geo\childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L3299)

  **Call shape [`childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L3299):**

  ```lm2
  geo\h3\childPosToCell(input_childPos input_parent input_childRes input_child)
  ```

  **C implementation:** [h3Index.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1467)

  Source: [h3api.h.in:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-636) · [LMX adapter: geo.lm2:3288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3288)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_dfe68878f3b85f2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:636 (h3: childPosToCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-636) · [LMX adapter: geo.lm2:3288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3288)

- [`geo\compactCells`](../../docs/core_catalog/bindings/geo.lm2#L3535)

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

  **Call shape [`compactCells`](../../docs/core_catalog/bindings/geo.lm2#L3535):**

  ```lm2
  geo\h3\compactCells(input_h3Set input_compactedSet input_numHexes)
  ```

  **C implementation:** [h3Index.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-556)

  Source: [h3api.h.in:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-645) · [LMX adapter: geo.lm2:3526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3526) · [compactCells.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_f6eeb618b6eec915).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:645 (h3: compactCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-645) · [LMX adapter: geo.lm2:3526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3526)

- [`geo\constructCell`](../../docs/core_catalog/bindings/geo.lm2#L3315)

  **Call shape [`constructCell`](../../docs/core_catalog/bindings/geo.lm2#L3315):**

  ```lm2
  geo\h3\constructCell(input_res input_baseCellNumber input_digits input_out)
  ```

  **C implementation:** [h3Index.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-135)

  Source: [h3api.h.in:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-545) · [LMX adapter: geo.lm2:3304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3304)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_266e7c3c6efa36af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:545 (h3: constructCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-545) · [LMX adapter: geo.lm2:3304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3304)

- [`geo\describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L2712)

  **Call shape [`describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L2712):**

  ```lm2
  geo\h3\describeH3Error(input_err)
  ```

  **C implementation:** [h3Index.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-74)

  Source: [h3api.h.in:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-121) · [LMX adapter: geo.lm2:2707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2707)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_0a6b17b8e1d27366).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:121 (h3: describeH3Error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-121) · [LMX adapter: geo.lm2:2707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2707)

- [`geo\getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L2741)

  **Call shape [`getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L2741):**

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

  **C implementation:** [h3Index.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-98)

  Source: [h3api.h.in:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-524) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_31873a8f9b583c71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:524 (h3: getBaseCellNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-524) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

- [`geo\getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3265)

  **Call shape [`getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3265):**

  ```lm2
  geo\h3\getIcosahedronFaces(input_h3 input_out)
  ```

  **C implementation:** [h3Index.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1249)

  Source: [h3api.h.in:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-691) · [LMX adapter: geo.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3258)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_60cd446ca5aea357).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:691 (h3: getIcosahedronFaces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-691) · [LMX adapter: geo.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3258)

- [`geo\getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L3031)

  **Call shape [`getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L3031):**

  ```lm2
  geo\h3\getIndexDigit(input_h input_res input_out)
  ```

  **C implementation:** [h3Index.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-116)

  Source: [h3api.h.in:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-535) · [LMX adapter: geo.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3022)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_51284a83e2fcf941).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:535 (h3: getIndexDigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-535) · [LMX adapter: geo.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3022)

- [`geo\getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L3386)

  **Call shape [`getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L3386):**

  ```lm2
  geo\h3\getNumCells(input_res input_out)
  ```

  **C implementation:** [latLng.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-279)

  Source: [h3api.h.in:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-482) · [LMX adapter: geo.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3379)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_956c9057ed34f8f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:482 (h3: getNumCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-482) · [LMX adapter: geo.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3379)

- [`geo\getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L3327)

  **Call shape [`getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L3327):**

  ```lm2
  geo\h3\getPentagons(input_res input_out)
  ```

  **C implementation:** [h3Index.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1337)

  Source: [h3api.h.in:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-504) · [LMX adapter: geo.lm2:3320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3320)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_4c8b23956a5abace).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:504 (h3: getPentagons)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-504) · [LMX adapter: geo.lm2:3320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3320)

- [`geo\getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3573)

  **Call shape [`getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3573):**

  ```lm2
  geo\h3\getRes0Cells(input_out)
  ```

  **C implementation:** [baseCells.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=en#line-931)

  Source: [h3api.h.in:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-493) · [LMX adapter: geo.lm2:3568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3568)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_4f07fc1f9ab79720).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:493 (h3: getRes0Cells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-493) · [LMX adapter: geo.lm2:3568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3568)

- [`geo\getResolution`](../../docs/core_catalog/bindings/geo.lm2#L2746)

  **Call shape [`getResolution`](../../docs/core_catalog/bindings/geo.lm2#L2746):**

  ```lm2
  geo\h3\getResolution(input_h)
  ```

  **C implementation:** [h3Index.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-87)

  Source: [h3api.h.in:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-513) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_8e6b9f63e55b313d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:513 (h3: getResolution)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-513) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

- [`geo\gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L2951)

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

  **Call shape [`gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L2951):**

  ```lm2
  geo\h3\gridDisk(input_origin input_k input_out)
  ```

  **C implementation:** [algos.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-201)

  Source: [h3api.h.in:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-281) · [LMX adapter: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942) · [neighbors.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fneighbors.c&lang=en#line-33)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_fc3c954075692378).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:281 (h3: gridDisk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-281) · [LMX adapter: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

- [`geo\gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2958)

  **Call shape [`gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2958):**

  ```lm2
  geo\h3\gridDiskUnsafe(input_origin input_k input_out)
  ```

  **C implementation:** [algos.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-649)

  Source: [h3api.h.in:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-262) · [LMX adapter: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_f739fc4c8ebe7ee0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:262 (h3: gridDiskUnsafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-262) · [LMX adapter: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

- [`geo\gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3402)

  **Call shape [`gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3402):**

  ```lm2
  geo\h3\gridDisksUnsafe(input_h3Set input_length input_k input_out)
  ```

  **C implementation:** [algos.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-767)

  Source: [h3api.h.in:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-277) · [LMX adapter: geo.lm2:3391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3391)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_575e3033f7fd3a21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:277 (h3: gridDisksUnsafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-277) · [LMX adapter: geo.lm2:3391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3391)

- [`geo\gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L2841)

  **Call shape [`gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L2841):**

  ```lm2
  geo\h3\gridPathCells(input_start input_end input_out)
  ```

  **C implementation:** [localij.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-768)

  Source: [h3api.h.in:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-844) · [LMX adapter: geo.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2832)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_dd0aafced9f18e7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:844 (h3: gridPathCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-844) · [LMX adapter: geo.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2832)

- [`geo\gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2882)

  **Call shape [`gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2882):**

  ```lm2
  geo\h3\gridPathCellsSize(input_start input_end input_size)
  ```

  **C implementation:** [localij.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-624)

  Source: [h3api.h.in:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-840) · [LMX adapter: geo.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2873)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2c4d276507f722f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:840 (h3: gridPathCellsSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-840) · [LMX adapter: geo.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2873)

- [`geo\gridRing`](../../docs/core_catalog/bindings/geo.lm2#L2965)

  **Call shape [`gridRing`](../../docs/core_catalog/bindings/geo.lm2#L2965):**

  ```lm2
  geo\h3\gridRing(input_origin input_k input_out)
  ```

  **C implementation:** [algos.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-369)

  Source: [h3api.h.in:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-305) · [LMX adapter: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_432ac1b89b76b0b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:305 (h3: gridRing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-305) · [LMX adapter: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

- [`geo\gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2972)

  **Call shape [`gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2972):**

  ```lm2
  geo\h3\gridRingUnsafe(input_origin input_k input_out)
  ```

  **C implementation:** [algos.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-797)

  Source: [h3api.h.in:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-302) · [LMX adapter: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_68e10bdd4d951359).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:302 (h3: gridRingUnsafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-302) · [LMX adapter: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

- [`geo\h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3190)

  **Call shape [`h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3190):**

  ```lm2
  geo\h3\h3ToString(input_h input_str input_sz)
  ```

  **C implementation:** [h3Index.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-196)

  Source: [h3api.h.in:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-562) · [LMX adapter: geo.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3181)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_40e67fe347553716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:562 (h3: h3ToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-562) · [LMX adapter: geo.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3181)

- [`geo\isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L2751)

  **Call shape [`isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L2751):**

  ```lm2
  geo\h3\isPentagon(input_h)
  ```

  **C implementation:** [h3Index.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-845)

  Source: [h3api.h.in:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-680) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_b10655bafa20744c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:680 (h3: isPentagon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-680) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

- [`geo\isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L2756)

  **Call shape [`isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L2756):**

  ```lm2
  geo\h3\isResClassIII(input_h)
  ```

  **C implementation:** [h3Index.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-838)

  Source: [h3api.h.in:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-672) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_610d238030215e20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:672 (h3: isResClassIII)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-672) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

- [`geo\isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L2761)

  **Call shape [`isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L2761):**

  ```lm2
  geo\h3\isValidCell(input_h)
  ```

  **C implementation:** [h3Index.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-343)

  Source: [h3api.h.in:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-572) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_0aeaebae5977e899).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:572 (h3: isValidCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-572) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

- [`geo\isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L2766)

  **Call shape [`isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L2766):**

  ```lm2
  geo\h3\isValidIndex(input_h)
  ```

  **C implementation:** [h3Index.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-388)

  Source: [h3api.h.in:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-583) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_db4208d0f2ad0004).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:583 (h3: isValidIndex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-583) · [LMX adapter: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

- [`geo\localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3206)

  **Call shape [`localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3206):**

  ```lm2
  geo\h3\localIjToCell(input_origin input_ij input_mode input_out)
  ```

  **C implementation:** [localij.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-570)

  Source: [h3api.h.in:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-862) · [LMX adapter: geo.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3195)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_cf491c4731dbb942).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:862 (h3: localIjToCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-862) · [LMX adapter: geo.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3195)

- [`geo\maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3271)

  **Call shape [`maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3271):**

  ```lm2
  geo\h3\maxFaceCount(input_h3 input_out)
  ```

  **C implementation:** [h3Index.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1233)

  Source: [h3api.h.in:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-688) · [LMX adapter: geo.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3258)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_7856ce16ab390a59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:688 (h3: maxFaceCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-688) · [LMX adapter: geo.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3258)

- [`geo\maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L3369)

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

  **Call shape [`maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L3369):**

  ```lm2
  geo\h3\maxGridDiskSize(input_k input_out)
  ```

  **C implementation:** [algos.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-169)

  Source: [h3api.h.in:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-259) · [LMX adapter: geo.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3362) · [neighbors.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fneighbors.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_cd976581dc68084a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:259 (h3: maxGridDiskSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-259) · [LMX adapter: geo.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3362)

- [`geo\maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L3375)

  **Call shape [`maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L3375):**

  ```lm2
  geo\h3\maxGridRingSize(input_k input_out)
  ```

  **C implementation:** [algos.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-345)

  Source: [h3api.h.in:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-299) · [LMX adapter: geo.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3362)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2e3d0bbfc419643b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:299 (h3: maxGridRingSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-299) · [LMX adapter: geo.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3362)

- [`geo\pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3558)

  **Call shape [`pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3558):**

  ```lm2
  geo\h3\pentagonCount()
  ```

  **C implementation:** [h3Index.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1329)

  Source: [h3api.h.in:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-501) · [LMX adapter: geo.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3553)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_b5117897b2caca08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:501 (h3: pentagonCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-501) · [LMX adapter: geo.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3553)

- [`geo\res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3563)

  **Call shape [`res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3563):**

  ```lm2
  geo\h3\res0CellCount()
  ```

  **C implementation:** [baseCells.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=en#line-922)

  Source: [h3api.h.in:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-490) · [LMX adapter: geo.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3553)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_cb5557d3d9934e9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:490 (h3: res0CellCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-490) · [LMX adapter: geo.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3553)

- [`geo\stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3283)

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

  **Call shape [`stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3283):**

  ```lm2
  geo\h3\stringToH3(input_str input_out)
  ```

  **C implementation:** [h3Index.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-179)

  Source: [h3api.h.in:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-554) · [LMX adapter: geo.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3276) · [distance.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fdistance.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_1e0c6888c45e6c9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:554 (h3: stringToH3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-554) · [LMX adapter: geo.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3276)

- [`geo\uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L3507)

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

  **Call shape [`uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L3507):**

  ```lm2
  geo\h3\uncompactCells(input_compactedSet input_numCompacted input_outSet input_numOut input_res)
  ```

  **C implementation:** [h3Index.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-779)

  Source: [h3api.h.in:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-661) · [LMX adapter: geo.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3493) · [compactCells.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2dc53834cea3e3c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:661 (h3: uncompactCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-661) · [LMX adapter: geo.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3493)

- [`geo\uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3488)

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

  **Call shape [`uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3488):**

  ```lm2
  geo\h3\uncompactCellsSize(input_compactedSet input_numCompacted input_res input_out)
  ```

  **C implementation:** [h3Index.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-806)

  Source: [h3api.h.in:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-656) · [LMX adapter: geo.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3476) · [compactCells.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_24aa6b1d4314f7e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:656 (h3: uncompactCellsSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-656) · [LMX adapter: geo.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3476)

<a id="family-navigation"></a>
### NMEA navigation messages

| Arguments | Meaning and use |
| --- | --- |
| `sentence`, `frame` | Input NMEA sentence and structure for the parsed fields of the selected message type. |
| `strict` | Enables strict format/checksum validation. |
| `date`, `time_`, `tm`, `ts` | Parsed date/time and destination for calendar time or a timestamp. |
| `f`, `new_scale` | minmea value/scale number and a new scale for rescaling. |
| `format`, `varargs`, `talker`, `id` | Parsing format with output arguments or sender/message-type identifiers. |

- [`geo\minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L3831)

  Check sentence validity and checksum. Returns true for valid sentences.

  **Call shape [`minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L3831):**

  ```lm2
  geo\minmea\minmea_check(input_sentence input_strict)
  ```

  <a id="worked-capi_ffe28c23608dfadc"></a>
  **LMX example · `minmea_check`**

  Record the answer from `minmea_check` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := geo\minmea\minmea_check(sentence strict)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [minmea.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-44)

  Source: [minmea.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-204) · [LMX adapter: geo.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3821) · [minmea.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-207) · [LMX adapter: geo.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3821)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_ffe28c23608dfadc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:207 (minmea: minmea_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-207) · [LMX adapter: geo.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3821)

- [`geo\minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L3767)

  Calculate raw sentence checksum. Does not check sentence integrity.

  **Call shape [`minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L3767):**

  ```lm2
  geo\minmea\minmea_checksum(input_sentence)
  ```

  **C implementation:** [minmea.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-29)

  Source: [minmea.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-199) · [LMX adapter: geo.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3760) · [minmea.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-202) · [LMX adapter: geo.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3760)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_72612dea011e4473).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:202 (minmea: minmea_checksum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-202) · [LMX adapter: geo.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3760)

- [`geo\minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4002)

  Convert GPS UTC date/time representation to a UNIX calendar time.

  **Call shape [`minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4002):**

  ```lm2
  geo\minmea\minmea_getdatetime(input_tm input_date input_time_)
  ```

  **C implementation:** [minmea.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-643)

  Source: [minmea.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-253) · [LMX adapter: geo.lm2:3992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3992) · [minmea.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-256) · [LMX adapter: geo.lm2:3992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3992)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_c1d1e5a55f0feeb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:256 (minmea: minmea_getdatetime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-256) · [LMX adapter: geo.lm2:3992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3992)

- [`geo\minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L3987)

  Convert GPS UTC date/time representation to a UNIX timestamp.

  **Call shape [`minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L3987):**

  ```lm2
  geo\minmea\minmea_gettime(input_ts input_date input_time_)
  ```

  **C implementation:** [minmea.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-665)

  Source: [minmea.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-258) · [LMX adapter: geo.lm2:3977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3977) · [minmea.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-261) · [LMX adapter: geo.lm2:3977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3977)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_d2bd8ac8ffe0feae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:261 (minmea: minmea_gettime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-261) · [LMX adapter: geo.lm2:3977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3977)

- [`geo\minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L3755)

  Check whether a character belongs to the set of characters allowed in a sentence data field.

  **Call shape [`minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L3755):**

  ```lm2
  geo\minmea\minmea_isfield(input_c)
  ```

  **Implementation in header:** [minmea.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-310) · [LMX adapter: geo.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3749)

  Source: [minmea.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-306) · [LMX adapter: geo.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3749) · [minmea.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-310) · [LMX adapter: geo.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3749)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_a204273c8c74d68f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:310 (minmea: minmea_isfield)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-310) · [LMX adapter: geo.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3749)

- [`geo\minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L3860)

  Parse a specific type of sentence. Return true on success.

  **Call shape [`minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L3860):**

  ```lm2
  geo\minmea\minmea_parse_gbs(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-395)

  Source: [minmea.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-240) · [LMX adapter: geo.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3850) · [minmea.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-243) · [LMX adapter: geo.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3850)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_b16e16f90adabc8f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:243 (minmea: minmea_parse_gbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-243) · [LMX adapter: geo.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3850)

- [`geo\minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L3874)

  **Upstream usage excerpt:**

  ```c
      }
  } break;

  case MINMEA_SENTENCE_GGA: {
      struct minmea_sentence_gga frame;
      if (minmea_parse_gga(&frame, line)) {
          printf(INDENT_SPACES "$xxGGA: fix quality: %d\n", frame.fix_quality);
      }
      else {
          printf(INDENT_SPACES "$xxGGA sentence is not parsed\n");
      }
  } break;

  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L3874):**

  ```lm2
  geo\minmea\minmea_parse_gga(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-445)

  Source: [minmea.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-245) · [LMX adapter: geo.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3865) · [example.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_c3d5f3b2f957ecaa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:245 (minmea: minmea_parse_gga)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-245) · [LMX adapter: geo.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3865)

- [`geo\minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L3888)

  **Call shape [`minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L3888):**

  ```lm2
  geo\minmea\minmea_parse_gll(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-502)

  Source: [minmea.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-247) · [LMX adapter: geo.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3879)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_c0a964df13f1aeac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:247 (minmea: minmea_parse_gll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-247) · [LMX adapter: geo.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3879)

- [`geo\minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L3902)

  **Call shape [`minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L3902):**

  ```lm2
  geo\minmea\minmea_parse_gsa(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-472)

  Source: [minmea.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-246) · [LMX adapter: geo.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3893)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_7bfd3430e1f19f99).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:246 (minmea: minmea_parse_gsa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-246) · [LMX adapter: geo.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3893)

- [`geo\minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L3916)

  **Upstream usage excerpt:**

  ```c
      }
  } break;

  case MINMEA_SENTENCE_GST: {
      struct minmea_sentence_gst frame;
      if (minmea_parse_gst(&frame, line)) {
          printf(INDENT_SPACES "$xxGST: raw latitude,longitude and altitude error deviation: (%d/%d,%d/%d,%d/%d)\n",
                  frame.latitude_error_deviation.value, frame.latitude_error_deviation.scale,
                  frame.longitude_error_deviation.value, frame.longitude_error_deviation.scale,
                  frame.altitude_error_deviation.value, frame.altitude_error_deviation.scale);
          printf(INDENT_SPACES "$xxGST fixed point latitude,longitude and altitude error deviation"
                 " scaled to one decimal place: (%d,%d,%d)\n",
                  minmea_rescale(&frame.latitude_error_deviation, 10),
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L3916):**

  ```lm2
  geo\minmea\minmea_parse_gst(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-525)

  Source: [minmea.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-248) · [LMX adapter: geo.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3907) · [example.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_7adef0d696e6d37a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:248 (minmea: minmea_parse_gst)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-248) · [LMX adapter: geo.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3907)

- [`geo\minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L3930)

  **Upstream usage excerpt:**

  ```c
      }
  } break;

  case MINMEA_SENTENCE_GSV: {
      struct minmea_sentence_gsv frame;
      if (minmea_parse_gsv(&frame, line)) {
          printf(INDENT_SPACES "$xxGSV: message %d of %d\n", frame.msg_nr, frame.total_msgs);
          printf(INDENT_SPACES "$xxGSV: satellites in view: %d\n", frame.total_sats);
          for (int i = 0; i < 4; i++)
              printf(INDENT_SPACES "$xxGSV: sat nr %d, elevation: %d, azimuth: %d, snr: %f dbm\n",
                  frame.sats[i].nr,
                  frame.sats[i].elevation,
                  frame.sats[i].azimuth,
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L3930):**

  ```lm2
  geo\minmea\minmea_parse_gsv(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-545)

  Source: [minmea.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-249) · [LMX adapter: geo.lm2:3921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3921) · [example.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=en#line-77)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_57b96ee0349422e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:249 (minmea: minmea_parse_gsv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-249) · [LMX adapter: geo.lm2:3921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3921)

- [`geo\minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L3944)

  **Upstream usage excerpt:**

  ```c
  while (fgets(line, sizeof(line), stdin) != NULL) {
      printf("%s", line);
      switch (minmea_sentence_id(line, false)) {
          case MINMEA_SENTENCE_RMC: {
              struct minmea_sentence_rmc frame;
              if (minmea_parse_rmc(&frame, line)) {
                  printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
                          frame.latitude.value, frame.latitude.scale,
                          frame.longitude.value, frame.longitude.scale,
                          frame.speed.value, frame.speed.scale);
                  printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
                          minmea_rescale(&frame.latitude, 1000),
                          minmea_rescale(&frame.longitude, 1000),
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L3944):**

  ```lm2
  geo\minmea\minmea_parse_rmc(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-416)

  Source: [minmea.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-244) · [LMX adapter: geo.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3935) · [example.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_22ea8328bbc6c294).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:244 (minmea: minmea_parse_rmc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-244) · [LMX adapter: geo.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3935)

  <a id="scenario-more_science_gps_position"></a>
  **Coordinates from a GPS message**

  Parse an RMC sentence whose coordinates use degrees and minutes. Check its checksum and valid-fix flag, then convert the coordinates to decimal degrees.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/geo.lm2"
  include: "../bindings/math.lm2"

  GpsPosition:
      return: int
      run:
          const: @char: sentence := "$GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A"
          geo\minmea\struct_minmea_sentence_rmc: fix
          Standard\assert(geo\minmea_check(sentence 1))
          Standard\assert(geo\minmea_parse_rmc(@fix sentence) && fix\valid)
          Standard\assert(math\fabs(geo\minmea_tocoord(@fix\latitude) - 48.1173) < 1e-5)
          Standard\assert(math\fabs(geo\minmea_tocoord(@fix\longitude) - 11.5166666667) < 1e-5)
          Standard\assert(fix\time\hours = 12 && fix\time\minutes = 35 && fix\time\seconds = 19)
          Standard\puts("GPS = 48.117300, 11.516667; time = 12:35:19")
          return: 0
  ```

  The result is latitude 48.1173° and longitude 11.5166667° within 0.00001°. Its time fields contain 12:35:19.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gps_position.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gps_position.lm3&lang=en&ref=main#line-1)

- [`geo\minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L3958)

  **Upstream usage excerpt:**

  ```c
      }
  } break;

  case MINMEA_SENTENCE_VTG: {
     struct minmea_sentence_vtg frame;
     if (minmea_parse_vtg(&frame, line)) {
          printf(INDENT_SPACES "$xxVTG: true track degrees = %f\n",
                 minmea_tofloat(&frame.true_track_degrees));
          printf(INDENT_SPACES "        magnetic track degrees = %f\n",
                 minmea_tofloat(&frame.magnetic_track_degrees));
          printf(INDENT_SPACES "        speed knots = %f\n",
                  minmea_tofloat(&frame.speed_knots));
          printf(INDENT_SPACES "        speed kph = %f\n",
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L3958):**

  ```lm2
  geo\minmea\minmea_parse_vtg(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-583)

  Source: [minmea.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-250) · [LMX adapter: geo.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3949) · [example.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_802f6638a71ed755).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:250 (minmea: minmea_parse_vtg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-250) · [LMX adapter: geo.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3949)

- [`geo\minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L3972)

  **Upstream usage excerpt:**

  ```c
     }
  } break;

  case MINMEA_SENTENCE_ZDA: {
      struct minmea_sentence_zda frame;
      if (minmea_parse_zda(&frame, line)) {
          printf(INDENT_SPACES "$xxZDA: %d:%d:%d %02d.%02d.%d UTC%+03d:%02d\n",
                 frame.time.hours,
                 frame.time.minutes,
                 frame.time.seconds,
                 frame.date.day,
                 frame.date.month,
                 frame.date.year,
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L3972):**

  ```lm2
  geo\minmea\minmea_parse_zda(input_frame input_sentence)
  ```

  **C implementation:** [minmea.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-619)

  Source: [minmea.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-251) · [LMX adapter: geo.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3963) · [example.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_18931d033ad88495).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:251 (minmea: minmea_parse_zda)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-251) · [LMX adapter: geo.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3963)

- [`geo\minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L3845)

  Rescale a fixed-point value to a different scale. Rounds towards zero.

  **Upstream usage excerpt:**

  ```c
      printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
              frame.latitude.value, frame.latitude.scale,
              frame.longitude.value, frame.longitude.scale,
              frame.speed.value, frame.speed.scale);
      printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
              minmea_rescale(&frame.latitude, 1000),
              minmea_rescale(&frame.longitude, 1000),
              minmea_rescale(&frame.speed, 1000));
      printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
              minmea_tocoord(&frame.latitude),
              minmea_tocoord(&frame.longitude),
              minmea_tofloat(&frame.speed));
  }
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L3845):**

  ```lm2
  geo\minmea\minmea_rescale(input_f input_new_scale)
  ```

  **Implementation in header:** [minmea.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-266) · [LMX adapter: geo.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3836)

  Source: [minmea.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-263) · [LMX adapter: geo.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3836) · [minmea.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-266) · [LMX adapter: geo.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3836)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_2c74ad8341cd0418).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:266 (minmea: minmea_rescale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-266) · [LMX adapter: geo.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3836)

- [`geo\minmea_scan`](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_22cb006ea8444816)

  Scanf-like processor for NMEA sentences. Supports the following formats: c - single character (char *) d - direction, returned as 1/-1, default 0 (int *) f - fractional, returned as value + scale (struct minmea_float *) i - decimal, default zero (int *) s - string (char *) t - talker identifier and type (union minmea_type *) D - date (struct minmea_date *) T - time stamp (struct minmea_time *) _ - ignore this field ; - following fields are optional Returns true on success. See library source code for details.

  **Call form `minmea_scan`:** variadic arguments require a finite typed specialization

  **C implementation:** [minmea.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-88)

  Source: [minmea.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-224) · [LMX description: geospatial_minmea.lmx:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_minmea.lmx&lang=en#line-56) · [minmea.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-238) · [LMX description: geospatial_minmea.lmx:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_minmea.lmx&lang=en#line-56)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_22cb006ea8444816).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:238 (minmea: minmea_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-238) · [LMX description: geospatial_minmea.lmx:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_minmea.lmx&lang=en#line-56)

- [`geo\minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L3788)

  Get sentence id as string.

  **Call shape [`minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L3788):**

  ```lm2
  geo\minmea\minmea_sentence(input_id)
  ```

  **C implementation:** [minmea.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-370)

  Source: [minmea.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-214) · [LMX adapter: geo.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3782) · [minmea.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-217) · [LMX adapter: geo.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3782)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_268fe564b358c56c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:217 (minmea: minmea_sentence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-217) · [LMX adapter: geo.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3782)

- [`geo\minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L3817)

  Determine sentence identifier.

  **Upstream usage excerpt:**

  ```c
  int main(void)
  {
      char line[MINMEA_MAX_SENTENCE_LENGTH];
      while (fgets(line, sizeof(line), stdin) != NULL) {
          printf("%s", line);
          switch (minmea_sentence_id(line, false)) {
              case MINMEA_SENTENCE_RMC: {
                  struct minmea_sentence_rmc frame;
                  if (minmea_parse_rmc(&frame, line)) {
                      printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
                              frame.latitude.value, frame.latitude.scale,
                              frame.longitude.value, frame.longitude.scale,
                              frame.speed.value, frame.speed.scale);
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L3817):**

  ```lm2
  geo\minmea\minmea_sentence_id(input_sentence input_strict)
  ```

  **C implementation:** [minmea.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-377)

  Source: [minmea.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-219) · [LMX adapter: geo.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3807) · [minmea.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-222) · [LMX adapter: geo.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3807)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_a933f08abb88d77f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:222 (minmea: minmea_sentence_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-222) · [LMX adapter: geo.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3807)

- [`geo\minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L3802)

  Determine talker identifier.

  **Call shape [`minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L3802):**

  ```lm2
  geo\minmea\minmea_talker_id(input_talker input_sentence)
  ```

  **C implementation:** [minmea.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-339)

  Source: [minmea.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-209) · [LMX adapter: geo.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3793) · [minmea.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-212) · [LMX adapter: geo.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3793)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_567659d9bef60a12).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:212 (minmea: minmea_talker_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-212) · [LMX adapter: geo.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3793)

- [`geo\minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4020)

  Convert a fixed-point value to a floating-point value. Returns NaN for "unknown" values.

  **Upstream usage excerpt:**

  ```c
                  minmea_rescale(&frame.longitude, 1000),
                  minmea_rescale(&frame.speed, 1000));
          printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
                  minmea_tocoord(&frame.latitude),
                  minmea_tocoord(&frame.longitude),
                  minmea_tofloat(&frame.speed));
      }
      else {
          printf(INDENT_SPACES "$xxRMC sentence is not parsed\n");
      }
  } break;

  case MINMEA_SENTENCE_GGA: {
  ```

  Supply NMEA text on standard input. No GPS receiver is needed. Example license — MIT.

  **Call shape [`minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4020):**

  ```lm2
  geo\minmea\minmea_tofloat(input_f)
  ```

  **Implementation in header:** [minmea.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-282) · [LMX adapter: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4007)

  Source: [minmea.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-278) · [LMX adapter: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4007) · [minmea.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-282) · [LMX adapter: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4007)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_5c12e8e371fabc52).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [C source: minmea.h:282 (minmea: minmea_tofloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-282) · [LMX adapter: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4007)

<a id="example-capi_5c12e8e371fabc52"></a>
#### LMX example · `minmea_tofloat`

After parsing a receiver message, the field `reading` holds integer 25 and scale 10. Recover its fractional value.

```lm2
ReadDecimal:
    const: @geo\minmea\struct_minmea_float: reading
    return: float
    run:
        return: geo\minmea\minmea_tofloat(reading)
```

Dividing by the scale gives 2.5. The source field determines the unit.

[`minmea_tofloat`](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_5c12e8e371fabc52) · [Reference inputs](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2#L59)

**Practical examples**

- [Coordinates from a GPS message](../../docs/core_catalog/bindings/help/geospatial_minmea.md#scenario-more_science_gps_position)
