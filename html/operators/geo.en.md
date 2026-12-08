# Geometry and coordinates

Geometry and coordinates — the GeographicLib C, H3, minmea, rtree.c and Shapelib libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo`.

Choose the representation that fits the task: geographic coordinates, grid cells, indexed rectangles or file geometry. H3 accepts angles in radians; ellipsoidal geodesic operations use degrees and distances in meters.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| GeographicLib C | [Help](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L1994) | Solve direct and inverse geodesic problems on an initialized ellipsoid; distances are meters and angular inputs are degrees. |
| H3 | [Help](../../docs/core_catalog/bindings/geospatial_h3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L2646) | H3 indexes locations on a hierarchical hexagonal grid; its coordinate API uses radians. |
| minmea | [Help](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L3750) | Parse NMEA navigation messages and convert the parser fixed-point values to native floating point. |
| rtree.c | [Help](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L4160) | Index axis-aligned rectangles and query their intersections; tree ownership is separate from application item ownership. |
| Shapelib | [Help](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L4449) | Read and write shapefiles and their DBF attribute tables through explicit handles. |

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

- [`geo\radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2826)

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

  **Call shape [`radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2826):**

  ```lm2
  geo\h3\radsToDegs(input_radians)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-109)

  Source: [h3api.h.in:364](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L364) · [edge.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_18a4a69943cea89d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: radsToDegs](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L364)

- [`geo\degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2817)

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

  **Call shape [`degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2817):**

  ```lm2
  geo\h3\degsToRads(input_degrees)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-101)

  Source: [h3api.h.in:356](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L356) · [index.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_3932e2695b69a859).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: degsToRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L356)

- [`geo\cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3176)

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

  **Call shape [`cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3176):**

  ```lm2
  geo\h3\cellToLatLng(input_h3 input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1195)

  Source: [h3api.h.in:243](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L243) · [index.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_a55975fb79c71cfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToLatLng](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L243)

- [`geo\geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2078)

  Solve the direct geodesic problem.

  **Upstream example:**

  ```c
     struct geod_geodesic g;
     double lat, lon;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_direct(&g, 40.64, -73.78, 45.0, 10e6, &lat, &lon, 0);
     printf("%.5f %.5f\n", lat, lon);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2078):**

  ```lm2
  geo\geodesic\geod_direct(input_g input_lat1 input_lon1 input_azi1 input_s12 input_plat2 input_plon2 input_pazi2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-692)

  Source: [geodesic.h:147](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L147) · [geodesic.h:183](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_0c21c2a7b33f129b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_direct](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L183)

- [`geo\geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2420)

  Initialize a geod_geodesicline object in terms of the direct geodesic problem.

  **Call shape [`geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2420):**

  ```lm2
  geo\geodesic\geod_directline(input_l input_g input_lat1 input_lon1 input_azi1 input_s12 input_caps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-438)

  Source: [geodesic.h:354](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L354) · [geodesic.h:375](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_56093e955659ac4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_directline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L375)

- [`geo\geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2176)

  The general direct geodesic problem.

  **Result:** `a12` arc length from point 1 to point 2 (degrees).

  **Call shape [`geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2176):**

  ```lm2
  geo\geodesic\geod_gendirect(input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-668)

  Source: [geodesic.h:187](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L187) · [geodesic.h:225](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_ff5d23aa23cd4fa2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_gendirect](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L225)

- [`geo\geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2477)

  Initialize a geod_geodesicline object in terms of the direct geodesic problem specified in terms of either distance or arc length.

  **Call shape [`geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2477):**

  ```lm2
  geo\geodesic\geod_gendirectline(input_l input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_caps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-429)

  Source: [geodesic.h:381](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L381) · [geodesic.h:406](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_a095513452939bb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_gendirectline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L406)

- [`geo\geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2136)

  The general inverse geodesic calculation.

  **Result:** `a12` arc length from point 1 to point 2 (degrees).

  **Call shape [`geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2136):**

  ```lm2
  geo\geodesic\geod_geninverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1054)

  Source: [geodesic.h:276](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L276) · [geodesic.h:303](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_526003efb9fc7595).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_geninverse](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L303)

- [`geo\geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2363)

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

  Example included in the pinned source documentation; not executed here.

  **Call shape [`geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2363):**

  ```lm2
  geo\geodesic\geod_genposition(input_l input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-445)

  Source: [geodesic.h:486](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L486) · [geodesic.h:550](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_d523970b980f6516).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_genposition](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L550)

- [`geo\geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2519)

  Specify position of point 3 in terms of either distance or arc length.

  **Call shape [`geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2519):**

  ```lm2
  geo\geodesic\geod_gensetdistance(input_l input_flags input_s13_a13)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-655)

  Source: [geodesic.h:569](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L569) · [geodesic.h:584](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_6d51b443b7581cfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_gensetdistance](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L584)

- [`geo\geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2378)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Числовые строки stdin; форматы аргументов описаны в комментарии исходника.

  **Call shape [`geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2378):**

  ```lm2
  geo\geodesic\geod_init(input_g input_a input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-302)

  Source: [geodesic.h:138](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L138) · [geodesic.h:145](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_aa25a8704ef3bb24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_init](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L145)

- [`geo\geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2102)

  Solve the inverse geodesic problem.

  **Upstream example:**

  ```c
     struct geod_geodesic g;
     double s12;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, 0, 0);
     printf("%.3f\n", s12);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2102):**

  ```lm2
  geo\geodesic\geod_inverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1085)

  Source: [geodesic.h:233](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L233) · [geodesic.h:271](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_1ddf2392ac9cac68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_inverse](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L271)

- [`geo\geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2446)

  Initialize a geod_geodesicline object in terms of the inverse geodesic problem.

  **Call shape [`geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2446):**

  ```lm2
  geo\geodesic\geod_inverseline(input_l input_g input_lat1 input_lon1 input_lat2 input_lon2 input_caps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1068)

  Source: [geodesic.h:412](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L412) · [geodesic.h:432](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_ca37107106eb5591).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_inverseline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L432)

- [`geo\geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2500)

  Initialize a geod_geodesicline object.

  **Call shape [`geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2500):**

  ```lm2
  geo\geodesic\geod_lineinit(input_l input_g input_lat1 input_lon1 input_azi1 input_caps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-419)

  Source: [geodesic.h:310](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L310) · [geodesic.h:349](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_7596259e58406e18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_lineinit](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L349)

- [`geo\geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2284)

  Add an edge to the polygon or polyline.

  **Call shape [`geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2284):**

  ```lm2
  geo\geodesic\geod_polygon_addedge(input_g input_p input_azi input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1847)

  Source: [geodesic.h:637](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L637) · [geodesic.h:653](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_27244952222eeab7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_addedge](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L653)

- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2300)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Числовые строки stdin; форматы аргументов описаны в комментарии исходника.

  **Call shape [`geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2300):**

  ```lm2
  geo\geodesic\geod_polygon_addpoint(input_g input_p input_lat input_lon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1826)

  Source: [geodesic.h:615](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L615) · [geodesic.h:633](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L633)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_80429e3911b491b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_addpoint](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L633)

- [`geo\geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2551)

  Clear the polygon, allowing a new polygon to be started.

  **Call shape [`geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2551):**

  ```lm2
  geo\geodesic\geod_polygon_clear(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1819)

  Source: [geodesic.h:608](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L608) · [geodesic.h:613](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_d7459d3e8916986e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_clear](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L613)

- [`geo\geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2267)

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

  Example included in the pinned source documentation; not executed here.

  **Call shape [`geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2267):**

  ```lm2
  geo\geodesic\geod_polygon_compute(input_g input_p input_reverse input_sign input_pA input_pP)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1868)

  Source: [geodesic.h:657](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L657) · [geodesic.h:702](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_3b3aaeb3065dffda).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_compute](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L702)

- [`geo\geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2539)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Числовые строки stdin; форматы аргументов описаны в комментарии исходника.

  **Call shape [`geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2539):**

  ```lm2
  geo\geodesic\geod_polygon_init(input_p input_polylinep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1814)

  Source: [geodesic.h:587](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L587) · [geodesic.h:606](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_8080e962e56ab2a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_init](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L606)

- [`geo\geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2207)

  Return the results assuming a tentative final test point is added via an azimuth and distance; however, the data for the test point is not saved. This lets you report a running result for the perimeter and area as the user moves the mouse cursor. Ordinary floating point arithmetic is used to accumulate the data for the test point; thus the area and perimeter returned are less accurate than if geod_polygon_addedge() and geod_polygon_compute() are used.

  **Result:** the number of points.
  ********************************************************************

  **Call shape [`geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2207):**

  ```lm2
  geo\geodesic\geod_polygon_testedge(input_g input_p input_azi input_s input_reverse input_sign input_pA input_pP)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1932)

  Source: [geodesic.h:739](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L739) · [geodesic.h:764](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L764)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_9f42006a5ac78ac8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_testedge](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L764)

- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2238)

  Return the results assuming a tentative final test point is added; however, the data for the test point is not saved. This lets you report a running result for the perimeter and area as the user moves the mouse cursor. Ordinary floating point arithmetic is used to accumulate the data for the test point; thus the area and perimeter returned are less accurate than if geod_polygon_addpoint() and geod_polygon_compute() are used.

  **Result:** the number of points.

  **Call shape [`geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2238):**

  ```lm2
  geo\geodesic\geod_polygon_testpoint(input_g input_p input_lat input_lon input_reverse input_sign input_pA input_pP)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1893)

  Source: [geodesic.h:707](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L707) · [geodesic.h:733](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L733)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_b1ad9400e99ac427).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_testpoint](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L733)

- [`geo\geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2053)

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

  Example included in the pinned source documentation; not executed here.

  **Call shape [`geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2053):**

  ```lm2
  geo\geodesic\geod_polygonarea(input_g input_lats input_lons input_n input_pA input_pP)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1974)

  Source: [geodesic.h:770](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L770) · [geodesic.h:803](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L803)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_5d48fa951877e053).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygonarea](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L803)

- [`geo\geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2321)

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

  Example included in the pinned source documentation; not executed here.

  **Call shape [`geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2321):**

  ```lm2
  geo\geodesic\geod_position(input_l input_s12 input_plat2 input_plon2 input_pazi2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-662)

  Source: [geodesic.h:438](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L438) · [geodesic.h:483](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_d166686d72f355ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_position](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L483)

- [`geo\geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2393)

  Specify position of point 3 in terms of distance.

  **Call shape [`geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2393):**

  ```lm2
  geo\geodesic\geod_setdistance(input_l input_s13)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [geodesic.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-643)

  Source: [geodesic.h:557](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L557) · [geodesic.h:567](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_geodesic.md#method-capi_9ede2e257a1b2a28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_setdistance](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L567)

- [`geo\latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L3554)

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

  **Call shape [`latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L3554):**

  ```lm2
  geo\h3\latLngToCell(input_g input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1042)

  Source: [h3api.h.in:234](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L234) · [index.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_d81ed50642d3e02d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: latLngToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L234)

- [`geo\minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4022)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4022):**

  ```lm2
  geo\minmea\minmea_tocoord(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [minmea.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-293)

  Source: [minmea.h:289](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L289) · [minmea.h:293](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_d7ad54cddeb8a504).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_tocoord](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293)

- [`geo\vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3187)

  **Call shape [`vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3187):**

  ```lm2
  geo\h3\vertexToLatLng(input_vertex input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vertex.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-364)

  Source: [h3api.h.in:815](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_5f918e1cda055832).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: vertexToLatLng](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L815)

<a id="example-capi_3932e2695b69a859"></a>
### Call template: `geo\degsToRads`

Convert zero degrees to exactly zero radians.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        double: degrees
        return: double
        run:
            return: geo\degsToRads(degrees)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `degrees` | `0.0` — Angle in degrees. |

The check expects the native result: `0.0`.

[LMX example](../../docs/core_catalog/bindings/geospatial_h3.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/geospatial_h3.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="example-capi_526003efb9fc7595"></a>
### Call template: `geo\geod_geninverse`

The inverse arc and distance between identical equatorial coordinates are zero.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @geo\geodesic\const_struct_geod_geodesic: g
        double: lat1
        double: lon1
        double: lat2
        double: lon2
        @double: ps12
        @double: pazi1
        @double: pazi2
        @double: pm12
        @double: pM12
        @double: pM21
        @double: pS12
        return: geo\geodesic\double_GEOD_DLL
        run:
            return: geo\geod_geninverse(g lat1 lon1 lat2 lon2 ps12 pazi1 pazi2 pm12 pM12 pM21 pS12)
```

Native inputs of this example:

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

The check expects the native result: `0.0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read the native double written through ps12. | `0.0` |

[LMX example](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2#L99) · [LMX test](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2#L129)

Test execution status: `NOT_RUN`.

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

  Source: [shapefil.h:372](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372) · [shptree.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/shapelib/shptree.c#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_d3c56df7173035f8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPTreeFindLikelyShapes](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372)

- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1e152f7c09b5ebbe)

  **Call form `SHPSearchDiskTreeEx`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shptree.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-911)

  Source: [shapefil.h:389](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1e152f7c09b5ebbe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPSearchDiskTreeEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)

- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f0a5bf44ffab8850)

  **Call form `SHPSearchDiskTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shptree.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-889)

  Source: [shapefil.h:378](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f0a5bf44ffab8850).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPSearchDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)

- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_791a9652eb0b7669)

  **Call form `SBNSearchDiskTreeInteger`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [sbnsearch.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-957)

  Source: [shapefil.h:413](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_791a9652eb0b7669).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNSearchDiskTreeInteger](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)

- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f530265a350a0308)

  **Call form `SBNSearchDiskTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [sbnsearch.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-858)

  Source: [shapefil.h:408](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f530265a350a0308).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNSearchDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)

- [`geo\rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4199)

  rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.

  **Call shape [`rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4199):**

  ```lm2
  geo\rtree\rtree_search(input_tr input_min input_max input_iter input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-578)

  Source: [rtree.h:62](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L62) · [rtree.h:66](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_56aedb6d5e9b2e25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_search](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)

- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5266)

  **Call shape [`SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5266):**

  ```lm2
  geo\shapelib\SHPCheckBoundsOverlap(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shptree.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-240)

  Source: [shapefil.h:374](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374) · [shptree.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/shapelib/shptree.c#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_37a064636768b6f6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCheckBoundsOverlap](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374)

<a id="purpose-shapes"></a>
## Shapes and bounds

Grid operations use cell indexes and boundaries; shapefile operations use geometry objects and open files. Geometry objects and file handles have separate release operations.

| Arguments | Meaning and use |
| --- | --- |
| `h3`, `origin`, `destination`, `edge` | H3 cell indices or a directed edge between cells. |
| `polygon`, `geoPolygon`, `gp`, `res` | Polygon with coordinates in radians and H3 resolution from 0 to 15. |
| `out`, `gb`, `originDestination`, `edges`, `size` | Destinations for boundaries, cell pairs, edges or required element count. |
| `h3Set`, `numHexes` | Cell array and element count when reconstructing the set’s boundary. |

- [`geo\cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3093)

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

  **Call shape [`cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3093):**

  ```lm2
  geo\h3\cellToBoundary(input_h3 input_gp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1211)

  Source: [h3api.h.in:251](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L251) · [index.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_8a2a8688257b6f2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToBoundary](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L251)

- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2840)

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

  **Call shape [`cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2840):**

  ```lm2
  geo\h3\cellsToDirectedEdge(input_origin input_destination input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-132)

  Source: [h3api.h.in:709](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L709) · [edge.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_bba38623cb312db4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellsToDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L709)

- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3526)

  **Call shape [`cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3526):**

  ```lm2
  geo\h3\cellsToLinkedMultiPolygon(input_h3Set input_numHexes input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-1193)

  Source: [h3api.h.in:343](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_753a9c285912854e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellsToLinkedMultiPolygon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L343)

- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3587)

  **Call shape [`destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3587):**

  ```lm2
  geo\h3\destroyLinkedMultiPolygon(input_polygon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [linkedGeo.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlinkedGeo.c&lang=en#line-112)

  Source: [h3api.h.in:348](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_9ee9eb243831f7d9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: destroyLinkedMultiPolygon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L348)

- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3082)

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

  **Call shape [`directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3082):**

  ```lm2
  geo\h3\directedEdgeToBoundary(input_edge input_gb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-258)

  Source: [h3api.h.in:770](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L770) · [edge.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_39b7c8592f8646ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: directedEdgeToBoundary](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L770)

- [`geo\directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3105)

  **Call shape [`directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3105):**

  ```lm2
  geo\h3\directedEdgeToCells(input_edge input_originDestination)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-214)

  Source: [h3api.h.in:750](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L750)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_221d20f1c61f282c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: directedEdgeToCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L750)

- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3116)

  **Call shape [`getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3116):**

  ```lm2
  geo\h3\getDirectedEdgeDestination(input_edge input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-172)

  Source: [h3api.h.in:739](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_50729cf5a7c770b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getDirectedEdgeDestination](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L739)

- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3122)

  **Call shape [`getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3122):**

  ```lm2
  geo\h3\getDirectedEdgeOrigin(input_edge input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-156)

  Source: [h3api.h.in:729](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L729)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_b0cec00ece02e716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getDirectedEdgeOrigin](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L729)

- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3599)

  **Call shape [`greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3599):**

  ```lm2
  geo\h3\greatCircleDistanceKm(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-199)

  Source: [h3api.h.in:377](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_76877a60f679d8ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: greatCircleDistanceKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L377)

- [`geo\greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3605)

  **Call shape [`greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3605):**

  ```lm2
  geo\h3\greatCircleDistanceM(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-211)

  Source: [h3api.h.in:381](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_23d24954330c976f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: greatCircleDistanceM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L381)

- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3611)

  **Call shape [`greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3611):**

  ```lm2
  geo\h3\greatCircleDistanceRads(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-171)

  Source: [h3api.h.in:372](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_bee0d31ea285f2ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: greatCircleDistanceRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L372)

- [`geo\isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2704)

  **Call shape [`isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2704):**

  ```lm2
  geo\h3\isValidDirectedEdge(input_edge)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-189)

  Source: [h3api.h.in:719](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L719)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_ca90ebd573a554e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: isValidDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L719)

- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3463)

  **Call shape [`maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3463):**

  ```lm2
  geo\h3\maxPolygonToCellsSize(input_geoPolygon input_res input_flags input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-880)

  Source: [h3api.h.in:313](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_184917989a2e6a8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: maxPolygonToCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L313)

- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3478)

  **Call shape [`maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3478):**

  ```lm2
  geo\h3\maxPolygonToCellsSizeExperimental(input_polygon input_res input_flags input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [polyfill.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=en#line-732)

  Source: [h3api.h.in:329](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_c219833ef68684a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: maxPolygonToCellsSizeExperimental](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L329)

- [`geo\originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3139)

  **Call shape [`originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3139):**

  ```lm2
  geo\h3\originToDirectedEdges(input_origin input_edges)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-234)

  Source: [h3api.h.in:761](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L761)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_e0a76693bbd8bf53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: originToDirectedEdges](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L761)

- [`geo\polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L3447)

  **Call shape [`polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L3447):**

  ```lm2
  geo\h3\polygonToCells(input_geoPolygon input_res input_flags input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-1004)

  Source: [h3api.h.in:318](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_e050cc2764f77753).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: polygonToCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L318)

- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3431)

  **Call shape [`polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3431):**

  ```lm2
  geo\h3\polygonToCellsExperimental(input_polygon input_res input_flags input_size input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [polyfill.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=en#line-700)

  Source: [h3api.h.in:333](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_1db77bd830cba99e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: polygonToCellsExperimental](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L333)

- [`geo\reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3128)

  **Call shape [`reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3128):**

  ```lm2
  geo\h3\reverseDirectedEdge(input_edge input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-301)

  Source: [h3api.h.in:780](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L780)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_fc3faceedced63bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: reverseDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L780)

- [`geo\rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4288)

  rtree_rect returns the MBR.

  **Call shape [`rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4288):**

  ```lm2
  geo\rtree\rtree_rect(input_tr input_min input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-801)

  Source: [rtree.h:101](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L101) · [rtree.h:102](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_2c0a805aa5987e82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_rect](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)

<a id="purpose-mesh"></a>
## Grid-cell vertices

| Arguments | Meaning and use |
| --- | --- |
| `origin`, `vertexNum` | H3 cell index and its local vertex number. |
| `vertex`, `edge`, `v1`, `v2` | Vertex/edge index or vertex numbers when converting representations. |
| `out`, `vertexes` | Destination for one vertex index or a cell’s vertex array. |

- [`geo\cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L2997)

  **Call shape [`cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L2997):**

  ```lm2
  geo\h3\cellToVertex(input_origin input_vertexNum input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vertex.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-213)

  Source: [h3api.h.in:788](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L788)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_3afc2e979db3e655).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToVertex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L788)

- [`geo\cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3150)

  **Call shape [`cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3150):**

  ```lm2
  geo\h3\cellToVertexes(input_origin input_vertexes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vertex.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-301)

  Source: [h3api.h.in:797](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_64e6a615579121e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToVertexes](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L797)

- [`geo\edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3164)

  **Call shape [`edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3164):**

  ```lm2
  geo\h3\edgeToVertexes(input_edge input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vertex.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-327)

  Source: [h3api.h.in:806](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L806)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_72b0185b62bb82c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: edgeToVertexes](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L806)

- [`geo\isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L2747)

  **Call shape [`isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L2747):**

  ```lm2
  geo\h3\isValidVertex(input_vertex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vertex.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-396)

  Source: [h3api.h.in:823](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L823)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_503af3039c6f7c7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: isValidVertex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L823)

<a id="purpose-measures"></a>
## Distances, areas and orientation

Area, length and distance use the units of the selected representation. Ellipsoid parameters define the Earth's shape for geodesic calculations.

| Arguments | Meaning and use |
| --- | --- |
| `h`, `h3`, `edge`, `origin` | H3 cell, edge or origin cell whose metric is computed. |
| `res` | H3 resolution 0–15 for average area/length. |
| `k` | Neighborhood radius in grid steps rather than physical units. |
| `out`, `length`, `distance`, `distances` | Result destinations; Km/M/Rads suffixes specify units, areas use their squares, and grid distance counts steps. |

- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L3368)

  **Call shape [`getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L3368):**

  ```lm2
  geo\h3\getHexagonEdgeLengthAvgM(input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-266)

  Source: [h3api.h.in:419](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_aea13d36c02cf902).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getHexagonEdgeLengthAvgM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L419)

- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L3362)

  **Call shape [`getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L3362):**

  ```lm2
  geo\h3\getHexagonEdgeLengthAvgKm(input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-253)

  Source: [h3api.h.in:416](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_0ef3b135ec9247be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getHexagonEdgeLengthAvgKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L416)

- [`geo\edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3241)

  **Call shape [`edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3241):**

  ```lm2
  geo\h3\edgeLengthRads(input_edge input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-294)

  Source: [h3api.h.in:427](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_7a345aaa22f0f387).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: edgeLengthRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L427)

- [`geo\edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3235)

  **Call shape [`edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3235):**

  ```lm2
  geo\h3\edgeLengthM(input_edge input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-331)

  Source: [h3api.h.in:433](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_54ac056232976556).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: edgeLengthM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L433)

- [`geo\edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3229)

  **Call shape [`edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3229):**

  ```lm2
  geo\h3\edgeLengthKm(input_edge input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-318)

  Source: [h3api.h.in:430](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_125de1f9af5be43f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: edgeLengthKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L430)

- [`geo\cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3252)

  **Call shape [`cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3252):**

  ```lm2
  geo\h3\cellAreaKm2(input_h input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [area.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-210)

  Source: [h3api.h.in:405](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_3e51d32ced145ca7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellAreaKm2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L405)

- [`geo\cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3258)

  **Call shape [`cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3258):**

  ```lm2
  geo\h3\cellAreaM2(input_h input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [area.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-225)

  Source: [h3api.h.in:408](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_333076c0a581afb8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellAreaM2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L408)

- [`geo\cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3264)

  **Call shape [`cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3264):**

  ```lm2
  geo\h3\cellAreaRads2(input_h input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [area.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-120)

  Source: [h3api.h.in:401](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2103ceac69c8bbee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellAreaRads2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L401)

- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L3350)

  **Call shape [`getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L3350):**

  ```lm2
  geo\h3\getHexagonAreaAvgKm2(input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-223)

  Source: [h3api.h.in:390](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_8ab747714572200e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getHexagonAreaAvgKm2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L390)

- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L3356)

  **Call shape [`getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L3356):**

  ```lm2
  geo\h3\getHexagonAreaAvgM2(input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-238)

  Source: [h3api.h.in:393](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_89ee8c7c1488fff2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getHexagonAreaAvgM2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L393)

- [`geo\gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3013)

  **Call shape [`gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3013):**

  ```lm2
  geo\h3\gridDiskDistances(input_origin input_k input_out input_distances)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-222)

  Source: [h3api.h.in:290](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_df231f6cd707e666).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridDiskDistances](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L290)

- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3021)

  **Call shape [`gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3021):**

  ```lm2
  geo\h3\gridDiskDistancesSafe(input_origin input_k input_out input_distances)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-328)

  Source: [h3api.h.in:273](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_b1ac80c3058d483a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridDiskDistancesSafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L273)

- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3029)

  **Call shape [`gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3029):**

  ```lm2
  geo\h3\gridDiskDistancesUnsafe(input_origin input_k input_out input_distances)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-671)

  Source: [h3api.h.in:267](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2f19d7530c33aa03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridDiskDistancesUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L267)

- [`geo\gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L2881)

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

  **Call shape [`gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L2881):**

  ```lm2
  geo\h3\gridDistance(input_origin input_h3 input_distance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [localij.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-597)

  Source: [h3api.h.in:831](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L831) · [distance.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_5baf05c450c4bb59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridDistance](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L831)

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

- [`geo\rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4335)

  rtree_clone makes an instant copy of the btree.

  **Call shape [`rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4335):**

  ```lm2
  geo\rtree\rtree_clone(input_tr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-792)

  Source: [rtree.h:25](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L25) · [rtree.h:28](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_e17f29fd21dfb122).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_clone](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)

- [`geo\rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4324)

  rtree_count returns the number of items in the rtree.

  **Call shape [`rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4324):**

  ```lm2
  geo\rtree\rtree_count(input_tr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-627)

  Source: [rtree.h:77](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L77) · [rtree.h:78](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_d9aef1298360f406).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_count](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)

- [`geo\rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4253)

  rtree_delete deletes an item from the rtree.

  **Call shape [`rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4253):**

  ```lm2
  geo\rtree\rtree_delete(input_tr input_min input_max input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-778)

  Source: [rtree.h:80](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L80) · [rtree.h:87](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_7a3095ca44af00de).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_delete](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)

- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4236)

  rtree_delete_with_comparator deletes an item from the rtree. This searches the tree for an item that is contained within the provided rectangle, and perform a comparison of its data to the provided data using a compare function. The first item that is found is deleted.

  **Call shape [`rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4236):**

  ```lm2
  geo\rtree\rtree_delete_with_comparator(input_tr input_min input_max input_data input_compare input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-784)

  Source: [rtree.h:89](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L89) · [rtree.h:95](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_884a07bfa7f092bb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_delete_with_comparator](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)

- [`geo\rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4344)

  rtree_free frees an rtree

  **Call shape [`rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4344):**

  ```lm2
  geo\rtree\rtree_free(input_tr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-544)

  Source: [rtree.h:22](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L22) · [rtree.h:23](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_249f3d97d609fe05).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_free](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)

- [`geo\rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4262)

  rtree_insert inserts an item into the rtree.

  **Call shape [`rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4262):**

  ```lm2
  geo\rtree\rtree_insert(input_tr input_min input_max input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-482)

  Source: [rtree.h:48](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L48) · [rtree.h:59](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_4d096ee227d83779).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_insert](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)

- [`geo\rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4313)

  rtree_new returns a new rtree

  **Call shape [`rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4313):**

  ```lm2
  geo\rtree\rtree_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [rtree.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-470)

  Source: [rtree.h:11](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L11) · [rtree.h:14](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_ccc9036738a89c4a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_new](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)

- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4181)

  rtree_new returns a new rtree using a custom allocator

  **Call shape [`rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4181):**

  ```lm2
  geo\rtree\rtree_new_with_allocator(input_malloc input_free)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-457)

  Source: [rtree.h:17](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L17) · [rtree.h:20](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_5fe0027fb179e342).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_new_with_allocator](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)

- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4350)

  deprecated

  **Call shape [`rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4350):**

  ```lm2
  geo\rtree\rtree_opt_relaxed_atomics(input_tr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-809)

  Source: [rtree.c:808](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.c#L808) · [rtree.h:105](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_2a90151301899328).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_opt_relaxed_atomics](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L106)

- [`geo\rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4213)

  rtree_scan iterates over every item in the rtree.

  **Call shape [`rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4213):**

  ```lm2
  geo\rtree\rtree_scan(input_tr input_iter input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-617)

  Source: [rtree.h:70](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L70) · [rtree.h:73](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_06279c98eef81c4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_scan](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)

- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4303)

  rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.

  **Call shape [`rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4303):**

  ```lm2
  geo\rtree\rtree_set_item_callbacks(input_tr input_clone input_free)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-474)

  Source: [rtree.h:30](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L30) · [rtree.h:38](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_28d05c0f42570c11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_set_item_callbacks](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)

- [`geo\rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4274)

  rtree_set_udata sets the user-defined data.

  **Call shape [`rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4274):**

  ```lm2
  geo\rtree\rtree_set_udata(input_tr input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rtree.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-131)

  Source: [rtree.h:42](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L42) · [rtree.h:46](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_rtree.md#method-capi_12f5649112263d49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_set_udata](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)

<a id="example-capi_d9aef1298360f406"></a>
#### Call template: `geo\rtree_count`

Count two successfully inserted disjoint rectangles.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @geo\rtree\const_struct_rtree: tr
        return: size_t
        run:
            return: geo\rtree_count(tr)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `tr` | Live default-dimensional rtree after successful insertion of two distinct rectangles, [0,0]-[1,1] and [2,2]-[3,3], with two live item handles. |

Conditions of this example:

- Require the retained two-dimensional DIMS configuration (RTREE_DIMS=2 when overridden) for the stated coordinate fixture; adapt all coordinates if a different dimension is selected.
- Check both insertion results; destroy the tree and release separately owned item resources after the call.

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2#L61)

Test execution status: `NOT_RUN`.

<a id="family-attributes"></a>
### Attribute tables

| Arguments | Meaning and use |
| --- | --- |
| `hDBF`, `psDBF` | Open DBF attribute table. |
| `iShape`, `hEntity`, `iField` | Zero-based record and field indices. |
| `pszFieldName`, `eType`, `chType`, `nWidth`, `nDecimals` | Field name/type, storage width and decimal places. |
| `pValue`, `bIsDeleted`, `panMap` | Field value, deleted-record flag and field permutation. |
| `pszDBFFile`, `pszFilename`, `pszAccess`, `pszCodePage`, `psHooks` | File, access mode, code page and file-I/O callbacks. |

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L4935)

  **Call shape [`DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L4935):**

  ```lm2
  geo\shapelib\DBFWriteAttributeDirectly(input_psDBF input_hEntity input_iField input_pValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1516)

  Source: [shapefil.h:556](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5972e37d939055b3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteAttributeDirectly](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)

- [`geo\DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L5046)

  **Call shape [`DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L5046):**

  ```lm2
  geo\shapelib\DBFCloneEmpty(input_psDBF input_pszFilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1747)

  Source: [shapefil.h:566](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_118b2ecd01496d0c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFCloneEmpty](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)

- [`geo\DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L4741)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L4741):**

  ```lm2
  geo\shapelib\DBFAddField(input_hDBF input_pszFieldName input_eType input_nWidth input_nDecimals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-786)

  Source: [shapefil.h:505](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505) · [dbfcreate.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e62ed04d199d72a8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFAddField](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505)

- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4759)

  **Call shape [`DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4759):**

  ```lm2
  geo\shapelib\DBFAddNativeFieldType(input_hDBF input_pszFieldName input_chType input_nWidth input_nDecimals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-831)

  Source: [shapefil.h:508](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_6311a53e49a54560).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFAddNativeFieldType](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)

- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L4813)

  **Call shape [`DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L4813):**

  ```lm2
  geo\shapelib\DBFAlterFieldDefn(input_psDBF input_iField input_pszFieldName input_chType input_nWidth input_nDecimals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2191)

  Source: [shapefil.h:516](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f2143ce33fd2ba06).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFAlterFieldDefn](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)

- [`geo\DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L4476)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L4476):**

  ```lm2
  geo\shapelib\DBFClose(input_hDBF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-594)

  Source: [shapefil.h:569](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569) · [dbfadd.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_69b74a21db160888).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFClose](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569)

- [`geo\DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L4711)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L4711):**

  ```lm2
  geo\shapelib\DBFCreate(input_pszDBFFile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-643)

  Source: [shapefil.h:496](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496) · [dbfcreate.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_43432f4ea6b843f3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFCreate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496)

- [`geo\DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L4702)

  **Call shape [`DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L4702):**

  ```lm2
  geo\shapelib\DBFCreateEx(input_pszDBFFile input_pszCodePage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-654)

  Source: [shapefil.h:497](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1f800c34a0e6a274).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFCreateEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)

- [`geo\DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5157)

  **Call shape [`DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5157):**

  ```lm2
  geo\shapelib\DBFCreateLL(input_pszDBFFile input_pszCodePage input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-670)

  Source: [shapefil.h:499](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_bbbc9d39eeb277e8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFCreateLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)

- [`geo\DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4783)

  **Call shape [`DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4783):**

  ```lm2
  geo\shapelib\DBFDeleteField(input_hDBF input_iField)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1917)

  Source: [shapefil.h:512](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e112e7e5653669c7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFDeleteField](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)

- [`geo\DBFGetCodePage`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9ad92e988e9cfd97)

  **Call form `DBFGetCodePage`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [dbfopen.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1904)

  Source: [shapefil.h:573](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9ad92e988e9cfd97).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetCodePage](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)

- [`geo\DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L4603)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L4603):**

  ```lm2
  geo\shapelib\DBFGetFieldCount(input_psDBF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1304)

  Source: [shapefil.h:503](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503) · [dbfadd.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_cf7b23ed3f7790a9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetFieldCount](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503)

- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L5035)

  **Call shape [`DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L5035):**

  ```lm2
  geo\shapelib\DBFGetFieldIndex(input_psDBF input_pszFieldName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1824)

  Source: [shapefil.h:524](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_d524bfcb5be7ea8c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetFieldIndex](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)

- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5101)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5101):**

  ```lm2
  geo\shapelib\DBFGetFieldInfo(input_psDBF input_iField input_pszFieldName input_pnWidth input_pnDecimals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1328)

  Source: [shapefil.h:520](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520) · [dbfadd.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_dd4e9e59dd08320b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetFieldInfo](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520)

- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5058)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5058):**

  ```lm2
  geo\shapelib\DBFGetNativeFieldType(input_hDBF input_iField)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1808)

  Source: [shapefil.h:571](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571) · [dbfdump.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_7dd94e292b6d6e8d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetNativeFieldType](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571)

- [`geo\DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L4608)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L4608):**

  ```lm2
  geo\shapelib\DBFGetRecordCount(input_psDBF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1315)

  Source: [shapefil.h:504](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504) · [dbfadd.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f8c7fffdff3fb2f1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFGetRecordCount](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504)

- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L5083)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L5083):**

  ```lm2
  geo\shapelib\DBFIsAttributeNULL(input_hDBF input_iShape input_iField)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1286)

  Source: [shapefil.h:537](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537) · [dbfdump.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1cd9ebcaca83029b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFIsAttributeNULL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537)

- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L5069)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L5069):**

  ```lm2
  geo\shapelib\DBFIsRecordDeleted(input_psDBF input_iShape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1845)

  Source: [shapefil.h:562](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562) · [dbfdump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_19f0b0ac9cd76dc8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFIsRecordDeleted](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562)

- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4887)

  **Call shape [`DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4887):**

  ```lm2
  geo\shapelib\DBFMarkRecordDeleted(input_psDBF input_iShape input_bIsDeleted)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1869)

  Source: [shapefil.h:563](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_2ed6d5cb1774045e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFMarkRecordDeleted](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)

- [`geo\DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L4691)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L4691):**

  ```lm2
  geo\shapelib\DBFOpen(input_pszDBFFile input_pszAccess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-304)

  Source: [shapefil.h:488](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L488) · [shapefil.h:491](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5bac70c4629dca64).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFOpen](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491)

- [`geo\DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5144)

  **Call shape [`DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5144):**

  ```lm2
  geo\shapelib\DBFOpenLL(input_pszDBFFile input_pszAccess input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-337)

  Source: [shapefil.h:493](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_ed7a8a5e03b1f371).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFOpenLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)

- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4841)

  **Call shape [`DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4841):**

  ```lm2
  geo\shapelib\DBFReadDateAttribute(input_hDBF input_iShape input_iField)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1195)

  Source: [shapefil.h:535](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_bfa5338d8e437c00).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadDateAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)

- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4854)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4854):**

  ```lm2
  geo\shapelib\DBFReadDoubleAttribute(input_hDBF input_iShape input_iField)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1151)

  Source: [shapefil.h:529](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529) · [dbfdump.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_3510e59544563123).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadDoubleAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529)

- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4867)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4867):**

  ```lm2
  geo\shapelib\DBFReadIntegerAttribute(input_hDBF input_iShape input_iField)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1133)

  Source: [shapefil.h:527](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527) · [dbfdump.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_716cc2a20e8c852a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadIntegerAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **C implementation:** [dbfopen.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1183)

  Source: [shapefil.h:534](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534) · [dbfdump.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e6eb346035c2fa30).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadLogicalAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **C implementation:** [dbfopen.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1170)

  Source: [shapefil.h:532](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532) · [dbfdump.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_bbb4707e8936138d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadStringAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532)

- [`geo\DBFReadTuple`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a6f5a02774453f3e)

  **Call form `DBFReadTuple`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [dbfopen.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1729)

  Source: [shapefil.h:558](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a6f5a02774453f3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReadTuple](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)

- [`geo\DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L4771)

  **Call shape [`DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L4771):**

  ```lm2
  geo\shapelib\DBFReorderFields(input_psDBF input_panMap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2045)

  Source: [shapefil.h:514](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_0abc0284029bac60).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFReorderFields](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)

- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L4981)

  **Call shape [`DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L4981):**

  ```lm2
  geo\shapelib\DBFSetLastModifiedDate(input_psDBF input_nYYSince1900 input_nMM input_nDD)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-290)

  Source: [shapefil.h:575](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1f93d707183c4eb5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFSetLastModifiedDate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)

- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4793)

  **Call shape [`DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4793):**

  ```lm2
  geo\shapelib\DBFSetWriteEndOfFileChar(input_psDBF input_bWriteFlag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-2464)

  Source: [shapefil.h:578](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_623f678b414e0653).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFSetWriteEndOfFileChar](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)

- [`geo\DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L4481)

  **Call shape [`DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L4481):**

  ```lm2
  geo\shapelib\DBFUpdateHeader(input_hDBF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-256)

  Source: [shapefil.h:570](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_3c5a2d8e9b7ed53a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFUpdateHeader](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)

- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4997)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4997):**

  ```lm2
  geo\shapelib\DBFWriteDateAttribute(input_hDBF input_iShape input_iField input_dateFieldValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1653)

  Source: [shapefil.h:553](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553) · [dbfadd.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b580c8c6eb4a9194).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteDateAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553)

- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4951)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4951):**

  ```lm2
  geo\shapelib\DBFWriteDoubleAttribute(input_hDBF input_iShape input_iField input_dFieldValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1586)

  Source: [shapefil.h:542](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542) · [dbfadd.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e5c0acacfee7701e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteDoubleAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542)

- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4967)

  **Call shape [`DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4967):**

  ```lm2
  geo\shapelib\DBFWriteIntegerAttribute(input_hDBF input_iShape input_iField input_nFieldValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1599)

  Source: [shapefil.h:540](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9293fdbbd018212a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteIntegerAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)

- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4903)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4903):**

  ```lm2
  geo\shapelib\DBFWriteLogicalAttribute(input_hDBF input_iShape input_iField input_lFieldValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1639)

  Source: [shapefil.h:550](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550) · [dbfadd.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a1fb3a21a8baaaf0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteLogicalAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550)

- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4874)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4874):**

  ```lm2
  geo\shapelib\DBFWriteNULLAttribute(input_hDBF input_iShape input_iField)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1628)

  Source: [shapefil.h:547](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547) · [dbfadd.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e04316de78b858f3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteNULLAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547)

- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4919)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4919):**

  ```lm2
  geo\shapelib\DBFWriteStringAttribute(input_hDBF input_iShape input_iField input_pszFieldValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1614)

  Source: [shapefil.h:544](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544) · [dbfadd.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_3a6e4069fc0c46fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteStringAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544)

- [`geo\DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L4827)

  **Call shape [`DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L4827):**

  ```lm2
  geo\shapelib\DBFWriteTuple(input_psDBF input_hEntity input_pRawTuple)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dbfopen.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=en#line-1677)

  Source: [shapefil.h:559](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5b96a251d6b58187).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: DBFWriteTuple](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)

<a id="example-capi_cf7b23ed3f7790a9"></a>
#### Call template: `geo\DBFGetFieldCount`

Inspect a DBF fixture whose schema has exactly two fields.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        geo\shapelib\const_DBFHandle: psDBF
        return: int
        run:
            return: geo\DBFGetFieldCount(psDBF)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `psDBF` | Live DBFHandle opened read-only on an isolated fixture with fields NAME (character) and VALUE (numeric), and no other fields. |

Conditions of this example:

- Keep the DBF handle open through the call and close it afterwards; this test does not alter the file.

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="family-geometry-files"></a>
### Geometry files and spatial trees

| Arguments | Meaning and use |
| --- | --- |
| `hSHP`, `psObject`, `hTree`, `hSBN`, `hDiskTree` | Open SHP, shape object and spatial index. |
| `nVertices`, `padfX`, `padfY`, `padfZ` | Vertex count and equally sized coordinate arrays. |
| `nParts`, `panPartStart`, `panPartType` | Shape-part count, part start indices and part types. |
| `nShapeType`, `nSHPType`, `iShape`, `nShapeId`, `panShapeId` | Shape type and IDs of objects to read/write. |
| `pszShapeFile`, `pszFilename`, `pszSBNFilename`, `pszAccess`, `psHooks` | Path, access mode and file-I/O callbacks. |

- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5313)

  **Call shape [`SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5313):**

  ```lm2
  geo\shapelib\SASetupDefaultHooks(input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [safileio.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=en#line-91)

  Source: [shapefil.h:154](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_47bba231084448d8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SASetupDefaultHooks](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)

- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5318)

  **Call shape [`SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5318):**

  ```lm2
  geo\shapelib\SASetupUtf8Hooks(input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [safileio.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=en#line-172)

  Source: [shapefil.h:156](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f8a996e87e68f258).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SASetupUtf8Hooks](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)

- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4510)

  **Call shape [`SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4510):**

  ```lm2
  geo\shapelib\SBNCloseDiskTree(input_hSBN)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sbnsearch.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-498)

  Source: [shapefil.h:405](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_4c3a95578d51f3cf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNCloseDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)

- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5248)

  **Call shape [`SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5248):**

  ```lm2
  geo\shapelib\SBNOpenDiskTree(input_pszSBNFilename input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sbnsearch.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-123)

  Source: [shapefil.h:402](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_04ea363aa761df7f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNOpenDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)

- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5355)

  **Call shape [`SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5355):**

  ```lm2
  geo\shapelib\SBNSearchFreeIds(input_panShapeId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sbnsearch.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=en#line-1015)

  Source: [shapefil.h:417](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_fbd910666f5636af).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SBNSearchFreeIds](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)

- [`geo\SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L4539)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L4539):**

  ```lm2
  geo\shapelib\SHPClose(input_hSHP)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-896)

  Source: [shapefil.h:316](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316) · [shprewind.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_68ee366bec06b40a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPClose](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316)

- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4583)

  **Call shape [`SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4583):**

  ```lm2
  geo\shapelib\SHPCloseDiskTree(input_hDiskTree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shptree.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-704)

  Source: [shapefil.h:386](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_8f4de9ef3c1ecd4a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCloseDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)

- [`geo\SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5327)

  **Call shape [`SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5327):**

  ```lm2
  geo\shapelib\SHPComputeExtents(input_psObject)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1203)

  Source: [shapefil.h:304](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b2ed158928c6df30).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPComputeExtents](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)

- [`geo\SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5211)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5211):**

  ```lm2
  geo\shapelib\SHPCreate(input_pszShapeFile input_nShapeType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-992)

  Source: [shapefil.h:292](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292) · [shprewind.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_11a4e0339e3e6710).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292)

- [`geo\SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5225)

  **Call shape [`SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5225):**

  ```lm2
  geo\shapelib\SHPCreateLL(input_pszShapeFile input_nShapeType input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1008)

  Source: [shapefil.h:293](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_7eeca180b22e557a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreateLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **C implementation:** [shpopen.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1238)

  Source: [shapefil.h:306](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306) · [shpadd.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpadd.c#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b3659026b8636f48).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreateObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306)

- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_0566945f89c56218)

  **Call form `SHPCreateSimpleObject`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shpopen.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1376)

  Source: [shapefil.h:311](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_0566945f89c56218).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreateSimpleObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)

- [`geo\SHPCreateTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_31ecc794d54302bf)

  **Call form `SHPCreateTree`:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

  **C implementation:** [shptree.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-80)

  Source: [shapefil.h:361](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_31ecc794d54302bf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPCreateTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)

- [`geo\SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5332)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5332):**

  ```lm2
  geo\shapelib\SHPDestroyObject(input_psObject)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2859)

  Source: [shapefil.h:303](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303) · [shprewind.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_7a08f69b99bbac8d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPDestroyObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303)

- [`geo\SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5341)

  **Call shape [`SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5341):**

  ```lm2
  geo\shapelib\SHPDestroyTree(input_hTree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shptree.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-227)

  Source: [shapefil.h:363](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5b182e810949179a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPDestroyTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)

- [`geo\SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5130)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5130):**

  ```lm2
  geo\shapelib\SHPGetInfo(input_hSHP input_pnEntities input_pnShapeType input_padfMinBound input_padfMaxBound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-963)

  Source: [shapefil.h:295](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295) · [shprewind.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9b7c26a8f172ed1b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPGetInfo](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295)

- [`geo\SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L4723)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L4723):**

  ```lm2
  geo\shapelib\SHPOpen(input_pszShapeFile input_pszAccess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-225)

  Source: [shapefil.h:272](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L272) · [shapefil.h:273](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b18d30bf83dba872).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPOpen](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273)

- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5237)

  **Call shape [`SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5237):**

  ```lm2
  geo\shapelib\SHPOpenDiskTree(input_pszQIXFilename input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shptree.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-674)

  Source: [shapefil.h:383](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_8a06921562df298b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPOpenDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)

- [`geo\SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5170)

  **Call shape [`SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5170):**

  ```lm2
  geo\shapelib\SHPOpenLL(input_pszShapeFile input_pszAccess input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-259)

  Source: [shapefil.h:275](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_8937de5c81c6209b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPOpenLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)

- [`geo\SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5199)

  **Call shape [`SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5199):**

  ```lm2
  geo\shapelib\SHPOpenLLEx(input_pszShapeFile input_pszAccess input_psHooks input_bRestoreSHX)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-630)

  Source: [shapefil.h:278](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_8c58646909f7a763).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPOpenLLEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **C implementation:** [shpopen.c:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2828)

  Source: [shapefil.h:320](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320) · [shpdump.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_991d29616347106a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPPartTypeName](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **C implementation:** [shpopen.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1963)

  Source: [shapefil.h:299](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299) · [shprewind.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_2fe98898c5771bee).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPReadObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299)

- [`geo\SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5183)

  **Call shape [`SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5183):**

  ```lm2
  geo\shapelib\SHPRestoreSHX(input_pszShapeFile input_pszAccess input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-653)

  Source: [shapefil.h:282](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_55725f896c611139).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPRestoreSHX](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)

- [`geo\SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5113)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5113):**

  ```lm2
  geo\shapelib\SHPRewindObject(input_hSHP input_psObject)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2999)

  Source: [shapefil.h:314](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314) · [shprewind.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_25914c3275f012fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPRewindObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314)

- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L5009)

  type. It is illegal to free at hand any of the pointer members of the SHPObject structure

  **Call shape [`SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L5009):**

  ```lm2
  geo\shapelib\SHPSetFastModeReadObject(input_hSHP input_bFastMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-942)

  Source: [shpopen.c:941](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shpopen.c#L941) · [shapefil.h:289](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a0282fee59cb9890).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPSetFastModeReadObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L290)

- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5304)

  **Call shape [`SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5304):**

  ```lm2
  geo\shapelib\SHPTreeAddShapeId(input_hTree input_psObject)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shptree.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-488)

  Source: [shapefil.h:367](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_5f7510919ab37825).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPTreeAddShapeId](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)

- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5346)

  **Call shape [`SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5346):**

  ```lm2
  geo\shapelib\SHPTreeTrimExtraNodes(input_hTree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shptree.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-659)

  Source: [shapefil.h:369](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_85395151d9e10ae6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPTreeTrimExtraNodes](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **C implementation:** [shpopen.c:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-2773)

  Source: [shapefil.h:319](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319) · [shpdump.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_613f2e10d654faa4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPTypeName](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319)

- [`geo\SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L4544)

  **Call shape [`SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L4544):**

  ```lm2
  geo\shapelib\SHPWriteHeader(input_hSHP)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-62)

  Source: [shapefil.h:317](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_6f7d8482a9651d68).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPWriteHeader](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)

- [`geo\SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L5023)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Имена и поля/координаты задаются аргументами; SHP/DBF fixtures не включены.

  **Call shape [`SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L5023):**

  ```lm2
  geo\shapelib\SHPWriteObject(input_hSHP input_iShape input_psObject)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shpopen.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=en#line-1390)

  Source: [shapefil.h:300](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300) · [shprewind.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_230f57fb958e9660).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPWriteObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300)

- [`geo\SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5278)

  **Call shape [`SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5278):**

  ```lm2
  geo\shapelib\SHPWriteTree(input_hTree input_pszFilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shptree.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-1042)

  Source: [shapefil.h:365](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_4f9b22497cf685ed).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPWriteTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)

- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5292)

  **Call shape [`SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5292):**

  ```lm2
  geo\shapelib\SHPWriteTreeLL(input_hTree input_pszFilename input_psHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [shptree.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=en#line-1055)

  Source: [shapefil.h:393](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_82676b43bf6f6f65).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Shapefile](https://en.wikipedia.org/wiki/Shapefile) · [Repository: shapelib: SHPWriteTreeLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)

<a id="family-grid"></a>
### Geographic grid cells

| Arguments | Meaning and use |
| --- | --- |
| `h`, `h3`, `origin`, `start`, `end`, `destination`, `parent`, `child` | H3 cell indices for neighbors, paths and hierarchy. |
| `res`, `parentRes`, `childRes` | H3 resolution 0–15: lower for a parent, higher for a child. |
| `k` | Search radius in grid steps. |
| `h3Set`, `numHexes`, `compactedSet`, `numCompacted`, `children`, `out` | Input/output cell sets and counts; query the required result-array size with the corresponding size operation first. |
| `str`, `childPos` | Text H3 index or a child’s ordinal position in the hierarchy. |

- [`geo\areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L2867)

  **Call shape [`areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L2867):**

  ```lm2
  geo\h3\areNeighborCells(input_origin input_destination input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [directedEdge.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-38)

  Source: [h3api.h.in:699](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_f066040a58337ee6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: areNeighborCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L699)

- [`geo\cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2924)

  **Call shape [`cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2924):**

  ```lm2
  geo\h3\cellToCenterChild(input_h input_childRes input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-536)

  Source: [h3api.h.in:616](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_24d3ff62be974c3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToCenterChild](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L616)

- [`geo\cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L3057)

  **Call shape [`cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L3057):**

  ```lm2
  geo\h3\cellToChildPos(input_child input_parentRes input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1387)

  Source: [h3api.h.in:626](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_af917a3d95a1071f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToChildPos](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L626)

- [`geo\cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2937)

  **Call shape [`cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2937):**

  ```lm2
  geo\h3\cellToChildren(input_h input_childRes input_children)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-499)

  Source: [h3api.h.in:606](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_ce305b84260d8c92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToChildren](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L606)

- [`geo\cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L3070)

  **Call shape [`cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L3070):**

  ```lm2
  geo\h3\cellToChildrenSize(input_h input_childRes input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-460)

  Source: [h3api.h.in:602](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_35d29cbc456ab3eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToChildrenSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L602)

- [`geo\cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L2910)

  **Call shape [`cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L2910):**

  ```lm2
  geo\h3\cellToLocalIj(input_origin input_h3 input_mode input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [localij.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-536)

  Source: [h3api.h.in:853](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L853)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_44dcf5cef7bc75fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToLocalIj](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L853)

- [`geo\cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2950)

  **Call shape [`cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2950):**

  ```lm2
  geo\h3\cellToParent(input_h input_parentRes input_parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-416)

  Source: [h3api.h.in:592](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_bd4a8e78ad46336b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: cellToParent](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L592)

- [`geo\childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L3310)

  **Call shape [`childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L3310):**

  ```lm2
  geo\h3\childPosToCell(input_childPos input_parent input_childRes input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1467)

  Source: [h3api.h.in:636](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L636)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_dfe68878f3b85f2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: childPosToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L636)

- [`geo\compactCells`](../../docs/core_catalog/bindings/geo.lm2#L3540)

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

  **Call shape [`compactCells`](../../docs/core_catalog/bindings/geo.lm2#L3540):**

  ```lm2
  geo\h3\compactCells(input_h3Set input_compactedSet input_numHexes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-556)

  Source: [h3api.h.in:645](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L645) · [compactCells.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_f6eeb618b6eec915).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: compactCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L645)

- [`geo\constructCell`](../../docs/core_catalog/bindings/geo.lm2#L3326)

  **Call shape [`constructCell`](../../docs/core_catalog/bindings/geo.lm2#L3326):**

  ```lm2
  geo\h3\constructCell(input_res input_baseCellNumber input_digits input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-135)

  Source: [h3api.h.in:545](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_266e7c3c6efa36af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: constructCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L545)

- [`geo\describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L2684)

  **Call shape [`describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L2684):**

  ```lm2
  geo\h3\describeH3Error(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-74)

  Source: [h3api.h.in:121](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_0a6b17b8e1d27366).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: describeH3Error](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L121)

- [`geo\getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L2713)

  **Call shape [`getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L2713):**

  ```lm2
  geo\h3\getBaseCellNumber(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-98)

  Source: [h3api.h.in:524](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_31873a8f9b583c71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getBaseCellNumber](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L524)

- [`geo\getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3276)

  **Call shape [`getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3276):**

  ```lm2
  geo\h3\getIcosahedronFaces(input_h3 input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1249)

  Source: [h3api.h.in:691](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L691)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_60cd446ca5aea357).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getIcosahedronFaces](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L691)

- [`geo\getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L3043)

  **Call shape [`getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L3043):**

  ```lm2
  geo\h3\getIndexDigit(input_h input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-116)

  Source: [h3api.h.in:535](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_51284a83e2fcf941).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getIndexDigit](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L535)

- [`geo\getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L3397)

  **Call shape [`getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L3397):**

  ```lm2
  geo\h3\getNumCells(input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [latLng.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-279)

  Source: [h3api.h.in:482](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_956c9057ed34f8f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getNumCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L482)

- [`geo\getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L3338)

  **Call shape [`getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L3338):**

  ```lm2
  geo\h3\getPentagons(input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1337)

  Source: [h3api.h.in:504](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_4c8b23956a5abace).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getPentagons](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L504)

- [`geo\getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3578)

  **Call shape [`getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3578):**

  ```lm2
  geo\h3\getRes0Cells(input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [baseCells.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=en#line-931)

  Source: [h3api.h.in:493](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_4f07fc1f9ab79720).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getRes0Cells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L493)

- [`geo\getResolution`](../../docs/core_catalog/bindings/geo.lm2#L2718)

  **Call shape [`getResolution`](../../docs/core_catalog/bindings/geo.lm2#L2718):**

  ```lm2
  geo\h3\getResolution(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-87)

  Source: [h3api.h.in:513](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_8e6b9f63e55b313d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: getResolution](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L513)

- [`geo\gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L2963)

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

  **Call shape [`gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L2963):**

  ```lm2
  geo\h3\gridDisk(input_origin input_k input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-201)

  Source: [h3api.h.in:281](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L281) · [neighbors.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_fc3c954075692378).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridDisk](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L281)

- [`geo\gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2970)

  **Call shape [`gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2970):**

  ```lm2
  geo\h3\gridDiskUnsafe(input_origin input_k input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-649)

  Source: [h3api.h.in:262](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_f739fc4c8ebe7ee0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridDiskUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L262)

- [`geo\gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3413)

  **Call shape [`gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3413):**

  ```lm2
  geo\h3\gridDisksUnsafe(input_h3Set input_length input_k input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-767)

  Source: [h3api.h.in:277](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_575e3033f7fd3a21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridDisksUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L277)

- [`geo\gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L2853)

  **Call shape [`gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L2853):**

  ```lm2
  geo\h3\gridPathCells(input_start input_end input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [localij.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-768)

  Source: [h3api.h.in:844](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_dd0aafced9f18e7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridPathCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L844)

- [`geo\gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2894)

  **Call shape [`gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2894):**

  ```lm2
  geo\h3\gridPathCellsSize(input_start input_end input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [localij.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-624)

  Source: [h3api.h.in:840](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L840)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2c4d276507f722f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridPathCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L840)

- [`geo\gridRing`](../../docs/core_catalog/bindings/geo.lm2#L2977)

  **Call shape [`gridRing`](../../docs/core_catalog/bindings/geo.lm2#L2977):**

  ```lm2
  geo\h3\gridRing(input_origin input_k input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-369)

  Source: [h3api.h.in:305](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_432ac1b89b76b0b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridRing](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L305)

- [`geo\gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2984)

  **Call shape [`gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2984):**

  ```lm2
  geo\h3\gridRingUnsafe(input_origin input_k input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-797)

  Source: [h3api.h.in:302](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_68e10bdd4d951359).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: gridRingUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L302)

- [`geo\h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3201)

  **Call shape [`h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3201):**

  ```lm2
  geo\h3\h3ToString(input_h input_str input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-196)

  Source: [h3api.h.in:562](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_40e67fe347553716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: h3ToString](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L562)

- [`geo\isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L2723)

  **Call shape [`isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L2723):**

  ```lm2
  geo\h3\isPentagon(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-845)

  Source: [h3api.h.in:680](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_b10655bafa20744c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: isPentagon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L680)

- [`geo\isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L2728)

  **Call shape [`isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L2728):**

  ```lm2
  geo\h3\isResClassIII(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-838)

  Source: [h3api.h.in:672](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_610d238030215e20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: isResClassIII](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L672)

- [`geo\isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L2733)

  **Call shape [`isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L2733):**

  ```lm2
  geo\h3\isValidCell(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-343)

  Source: [h3api.h.in:572](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_0aeaebae5977e899).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: isValidCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L572)

- [`geo\isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L2738)

  **Call shape [`isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L2738):**

  ```lm2
  geo\h3\isValidIndex(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-388)

  Source: [h3api.h.in:583](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_db4208d0f2ad0004).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: isValidIndex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L583)

- [`geo\localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3217)

  **Call shape [`localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3217):**

  ```lm2
  geo\h3\localIjToCell(input_origin input_ij input_mode input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [localij.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-570)

  Source: [h3api.h.in:862](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L862)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_cf491c4731dbb942).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: localIjToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L862)

- [`geo\maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3282)

  **Call shape [`maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3282):**

  ```lm2
  geo\h3\maxFaceCount(input_h3 input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1233)

  Source: [h3api.h.in:688](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L688)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_7856ce16ab390a59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: maxFaceCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L688)

- [`geo\maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L3380)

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

  **Call shape [`maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L3380):**

  ```lm2
  geo\h3\maxGridDiskSize(input_k input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-169)

  Source: [h3api.h.in:259](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L259) · [neighbors.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_cd976581dc68084a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: maxGridDiskSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L259)

- [`geo\maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L3386)

  **Call shape [`maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L3386):**

  ```lm2
  geo\h3\maxGridRingSize(input_k input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [algos.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-345)

  Source: [h3api.h.in:299](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2e3d0bbfc419643b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: maxGridRingSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L299)

- [`geo\pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3563)

  **Call shape [`pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3563):**

  ```lm2
  geo\h3\pentagonCount()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [h3Index.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1329)

  Source: [h3api.h.in:501](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_b5117897b2caca08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: pentagonCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L501)

- [`geo\res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3568)

  **Call shape [`res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3568):**

  ```lm2
  geo\h3\res0CellCount()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [baseCells.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=en#line-922)

  Source: [h3api.h.in:490](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_cb5557d3d9934e9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: res0CellCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L490)

- [`geo\stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3294)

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

  **Call shape [`stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3294):**

  ```lm2
  geo\h3\stringToH3(input_str input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-179)

  Source: [h3api.h.in:554](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L554) · [distance.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_1e0c6888c45e6c9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: stringToH3](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L554)

- [`geo\uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L3512)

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

  **Call shape [`uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L3512):**

  ```lm2
  geo\h3\uncompactCells(input_compactedSet input_numCompacted input_outSet input_numOut input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-779)

  Source: [h3api.h.in:661](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L661) · [compactCells.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_2dc53834cea3e3c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: uncompactCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L661)

- [`geo\uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3494)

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

  **Call shape [`uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3494):**

  ```lm2
  geo\h3\uncompactCellsSize(input_compactedSet input_numCompacted input_res input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [h3Index.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-806)

  Source: [h3api.h.in:656](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L656) · [compactCells.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_h3.md#method-capi_24aa6b1d4314f7e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [Repository: h3: uncompactCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L656)

<a id="family-navigation"></a>
### NMEA navigation messages

| Arguments | Meaning and use |
| --- | --- |
| `sentence`, `frame` | Input NMEA sentence and structure for the parsed fields of the selected message type. |
| `strict` | Enables strict format/checksum validation. |
| `date`, `time_`, `tm`, `ts` | Parsed date/time and destination for calendar time or a timestamp. |
| `f`, `new_scale` | minmea value/scale number and a new scale for rescaling. |
| `format`, `varargs`, `talker`, `id` | Parsing format with output arguments or sender/message-type identifiers. |

- [`geo\minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L3859)

  Check sentence validity and checksum. Returns true for valid sentences.

  **Call shape [`minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L3859):**

  ```lm2
  geo\minmea\minmea_check(input_sentence input_strict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-44)

  Source: [minmea.h:204](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L204) · [minmea.h:207](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_ffe28c23608dfadc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_check](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)

- [`geo\minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L3770)

  Calculate raw sentence checksum. Does not check sentence integrity.

  **Call shape [`minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L3770):**

  ```lm2
  geo\minmea\minmea_checksum(input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-29)

  Source: [minmea.h:199](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L199) · [minmea.h:202](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_72612dea011e4473).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_checksum](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)

- [`geo\minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4011)

  Convert GPS UTC date/time representation to a UNIX calendar time.

  **Call shape [`minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4011):**

  ```lm2
  geo\minmea\minmea_getdatetime(input_tm input_date input_time_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-643)

  Source: [minmea.h:253](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L253) · [minmea.h:256](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_c1d1e5a55f0feeb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_getdatetime](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)

- [`geo\minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L3996)

  Convert GPS UTC date/time representation to a UNIX timestamp.

  **Call shape [`minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L3996):**

  ```lm2
  geo\minmea\minmea_gettime(input_ts input_date input_time_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-665)

  Source: [minmea.h:258](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L258) · [minmea.h:261](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_d2bd8ac8ffe0feae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_gettime](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)

- [`geo\minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L3759)

  Check whether a character belongs to the set of characters allowed in a sentence data field.

  **Call shape [`minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L3759):**

  ```lm2
  geo\minmea\minmea_isfield(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [minmea.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-310)

  Source: [minmea.h:306](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L306) · [minmea.h:310](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_a204273c8c74d68f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_isfield](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)

- [`geo\minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L3885)

  Parse a specific type of sentence. Return true on success.

  **Call shape [`minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L3885):**

  ```lm2
  geo\minmea\minmea_parse_gbs(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-395)

  Source: [minmea.h:240](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L240) · [minmea.h:243](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_b16e16f90adabc8f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gbs](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)

- [`geo\minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L3897)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L3897):**

  ```lm2
  geo\minmea\minmea_parse_gga(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-445)

  Source: [minmea.h:245](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245) · [example.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_c3d5f3b2f957ecaa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gga](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245)

- [`geo\minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L3909)

  **Call shape [`minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L3909):**

  ```lm2
  geo\minmea\minmea_parse_gll(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-502)

  Source: [minmea.h:247](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_c0a964df13f1aeac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gll](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)

- [`geo\minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L3921)

  **Call shape [`minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L3921):**

  ```lm2
  geo\minmea\minmea_parse_gsa(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-472)

  Source: [minmea.h:246](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_7bfd3430e1f19f99).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gsa](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)

- [`geo\minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L3933)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L3933):**

  ```lm2
  geo\minmea\minmea_parse_gst(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-525)

  Source: [minmea.h:248](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248) · [example.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_7adef0d696e6d37a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gst](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248)

- [`geo\minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L3945)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L3945):**

  ```lm2
  geo\minmea\minmea_parse_gsv(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-545)

  Source: [minmea.h:249](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249) · [example.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_57b96ee0349422e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gsv](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249)

- [`geo\minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L3957)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L3957):**

  ```lm2
  geo\minmea\minmea_parse_rmc(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-416)

  Source: [minmea.h:244](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244) · [example.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_22ea8328bbc6c294).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_rmc](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244)

- [`geo\minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L3969)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L3969):**

  ```lm2
  geo\minmea\minmea_parse_vtg(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-583)

  Source: [minmea.h:250](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250) · [example.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_802f6638a71ed755).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_vtg](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250)

- [`geo\minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L3981)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L3981):**

  ```lm2
  geo\minmea\minmea_parse_zda(input_frame input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-619)

  Source: [minmea.h:251](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251) · [example.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_18931d033ad88495).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_zda](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251)

- [`geo\minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L3872)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L3872):**

  ```lm2
  geo\minmea\minmea_rescale(input_f input_new_scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [minmea.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-266)

  Source: [minmea.h:263](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L263) · [minmea.h:266](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_2c74ad8341cd0418).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_rescale](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266)

- [`geo\minmea_scan`](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_22cb006ea8444816)

  Scanf-like processor for NMEA sentences. Supports the following formats: c - single character (char *) d - direction, returned as 1/-1, default 0 (int *) f - fractional, returned as value + scale (struct minmea_float *) i - decimal, default zero (int *) s - string (char *) t - talker identifier and type (union minmea_type *) D - date (struct minmea_date *) T - time stamp (struct minmea_time *) _ - ignore this field ; - following fields are optional Returns true on success. See library source code for details.

  **Call form `minmea_scan`:** variadic arguments require a finite typed specialization

  **C implementation:** [minmea.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-88)

  Source: [minmea.h:224](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L224) · [minmea.h:238](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_22cb006ea8444816).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_scan](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)

- [`geo\minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L3821)

  Get sentence id as string.

  **Call shape [`minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L3821):**

  ```lm2
  geo\minmea\minmea_sentence(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-370)

  Source: [minmea.h:214](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L214) · [minmea.h:217](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_268fe564b358c56c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_sentence](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)

- [`geo\minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L3847)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L3847):**

  ```lm2
  geo\minmea\minmea_sentence_id(input_sentence input_strict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-377)

  Source: [minmea.h:219](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L219) · [minmea.h:222](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_a933f08abb88d77f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_sentence_id](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222)

- [`geo\minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L3834)

  Determine talker identifier.

  **Call shape [`minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L3834):**

  ```lm2
  geo\minmea\minmea_talker_id(input_talker input_sentence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [minmea.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-339)

  Source: [minmea.h:209](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L209) · [minmea.h:212](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_567659d9bef60a12).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_talker_id](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)

- [`geo\minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4028)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

  **Call shape [`minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4028):**

  ```lm2
  geo\minmea\minmea_tofloat(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [minmea.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-282)

  Source: [minmea.h:278](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L278) · [minmea.h:282](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_5c12e8e371fabc52).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_tofloat](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282)

<a id="example-capi_5c12e8e371fabc52"></a>
#### Call template: `geo\minmea_tofloat`

Convert value 25 with scale 10 to 2.5.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @geo\minmea\const_struct_minmea_float: f
        return: float
        run:
            return: geo\minmea_tofloat(f)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `f` | Live minmea_float with value=25 and scale=10. |

The check expects the native result: `2.5`.

[LMX example](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2#L59)

Test execution status: `NOT_RUN`.
