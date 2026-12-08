# geospatial:geodesic — method reference

Pinned source version: `2.2`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_0c21c2a7b33f129b"></a>
## `geod_direct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lat1` | `double` | [in] latitude of point 1 (degrees). |
| `lon1` | `double` | [in] longitude of point 1 (degrees). |
| `azi1` | `double` | [in] azimuth at point 1 (degrees). |
| `s12` | `double` | [in] distance from point 1 to point 2 (meters); it can be negative. |
| `plat2` | `@double` | [out] pointer to the latitude of point 2 (degrees). |
| `plon2` | `@double` | [out] pointer to the longitude of point 2 (degrees). |
| `pazi2` | `@double` | [out] pointer to the (forward) azimuth at point 2 (degrees). |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_direct ( const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , double s12 , double * plat2 , double * plon2 , double * pazi2 )
```

Solve the direct geodesic problem.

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

**Native result:** `void GEOD_DLL`.

**Upstream example:**

```c
   struct geod_geodesic g;
   double lat, lon;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_direct(&g, 40.64, -73.78, 45.0, 10e6, &lat, &lon, 0);
   printf("%.5f %.5f\n", lat, lon);
```

Example included in the pinned source documentation; not executed here.

**Upstream usage excerpt:**

```c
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

**Call shape [`geod_direct`](../geo.lm2#L2078):**

```lm2
geo\geodesic\geod_direct(input_g input_lat1 input_lon1 input_azi1 input_s12 input_plat2 input_plon2 input_pazi2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-692)

Source: [geodesic.h:147](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L147) · [geodesic.h:183](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L183) · [direct.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/direct.c#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_direct](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L183)


<a id="method-capi_56093e955659ac4e"></a>
## `geod_directline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [out] a pointer to the object to be initialized. |
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lat1` | `double` | [in] latitude of point 1 (degrees). |
| `lon1` | `double` | [in] longitude of point 1 (degrees). |
| `azi1` | `double` | [in] azimuth at point 1 (degrees). |
| `s12` | `double` | [in] distance from point 1 to point 2 (meters); it can be negative. |
| `caps` | `uint` | [in] bitor'ed combination of ::geod_mask values specifying the capabilities the geod_geodesicline object should possess, i.e., which quantities can be returned in calls to geod_position() and geod_genposition().  This function sets point 3 of the geod_geodesicline to correspond to point 2 of the direct geodesic problem.  See geod_lineinit() for more information. ******************************************************************** |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_directline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , double s12 , unsigned caps )
```

Initialize a geod_geodesicline object in terms of the direct geodesic problem.

**Native result:** `void GEOD_DLL`.

**Call shape [`geod_directline`](../geo.lm2#L2420):**

```lm2
geo\geodesic\geod_directline(input_l input_g input_lat1 input_lon1 input_azi1 input_s12 input_caps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-438)

Source: [geodesic.h:354](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L354) · [geodesic.h:375](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L375)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_directline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L375)


<a id="method-capi_ff5d23aa23cd4fa2"></a>
## `geod_gendirect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lat1` | `double` | [in] latitude of point 1 (degrees). |
| `lon1` | `double` | [in] longitude of point 1 (degrees). |
| `azi1` | `double` | [in] azimuth at point 1 (degrees). |
| `flags` | `uint` | [in] bitor'ed combination of ::geod_flags; `flags` & ::GEOD_ARCMODE determines the meaning of `s12_a12` and `flags` & ::GEOD_LONG_UNROLL "unrolls" `lon2.` |
| `s12_a12` | `double` | [in] if `flags` & ::GEOD_ARCMODE is 0, this is the distance from point 1 to point 2 (meters); otherwise it is the arc length from point 1 to point 2 (degrees); it can be negative. |
| `plat2` | `@double` | [out] pointer to the latitude of point 2 (degrees). |
| `plon2` | `@double` | [out] pointer to the longitude of point 2 (degrees). |
| `pazi2` | `@double` | [out] pointer to the (forward) azimuth at point 2 (degrees). |
| `ps12` | `@double` | [out] pointer to the distance from point 1 to point 2 (meters). |
| `pm12` | `@double` | [out] pointer to the reduced length of geodesic (meters). |
| `pM12` | `@double` | [out] pointer to the geodesic scale of point 2 relative to point 1 (dimensionless). |
| `pM21` | `@double` | [out] pointer to the geodesic scale of point 1 relative to point 2 (dimensionless). |
| `pS12` | `@double` | [out] pointer to the area under the geodesic (meters<sup>2</sup>). |

**LMX result type:** `double_GEOD_DLL`.

```c
double GEOD_DLL geod_gendirect ( const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned flags , double s12_a12 , double * plat2 , double * plon2 , double * pazi2 , double * ps12 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )
```

The general direct geodesic problem.

g must have been initialized with a call to geod_init().  `lat1`
should be in the range [−90°, 90°].  The function value \e
a12 equals `s12_a12` if `flags` & ::GEOD_ARCMODE.  Any of the "return"
arguments, `plat2`, etc., may be replaced by 0, if you do not need some
quantities computed.

With `flags` & ::GEOD_LONG_UNROLL bit set, the longitude is "unrolled" so
that the quantity `lon2` − `lon1` indicates how many times and in
what sense the geodesic encircles the ellipsoid.
********************************************************************

**Result:** `a12` arc length from point 1 to point 2 (degrees).

**Call shape [`geod_gendirect`](../geo.lm2#L2176):**

```lm2
geo\geodesic\geod_gendirect(input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-668)

Source: [geodesic.h:187](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L187) · [geodesic.h:225](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L225)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_gendirect](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L225)


<a id="method-capi_a095513452939bb2"></a>
## `geod_gendirectline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [out] a pointer to the object to be initialized. |
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lat1` | `double` | [in] latitude of point 1 (degrees). |
| `lon1` | `double` | [in] longitude of point 1 (degrees). |
| `azi1` | `double` | [in] azimuth at point 1 (degrees). |
| `flags` | `uint` | [in] either ::GEOD_NOFLAGS or ::GEOD_ARCMODE to determining the meaning of the `s12_a12.` |
| `s12_a12` | `double` | [in] if `flags` = ::GEOD_NOFLAGS, this is the distance from point 1 to point 2 (meters); if `flags` = ::GEOD_ARCMODE, it is the arc length from point 1 to point 2 (degrees); it can be negative. |
| `caps` | `uint` | [in] bitor'ed combination of ::geod_mask values specifying the capabilities the geod_geodesicline object should possess, i.e., which quantities can be returned in calls to geod_position() and geod_genposition().  This function sets point 3 of the geod_geodesicline to correspond to point 2 of the direct geodesic problem.  See geod_lineinit() for more information. ******************************************************************** |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_gendirectline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned flags , double s12_a12 , unsigned caps )
```

Initialize a geod_geodesicline object in terms of the direct geodesic problem specified in terms of either distance or arc length.

**Native result:** `void GEOD_DLL`.

**Call shape [`geod_gendirectline`](../geo.lm2#L2477):**

```lm2
geo\geodesic\geod_gendirectline(input_l input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_caps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-429)

Source: [geodesic.h:381](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L381) · [geodesic.h:406](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L406)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_gendirectline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L406)


<a id="method-capi_526003efb9fc7595"></a>
## `geod_geninverse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lat1` | `double` | [in] latitude of point 1 (degrees). |
| `lon1` | `double` | [in] longitude of point 1 (degrees). |
| `lat2` | `double` | [in] latitude of point 2 (degrees). |
| `lon2` | `double` | [in] longitude of point 2 (degrees). |
| `ps12` | `@double` | [out] pointer to the distance from point 1 to point 2 (meters). |
| `pazi1` | `@double` | [out] pointer to the azimuth at point 1 (degrees). |
| `pazi2` | `@double` | [out] pointer to the (forward) azimuth at point 2 (degrees). |
| `pm12` | `@double` | [out] pointer to the reduced length of geodesic (meters). |
| `pM12` | `@double` | [out] pointer to the geodesic scale of point 2 relative to point 1 (dimensionless). |
| `pM21` | `@double` | [out] pointer to the geodesic scale of point 1 relative to point 2 (dimensionless). |
| `pS12` | `@double` | [out] pointer to the area under the geodesic (meters<sup>2</sup>). |

**LMX result type:** `double_GEOD_DLL`.

```c
double GEOD_DLL geod_geninverse ( const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , double * ps12 , double * pazi1 , double * pazi2 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )
```

The general inverse geodesic calculation.

g must have been initialized with a call to geod_init().  `lat1` and
lat2 should be in the range [−90°, 90°].  Any of the
"return" arguments `ps12`, etc., may be replaced by 0, if you do not need
some quantities computed.
********************************************************************

**Result:** `a12` arc length from point 1 to point 2 (degrees).

**Call shape [`geod_geninverse`](../geo.lm2#L2136):**

```lm2
geo\geodesic\geod_geninverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2 input_pm12 input_pM12 input_pM21 input_pS12)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1054)

Source: [geodesic.h:276](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L276) · [geodesic.h:303](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_geninverse](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L303)


<a id="method-capi_d523970b980f6516"></a>
## `geod_genposition`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@const_struct_geod_geodesicline` | [in] a pointer to the geod_geodesicline object specifying the geodesic line. |
| `flags` | `uint` | [in] bitor'ed combination of ::geod_flags; `flags` & ::GEOD_ARCMODE determines the meaning of `s12_a12` and `flags` & ::GEOD_LONG_UNROLL "unrolls" `lon2`; if `flags` & ::GEOD_ARCMODE is 0, then `l` must have been initialized with `caps` \|= ::GEOD_DISTANCE_IN. |
| `s12_a12` | `double` | [in] if `flags` & ::GEOD_ARCMODE is 0, this is the distance from point 1 to point 2 (meters); otherwise it is the arc length from point 1 to point 2 (degrees); it can be negative. |
| `plat2` | `@double` | [out] pointer to the latitude of point 2 (degrees). |
| `plon2` | `@double` | [out] pointer to the longitude of point 2 (degrees); requires that `l` was initialized with `caps` \|= ::GEOD_LONGITUDE. |
| `pazi2` | `@double` | [out] pointer to the (forward) azimuth at point 2 (degrees). |
| `ps12` | `@double` | [out] pointer to the distance from point 1 to point 2 (meters); requires that `l` was initialized with `caps` \|= ::GEOD_DISTANCE. |
| `pm12` | `@double` | [out] pointer to the reduced length of geodesic (meters); requires that `l` was initialized with `caps` \|= ::GEOD_REDUCEDLENGTH. |
| `pM12` | `@double` | [out] pointer to the geodesic scale of point 2 relative to point 1 (dimensionless); requires that `l` was initialized with `caps` \|= ::GEOD_GEODESICSCALE. |
| `pM21` | `@double` | [out] pointer to the geodesic scale of point 1 relative to point 2 (dimensionless); requires that `l` was initialized with `caps` \|= ::GEOD_GEODESICSCALE. |
| `pS12` | `@double` | [out] pointer to the area under the geodesic (meters<sup>2</sup>); requires that `l` was initialized with `caps` \|= ::GEOD_AREA. |

**LMX result type:** `double_GEOD_DLL`.

```c
double GEOD_DLL geod_genposition ( const struct geod_geodesicline * l , unsigned flags , double s12_a12 , double * plat2 , double * plon2 , double * pazi2 , double * ps12 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )
```

The general position function.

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

**Call shape [`geod_genposition`](../geo.lm2#L2363):**

```lm2
geo\geodesic\geod_genposition(input_l input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-445)

Source: [geodesic.h:486](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L486) · [geodesic.h:550](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L550)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_genposition](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L550)


<a id="method-capi_6d51b443b7581cfe"></a>
## `geod_gensetdistance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [in,out] a pointer to the geod_geodesicline object. |
| `flags` | `uint` | [in] either ::GEOD_NOFLAGS or ::GEOD_ARCMODE to determining the meaning of the `s13_a13.` |
| `s13_a13` | `double` | [in] if `flags` = ::GEOD_NOFLAGS, this is the distance from point 1 to point 3 (meters); if `flags` = ::GEOD_ARCMODE, it is the arc length from point 1 to point 3 (degrees); it can be negative.  If flags = ::GEOD_NOFLAGS, this calls geod_setdistance().  If flags = ::GEOD_ARCMODE, the `s13` is only set if the geod_geodesicline object has been constructed with `caps` \|= ::GEOD_DISTANCE. ******************************************************************** |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_gensetdistance ( struct geod_geodesicline * l , unsigned flags , double s13_a13 )
```

Specify position of point 3 in terms of either distance or arc length.

**Native result:** `void GEOD_DLL`.

**Call shape [`geod_gensetdistance`](../geo.lm2#L2519):**

```lm2
geo\geodesic\geod_gensetdistance(input_l input_flags input_s13_a13)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-655)

Source: [geodesic.h:569](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L569) · [geodesic.h:584](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L584)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_gensetdistance](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L584)


<a id="method-capi_aa25a8704ef3bb24"></a>
## `geod_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@struct_geod_geodesic` | [out] a pointer to the object to be initialized. |
| `a` | `double` | [in] the equatorial radius (meters). |
| `f` | `double` | [in] the flattening. ******************************************************************** |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_init ( struct geod_geodesic * g , double a , double f )
```

Initialize a geod_geodesic object.

**Native result:** `void GEOD_DLL`.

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

**Call shape [`geod_init`](../geo.lm2#L2378):**

```lm2
geo\geodesic\geod_init(input_g input_a input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-302)

Source: [geodesic.h:138](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L138) · [geodesic.h:145](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L145) · [direct.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/direct.c#L26)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_init](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L145)


<a id="method-capi_1ddf2392ac9cac68"></a>
## `geod_inverse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lat1` | `double` | [in] latitude of point 1 (degrees). |
| `lon1` | `double` | [in] longitude of point 1 (degrees). |
| `lat2` | `double` | [in] latitude of point 2 (degrees). |
| `lon2` | `double` | [in] longitude of point 2 (degrees). |
| `ps12` | `@double` | [out] pointer to the distance from point 1 to point 2 (meters). |
| `pazi1` | `@double` | [out] pointer to the azimuth at point 1 (degrees). |
| `pazi2` | `@double` | [out] pointer to the (forward) azimuth at point 2 (degrees). |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_inverse ( const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , double * ps12 , double * pazi1 , double * pazi2 )
```

Solve the inverse geodesic problem.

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

**Native result:** `void GEOD_DLL`.

**Upstream example:**

```c
   struct geod_geodesic g;
   double s12;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, 0, 0);
   printf("%.3f\n", s12);
```

Example included in the pinned source documentation; not executed here.

**Upstream usage excerpt:**

```c
  double lat1, lon1, azi1, lat2, lon2, azi2, s12;
  struct geod_geodesic g;

  geod_init(&g, a, f);
  while (scanf("%lf %lf %lf %lf", &lat1, &lon1, &lat2, &lon2) == 4) {
    geod_inverse(&g, lat1, lon1, lat2, lon2, &s12, &azi1, &azi2);
    printf("%.15f %.15f %.10f\n", azi1, azi2, s12);
  }
  return 0;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Числовые строки stdin; форматы аргументов описаны в комментарии исходника.

**Call shape [`geod_inverse`](../geo.lm2#L2102):**

```lm2
geo\geodesic\geod_inverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1085)

Source: [geodesic.h:233](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L233) · [geodesic.h:271](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L271) · [inverse.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/inverse.c#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_inverse](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L271)


<a id="method-capi_ca37107106eb5591"></a>
## `geod_inverseline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [out] a pointer to the object to be initialized. |
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lat1` | `double` | [in] latitude of point 1 (degrees). |
| `lon1` | `double` | [in] longitude of point 1 (degrees). |
| `lat2` | `double` | [in] latitude of point 2 (degrees). |
| `lon2` | `double` | [in] longitude of point 2 (degrees). |
| `caps` | `uint` | [in] bitor'ed combination of ::geod_mask values specifying the capabilities the geod_geodesicline object should possess, i.e., which quantities can be returned in calls to geod_position() and geod_genposition().  This function sets point 3 of the geod_geodesicline to correspond to point 2 of the inverse geodesic problem.  See geod_lineinit() for more information. ******************************************************************** |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_inverseline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , unsigned caps )
```

Initialize a geod_geodesicline object in terms of the inverse geodesic problem.

**Native result:** `void GEOD_DLL`.

**Call shape [`geod_inverseline`](../geo.lm2#L2446):**

```lm2
geo\geodesic\geod_inverseline(input_l input_g input_lat1 input_lon1 input_lat2 input_lon2 input_caps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1068)

Source: [geodesic.h:412](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L412) · [geodesic.h:432](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L432)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_inverseline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L432)


<a id="method-capi_7596259e58406e18"></a>
## `geod_lineinit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [out] a pointer to the object to be initialized. |
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lat1` | `double` | [in] latitude of point 1 (degrees). |
| `lon1` | `double` | [in] longitude of point 1 (degrees). |
| `azi1` | `double` | [in] azimuth at point 1 (degrees). |
| `caps` | `uint` | [in] bitor'ed combination of ::geod_mask values specifying the capabilities the geod_geodesicline object should possess, i.e., which quantities can be returned in calls to geod_position() and geod_genposition(). |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_lineinit ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned caps )
```

Initialize a geod_geodesicline object.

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

**Native result:** `void GEOD_DLL`.

**Call shape [`geod_lineinit`](../geo.lm2#L2500):**

```lm2
geo\geodesic\geod_lineinit(input_l input_g input_lat1 input_lon1 input_azi1 input_caps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-419)

Source: [geodesic.h:310](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L310) · [geodesic.h:349](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L349)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_lineinit](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L349)


<a id="method-capi_27244952222eeab7"></a>
## `geod_polygon_addedge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `p` | `@struct_geod_polygon` | [in,out] a pointer to the geod_polygon object specifying the polygon. |
| `azi` | `double` | [in] azimuth at current point (degrees). |
| `s` | `double` | [in] distance from current point to next point (meters). |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygon_addedge ( const struct geod_geodesic * g , struct geod_polygon * p , double azi , double s )
```

Add an edge to the polygon or polyline.

g and `p` must have been initialized with calls to geod_init() and
geod_polygon_init(), respectively.  The same `g` must be used for all the
points and edges in a polygon.  This does nothing if no points have been
added yet.  The `lat` and `lon` fields of `p` give the location of the
new vertex.
********************************************************************

**Native result:** `void GEOD_DLL`.

**Call shape [`geod_polygon_addedge`](../geo.lm2#L2284):**

```lm2
geo\geodesic\geod_polygon_addedge(input_g input_p input_azi input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1847)

Source: [geodesic.h:637](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L637) · [geodesic.h:653](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L653)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_addedge](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L653)


<a id="method-capi_80429e3911b491b0"></a>
## `geod_polygon_addpoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `p` | `@struct_geod_polygon` | [in,out] a pointer to the geod_polygon object specifying the polygon. |
| `lat` | `double` | [in] the latitude of the point (degrees). |
| `lon` | `double` | [in] the longitude of the point (degrees). |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygon_addpoint ( const struct geod_geodesic * g , struct geod_polygon * p , double lat , double lon )
```

Add a point to the polygon or polyline.

g and `p` must have been initialized with calls to geod_init() and
geod_polygon_init(), respectively.  The same `g` must be used for all the
points and edges in a polygon.  `lat` should be in the range
[−90°, 90°].

An example of the use of this function is given in the documentation for
geod_polygon_compute().
********************************************************************

**Native result:** `void GEOD_DLL`.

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

**Call shape [`geod_polygon_addpoint`](../geo.lm2#L2300):**

```lm2
geo\geodesic\geod_polygon_addpoint(input_g input_p input_lat input_lon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1826)

Source: [geodesic.h:615](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L615) · [geodesic.h:633](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L633) · [planimeter.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/planimeter.c#L33)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_addpoint](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L633)


<a id="method-capi_d7459d3e8916986e"></a>
## `geod_polygon_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@struct_geod_polygon` | [in,out] a pointer to the object to be cleared. ******************************************************************** |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygon_clear ( struct geod_polygon * p )
```

Clear the polygon, allowing a new polygon to be started.

**Native result:** `void GEOD_DLL`.

**Call shape [`geod_polygon_clear`](../geo.lm2#L2551):**

```lm2
geo\geodesic\geod_polygon_clear(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1819)

Source: [geodesic.h:608](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L608) · [geodesic.h:613](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L613)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_clear](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L613)


<a id="method-capi_3b3aaeb3065dffda"></a>
## `geod_polygon_compute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `p` | `@const_struct_geod_polygon` | [in] a pointer to the geod_polygon object specifying the polygon. |
| `reverse` | `int` | [in] if non-zero then clockwise (instead of counter-clockwise) traversal counts as a positive area. |
| `sign` | `int` | [in] if non-zero then return a signed result for the area if the polygon is traversed in the "wrong" direction instead of returning the area for the rest of the earth. |
| `pA` | `@double` | [out] pointer to the area of the polygon (meters<sup>2</sup>); only set if `polyline` is non-zero in the call to geod_polygon_init(). |
| `pP` | `@double` | [out] pointer to the perimeter of the polygon or length of the polyline (meters). |

**LMX result type:** `unsigned_GEOD_DLL`.

```c
unsigned GEOD_DLL geod_polygon_compute ( const struct geod_geodesic * g , const struct geod_polygon * p , int reverse , int sign , double * pA , double * pP )
```

Return the results for a polygon.

pA or `pP` to zero, if you do not want the corresponding quantity
returned.

More points can be added to the polygon after this call.

Example, compute the perimeter and area of the geodesic triangle with
vertices (0°N,0°E), (0°N,90°E), (90°N,0°E).
********************************************************************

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

**Upstream usage excerpt:**

```c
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

**Call shape [`geod_polygon_compute`](../geo.lm2#L2267):**

```lm2
geo\geodesic\geod_polygon_compute(input_g input_p input_reverse input_sign input_pA input_pP)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1868)

Source: [geodesic.h:657](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L657) · [geodesic.h:702](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L702) · [planimeter.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/planimeter.c#L34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_compute](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L702)


<a id="method-capi_8080e962e56ab2a9"></a>
## `geod_polygon_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@struct_geod_polygon` | [out] a pointer to the object to be initialized. |
| `polylinep` | `int` | [in] non-zero if a polyline instead of a polygon.  If `polylinep` is zero, then the sequence of vertices and edges added by geod_polygon_addpoint() and geod_polygon_addedge() define a polygon and the perimeter and area are returned by geod_polygon_compute().  If \e polylinep is non-zero, then the vertices and edges define a polyline and only the perimeter is returned by geod_polygon_compute().  The area and perimeter are accumulated at two times the standard floating point precision to guard against the loss of accuracy with many-sided polygons.  At any point you can ask for the perimeter and area so far.  An example of the use of this function is given in the documentation for geod_polygon_compute(). ******************************************************************** |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygon_init ( struct geod_polygon * p , int polylinep )
```

Initialize a geod_polygon object.

**Native result:** `void GEOD_DLL`.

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

**Call shape [`geod_polygon_init`](../geo.lm2#L2539):**

```lm2
geo\geodesic\geod_polygon_init(input_p input_polylinep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1814)

Source: [geodesic.h:587](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L587) · [geodesic.h:606](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L606) · [planimeter.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/planimeter.c#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_init](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L606)


<a id="method-capi_9f42006a5ac78ac8"></a>
## `geod_polygon_testedge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `p` | `@const_struct_geod_polygon` | [in] a pointer to the geod_polygon object specifying the polygon. |
| `azi` | `double` | [in] azimuth at current point (degrees). |
| `s` | `double` | [in] distance from current point to final test point (meters). |
| `reverse` | `int` | [in] if non-zero then clockwise (instead of counter-clockwise) traversal counts as a positive area. |
| `sign` | `int` | [in] if non-zero then return a signed result for the area if the polygon is traversed in the "wrong" direction instead of returning the area for the rest of the earth. |
| `pA` | `@double` | [out] pointer to the area of the polygon (meters<sup>2</sup>); only set if `polyline` is non-zero in the call to geod_polygon_init(). |
| `pP` | `@double` | [out] pointer to the perimeter of the polygon or length of the polyline (meters). |

**LMX result type:** `unsigned_GEOD_DLL`.

```c
unsigned GEOD_DLL geod_polygon_testedge ( const struct geod_geodesic * g , const struct geod_polygon * p , double azi , double s , int reverse , int sign , double * pA , double * pP )
```

Return the results assuming a tentative final test point is added via an azimuth and distance; however, the data for the test point is not saved. This lets you report a running result for the perimeter and area as the user moves the mouse cursor. Ordinary floating point arithmetic is used to accumulate the data for the test point; thus the area and perimeter returned are less accurate than if geod_polygon_addedge() and geod_polygon_compute() are used.

**Result:** the number of points.
********************************************************************

**Call shape [`geod_polygon_testedge`](../geo.lm2#L2207):**

```lm2
geo\geodesic\geod_polygon_testedge(input_g input_p input_azi input_s input_reverse input_sign input_pA input_pP)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1932)

Source: [geodesic.h:739](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L739) · [geodesic.h:764](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L764)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_testedge](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L764)


<a id="method-capi_b1ad9400e99ac427"></a>
## `geod_polygon_testpoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `p` | `@const_struct_geod_polygon` | [in] a pointer to the geod_polygon object specifying the polygon. |
| `lat` | `double` | [in] the latitude of the test point (degrees). |
| `lon` | `double` | [in] the longitude of the test point (degrees). |
| `reverse` | `int` | [in] if non-zero then clockwise (instead of counter-clockwise) traversal counts as a positive area. |
| `sign` | `int` | [in] if non-zero then return a signed result for the area if the polygon is traversed in the "wrong" direction instead of returning the area for the rest of the earth. |
| `pA` | `@double` | [out] pointer to the area of the polygon (meters<sup>2</sup>); only set if `polyline` is non-zero in the call to geod_polygon_init(). |
| `pP` | `@double` | [out] pointer to the perimeter of the polygon or length of the polyline (meters). |

**LMX result type:** `unsigned_GEOD_DLL`.

```c
unsigned GEOD_DLL geod_polygon_testpoint ( const struct geod_geodesic * g , const struct geod_polygon * p , double lat , double lon , int reverse , int sign , double * pA , double * pP )
```

Return the results assuming a tentative final test point is added; however, the data for the test point is not saved. This lets you report a running result for the perimeter and area as the user moves the mouse cursor. Ordinary floating point arithmetic is used to accumulate the data for the test point; thus the area and perimeter returned are less accurate than if geod_polygon_addpoint() and geod_polygon_compute() are used.

lat should be in the range [−90°, 90°].
********************************************************************

**Result:** the number of points.

**Call shape [`geod_polygon_testpoint`](../geo.lm2#L2238):**

```lm2
geo\geodesic\geod_polygon_testpoint(input_g input_p input_lat input_lon input_reverse input_sign input_pA input_pP)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1893)

Source: [geodesic.h:707](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L707) · [geodesic.h:733](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L733)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygon_testpoint](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L733)


<a id="method-capi_5d48fa951877e053"></a>
## `geod_polygonarea`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] a pointer to the geod_geodesic object specifying the ellipsoid. |
| `lats` | `double_array_parameter` | [in] an array of latitudes of the polygon vertices (degrees). |
| `lons` | `double_array_parameter` | [in] an array of longitudes of the polygon vertices (degrees). |
| `n` | `int` | [in] the number of vertices. |
| `pA` | `@double` | [out] pointer to the area of the polygon (meters<sup>2</sup>). |
| `pP` | `@double` | [out] pointer to the perimeter of the polygon (meters). |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygonarea ( const struct geod_geodesic * g , double lats [ ] , double lons [ ] , int n , double * pA , double * pP )
```

A simple interface for computing the area of a geodesic polygon.

lats should be in the range [−90°, 90°].

Arbitrarily complex polygons are allowed.  In the case self-intersecting
of polygons the area is accumulated "algebraically", e.g., the areas of
the 2 loops in a figure-8 polygon will partially cancel.  There's no need
to "close" the polygon by repeating the first vertex.  The area returned
is signed with counter-clockwise traversal being treated as positive.

Example, compute the area of Antarctica:
********************************************************************

**Native result:** `void GEOD_DLL`.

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

**Call shape [`geod_polygonarea`](../geo.lm2#L2053):**

```lm2
geo\geodesic\geod_polygonarea(input_g input_lats input_lons input_n input_pA input_pP)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-1974)

Source: [geodesic.h:770](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L770) · [geodesic.h:803](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L803)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_polygonarea](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L803)


<a id="method-capi_d166686d72f355ea"></a>
## `geod_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@const_struct_geod_geodesicline` | [in] a pointer to the geod_geodesicline object specifying the geodesic line. |
| `s12` | `double` | [in] distance from point 1 to point 2 (meters); it can be negative. |
| `plat2` | `@double` | [out] pointer to the latitude of point 2 (degrees). |
| `plon2` | `@double` | [out] pointer to the longitude of point 2 (degrees); requires that `l` was initialized with `caps` \|= ::GEOD_LONGITUDE. |
| `pazi2` | `@double` | [out] pointer to the (forward) azimuth at point 2 (degrees). |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_position ( const struct geod_geodesicline * l , double s12 , double * plat2 , double * plon2 , double * pazi2 )
```

Compute the position along a geod_geodesicline.

l must have been initialized with a call, e.g., to geod_lineinit(),
with `caps` |= ::GEOD_DISTANCE_IN (or `caps` = 0).  The values of \e
lon2 and `azi2` returned are in the range [−180°, 180°].
Any of the "return" arguments `plat2`, etc., may be replaced by 0, if you
do not need some quantities computed.

Example, compute way points between JFK and Singapore Changi Airport
the "obvious" way using geod_direct():
A faster way using geod_position():
********************************************************************

**Native result:** `void GEOD_DLL`.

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

**Upstream example:**

```c
   struct geod_geodesic g;
   struct geod_geodesicline l;
   double lat[101], lon[101];
   int i;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_inverseline(&l, &g, 40.64, -73.78, 1.36, 103.99, 0);
   for (i = 0; i <= 100; ++i) {
     geod_position(&l, i * l.s13 * 0.01, lat + i, lon + i, 0);
     printf("%.5f %.5f\n", lat[i], lon[i]);
   }
```

Example included in the pinned source documentation; not executed here.

**Call shape [`geod_position`](../geo.lm2#L2321):**

```lm2
geo\geodesic\geod_position(input_l input_s12 input_plat2 input_plon2 input_pazi2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-662)

Source: [geodesic.h:438](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L438) · [geodesic.h:483](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L483)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_position](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L483)


<a id="method-capi_9ede2e257a1b2a28"></a>
## `geod_setdistance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [in,out] a pointer to the geod_geodesicline object. |
| `s13` | `double` | [in] the distance from point 1 to point 3 (meters); it can be negative.  This is only useful if the geod_geodesicline object has been constructed with `caps` \|= ::GEOD_DISTANCE_IN. ******************************************************************** |

**LMX result type:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_setdistance ( struct geod_geodesicline * l , double s13 )
```

Specify position of point 3 in terms of distance.

**Native result:** `void GEOD_DLL`.

**Call shape [`geod_setdistance`](../geo.lm2#L2393):**

```lm2
geo\geodesic\geod_setdistance(input_l input_s13)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [geodesic.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=en#line-643)

Source: [geodesic.h:557](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L557) · [geodesic.h:567](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L567)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Geodesics on an ellipsoid](https://en.wikipedia.org/wiki/Geodesics_on_an_ellipsoid) · [Repository: geodesic: geod_setdistance](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L567)
