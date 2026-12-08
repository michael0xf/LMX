# base:tinyspline — method reference

Pinned source version: `0.6.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_aefed93ad97c6831"></a>
## `ts_arr_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@tsReal` | [in] The array to be filled. |
| `num` | `size_t` | [in] Fill length. |
| `val` | `tsReal` | [in] The value to fill into `arr.` |

```c
void TINYSPLINE_API ts_arr_fill ( tsReal * arr , size_t num , tsReal val )
```

Fills the given array `arr` with `val.`

**Native result:** `void`.

**Call shape [`ts_arr_fill`](../math.lm2#L39426):**

```lm2
math\spline\tinyspline\ts_arr_fill(input_arr input_num input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3457)

Source: [tinyspline.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3075) · [tinyspline.h:3086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3086)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7b6db2ab32a288d0"></a>
## `ts_bspline_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `@const_tsBSpline` | [in] The spline which is to be aligned with `s2.` |
| `s2` | `@const_tsBSpline` | [in] The spline which is to be aligned with `s1.` |
| `epsilon` | `tsReal` | [in] Spline alignment relies on degree elevation. This parameter is used in ::ts_bspline_elevate_degree to check whether two control points, `p1` and `p2`, are "equal", that is, the distance between `p1` and `p2` is less than or equal to `epsilon.` A viable default value is ::TS_POINT_EPSILON. |
| `s1_out` | `@tsBSpline` | [out] The aligned version of `s1.` |
| `s2_out` | `@tsBSpline` | [out] The aligned version of `s2.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_align ( const tsBSpline * s1 , const tsBSpline * s2 , tsReal epsilon , tsBSpline * s1_out , tsBSpline * s2_out , tsStatus * status )
```

Modifies the splines `s1` and `s2` such that they have same degree and number of control points/knots (without modifying the shape of `s1` and s2). The resulting splines are stored in `s1_out` and `s2_out.` If s1 != `s1_out`, the internal state of `s1` is not modified, that is, s1_out is a new, independent ::tsBSpline instance. The same is true for s2 and `s2_out.`

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_align`](../math.lm2#L38490):**

```lm2
math\spline\tinyspline\ts_bspline_align(input_s1 input_s2 input_epsilon input_s1_out input_s2_out input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2630)

Source: [tinyspline.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2424) · [tinyspline.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2454)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_a837e2c0527b211c"></a>
## `ts_bspline_bisect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to evaluate |
| `value` | `tsReal` | [in] The value (point at component `index`) to find. |
| `epsilon` | `tsReal` | [in] The maximum distance (inclusive). |
| `persnickety` | `int` | [in] Indicates whether TS_NO_RESULT should be returned if there is no point P satisfying the distance condition (!= 0 to enable, == 0 to disable). If disabled, the best fitting point is returned. |
| `index` | `size_t` | [in] The point's component. |
| `ascending` | `int` | [in] Indicates whether the control points of `spline` are sorted in ascending (!= 0) or in descending (== 0) order at component `index.` |
| `max_iter` | `size_t` | [in] The maximum number of iterations (30 is a sane default value). |
| `net` | `@tsDeBoorNet` | [out] The output parameter. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_bisect ( const tsBSpline * spline , tsReal value , tsReal epsilon , int persnickety , size_t index , int ascending , size_t max_iter , tsDeBoorNet * net , tsStatus * status )
```

Tries to find a point P on `spline` such that:

ts_distance(P[index], value, 1) <= fabs(epsilon)

This function is using the bisection method to determine P. Accordingly, it
is expected that the control points of `spline` are sorted at component
index either in ascending order (if `ascending` != 0) or in descending
order (if `ascending` == 0). If the control points of `spline` are not
sorted at component `index`, the behaviour of this function is undefined.
For the sake of fail-safeness, the distance of P[index] and `value` is
compared with the absolute value of `epsilon` (using fabs).

The bisection method is an iterative approach which minimizes the error
(`epsilon`) with each iteration step until an "optimum" was found. However,
there may be no point P satisfying the distance condition. Thus, the number
of iterations must be limited (`max_iter`). Depending on the domain of the
control points of `spline` at component `index` and `epsilon`,
max_iter ranges from 7 to 50. In most cases `max_iter` == 30 should be
fine though. The parameter `persnickety` allows to define the behaviour of
this function is case no point was found after `max_iter` iterations. If
enabled (!= 0), TS_NO_RESULT is returned. If disabled (== 0), the best
fitting point is returned.

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If the dimension of the control points of `spline` <= `index.`
TS_NO_RESULT
If `persnickety` is enabled (!= 0) and there is no point P satisfying
the distance condition.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_bisect`](../math.lm2#L38971):**

```lm2
math\spline\tinyspline\ts_bspline_bisect(input_spline input_value input_epsilon input_persnickety input_index input_ascending input_max_iter input_net input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1419)

Source: [tinyspline.h:1817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1817) · [tinyspline.h:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1873)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c5e2a8abe1aefce7"></a>
## `ts_bspline_chord_lengths`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to query. |
| `knots` | `@const_tsReal` | [in] The knots to evaluate `spline` at. |
| `num` | `size_t` | [in] Number of knots in `knots.` |
| `lengths` | `@tsReal` | [out] The cumulative chord lengths. <tt>lengths[i]</tt> is the length of \p spline at knot <tt>i</tt> (<tt>knots[i]</tt>). |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_chord_lengths ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * lengths , tsStatus * status )
```

Computes the cumulative chord lengths of the points of the given knots. Note that the first length (i.e., <tt>lengths[0]</tt>) is always `0`, even if the minimum of the domain of `spline` is less than the first knot (i.e., <tt>knots[0]</tt>). Also, the returned lengths may be inaccurate if `spline` is discontinuous (i.e., the multiplicity of one of the interior knots is equal to the order of spline) with unequal evaluation points---in such case only the first result of the evaluation is included in the calculation.

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at one of the knots in `knots.`
TS_KNOTS_DECR
If `knots` is not monotonically increasing.
TS_MALLOC
If memory allocation failed.

pre: `knots` and `lengths` have length `num.`

**Call shape [`ts_bspline_chord_lengths`](../math.lm2#L38591):**

```lm2
math\spline\tinyspline\ts_bspline_chord_lengths(input_spline input_knots input_num input_lengths input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1691)

Source: [tinyspline.h:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2005) · [tinyspline.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2037)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b32bba86cf117101"></a>
## `ts_bspline_compute_rmf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to query. |
| `knots` | `@const_tsReal` | [in] The knots to query `spline` at. |
| `num` | `size_t` | [in] Number of elements in `knots` and `frames.` Can be `0.` |
| `has_first_normal` | `int` | [in] Indicates whether the normal of the first element of `frames` should be taken as starting value for the algorithm. If `0`, the starting normal is determined based on the tangent of `spline` at `knots`[0]. Note that, if the argument value is not `0`, it is up to the caller of this function to ensure that the supplied normal is valid. The function only normalizes the supplied value. |
| `frames` | `@tsFrame` | [in, out] Stores the computed frames. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_compute_rmf ( const tsBSpline * spline , const tsReal * knots , size_t num , int has_first_normal , tsFrame * frames , tsStatus * status )
```

Computes a sequence of three-dimensional frames (see ::tsFrame) for the spline `spline.` The position of the frames corresponds to the knots in \p knots. The implementation is based on:

{10.1145/1330511.1330513,
author =       {Wang, Wenping and J\"{u}ttler, Bert and Zheng, Dayue
and Liu, Yang},
title =        {Computation of Rotation Minimizing Frames},
year =         {2008},
issue_date =   {March 2008},
publisher =    {Association for Computing Machinery},
address =      {New York, NY, USA},
volume =       {27},
number =       {1},
issn =         {0730-0301},
url =          {https://doi.org/10.1145/1330511.1330513},
doi =          {10.1145/1330511.1330513},
abstract =     {Due to its minimal twist, the rotation minimizing
frame (RMF) is widely used in computer graphics,
including sweep or blending surface modeling, motion
design and control in computer animation and
robotics, streamline visualization, and tool path
planning in CAD/CAM. We present a novel simple and
efficient method for accurate and stable computation
of RMF of a curve in 3D. This method, called the
double reflection method, uses two reflections to
compute each frame from its preceding one to yield a
sequence of frames to approximate an exact RMF. The
double reflection method has the fourth order global
approximation error, thus it is much more accurate
than the two currently prevailing methods with the
second order approximation error—the projection
method by Klok and the rotation method by
Bloomenthal, while all these methods have nearly the
same per-frame computational cost. Furthermore, the
double reflection method is much simpler and faster
than using the standard fourth order Runge-Kutta
method to integrate the defining ODE of the RMF,
though they have the same accuracy. We also
investigate further properties and extensions of the
double reflection method, and discuss the
variational principles in design moving frames with
boundary conditions, based on RMF.},
journal =      {ACM Trans. Graph.},
month =        mar,
articleno =    {2},
numpages =     {18},
keywords =     {motion design, sweep surface, motion, differential
geometry, Curve, rotation minimizing frame}
}

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

pre: `knots` and `frames` have `num` entries.

**Call shape [`ts_bspline_compute_rmf`](../math.lm2#L38543):**

```lm2
math\spline\tinyspline\ts_bspline_compute_rmf(input_spline input_knots input_num input_has_first_normal input_frames input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1537)

Source: [tinyspline.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1922) · [tinyspline.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1998)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_e19fa71767afcd8f"></a>
## `ts_bspline_control_point_at_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose pointer to the control point at `index` is returned. |
| `index` | `size_t` | [in] Zero-based index of the control point to be returned. |
| `ctrlp` | `@@const_tsReal` | [out] Pointer to the control point of `spline` at `index.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_control_point_at_ptr ( const tsBSpline * spline , size_t index , const tsReal * * ctrlp , tsStatus * status )
```

Returns the pointer to the control point of `spline` at `index.` Note that the type of the out parameter `ctrlp` is `const` for a reason. Clients should only read the returned array. When suppressing the constness of \p ctrlp and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of \p spline. If one of the control points of a spline needs to be changed, use ::ts_bspline_set_control_points to copy the new control point to the spline.

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If `index` is out of range.

**Call shape [`ts_bspline_control_point_at_ptr`](../math.lm2#L38707):**

```lm2
math\spline\tinyspline\ts_bspline_control_point_at_ptr(input_spline input_index input_ctrlp input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-220)

Source: [tinyspline.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L827) · [tinyspline.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L850)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_6f87a8888e8bc9cd"></a>
## `ts_bspline_control_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose control points are read. |
| `ctrlp` | `@@tsReal` | [out] The output array. `Note`: It is the responsibility of the client to release the allocated memory after use. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_control_points ( const tsBSpline * spline , tsReal * * ctrlp , tsStatus * status )
```

Returns a deep copy of the control points of `spline.`

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_control_points`](../math.lm2#L38624):**

```lm2
math\spline\tinyspline\ts_bspline_control_points(input_spline input_ctrlp input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-208)

Source: [tinyspline.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L807) · [tinyspline.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L823)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_84de9b6415bcccab"></a>
## `ts_bspline_control_points_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose pointer to the control point array is returned. |

**LMX result type:** `@const_tsReal`.

```c
const tsReal TINYSPLINE_API * ts_bspline_control_points_ptr ( const tsBSpline * spline )
```

Returns the pointer to the control point array of `spline.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `spline.` If the control points of a spline need to be changed, use ::ts_bspline_control_points to obtain a copy of the control point array and ::ts_bspline_set_control_points to copy the changed values back to the spline.

**Result:** Pointer to the control point array of `spline.`

**Call shape [`ts_bspline_control_points_ptr`](../math.lm2#L39534):**

```lm2
math\spline\tinyspline\ts_bspline_control_points_ptr(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-202)

Source: [tinyspline.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L789) · [tinyspline.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L805)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0eae1124a01e6d90"></a>
## `ts_bspline_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_tsBSpline` | [in] The spline to be deep copied. |
| `dest` | `@tsBSpline` | [out] The output spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_copy ( const tsBSpline * src , tsBSpline * dest , tsStatus * status )
```

Creates a deep copy of `src` and stores the copied data in `dest.` `src` and `dest` can be the same instance.

Note: Unlike `memcpy` and `memmove`, the first parameter is the source
and the second parameter is the destination.

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_copy`](../math.lm2#L38673):**

```lm2
math\spline\tinyspline\ts_bspline_copy(input_src input_dest input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-544)

Source: [tinyspline.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1179) · [tinyspline.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1198)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b9568333041150bd"></a>
## `ts_bspline_degree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose degree is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_degree ( const tsBSpline * spline )
```

Returns the degree of `spline.`

**Result:** The degree of `spline.`

**Call shape [`ts_bspline_degree`](../math.lm2#L39554):**

```lm2
math\spline\tinyspline\ts_bspline_degree(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-165)

Source: [tinyspline.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L720) · [tinyspline.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L729)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_cc7b674cff9a5f6d"></a>
## `ts_bspline_derive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to be derived. |
| `n` | `size_t` | [in] Number of derivations. |
| `epsilon` | `tsReal` | [in] The maximum distance of discontinuous points. If negative, discontinuity is ignored and the derivative is computed based on the first result of the corresponding ::tsDeBoorNet. |
| `deriv` | `@tsBSpline` | [out] The derivative of `spline.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_derive ( const tsBSpline * spline , size_t n , tsReal epsilon , tsBSpline * deriv , tsStatus * status )
```

Returns the `n`'th derivative of `spline` as ::tsBSpline instance. The derivative of a spline `s` of degree `d` (`d` > 0) with `m` control points and `n` knots is another spline `s`' of degree `d`-1 with `m`-1 control points and `n`-2 knots, defined over `s` as:

{eqnarray*}{
s'(u) &=& \sum_{i=0}^{n-1} N_{i+1,p-1}(u)    *
(P_{i+1} - P_{i}) *
p / (u_{i+p+1}-u_{i+1}) \\
&=& \sum_{i=1}^{n} N_{i,p-1}(u)      *
(P_{i} - P_{i-1}) *
p / (u_{i+p}-u_{i})
}

If `s` has a clamped knot vector, it can be shown that:

{eqnarray*}{
s'(u) &=& \sum_{i=0}^{n-1} N_{i,p-1}(u)      *
(P_{i+1} - P_{i}) *
p / (u_{i+p+1}-u_{i+1})
}

where the multiplicity of the first and the last knot value `u` is `p`
rather than `p`+1. The derivative of a point (degree 0) is another point
with coordinate 0. For more details, see:

http://www.cs.mtu.edu/~shene/COURSES/cs3621/NOTES/spline/B-spline/bspline-derv.html

If `spline` != `deriv`, the internal state of `spline` is not modified,
that is, `deriv` is a new, independent ::tsBSpline instance.

**Result:** TS_SUCCESS
On success.
TS_UNDERIVABLE
If `spline` is discontinuous at an internal knot and the distance
between the corresponding points is greater than `epsilon.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_derive`](../math.lm2#L38832):**

```lm2
math\spline\tinyspline\ts_bspline_derive(input_spline input_n input_epsilon input_deriv input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1988)

Source: [tinyspline.h:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2175) · [tinyspline.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2228)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8404a984ba4244d3"></a>
## `ts_bspline_dimension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose dimension is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_dimension ( const tsBSpline * spline )
```

Returns the dimensionality of `spline`, that is, the number of components of its control points (::ts_bspline_control_points). One-dimensional splines are possible, albeit their benefit might be questionable.

**Result:** The dimension of `spline` (>= 1).

**Call shape [`ts_bspline_dimension`](../math.lm2#L39562):**

```lm2
math\spline\tinyspline\ts_bspline_dimension(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-177)

Source: [tinyspline.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L742) · [tinyspline.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L753)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_72e6f7af0c67fd49"></a>
## `ts_bspline_domain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to query. |
| `min` | `@tsReal` | [out] The lower bound of the domain of `spline.` |
| `max` | `@tsReal` | [out] The upper bound of the domain of `spline.` |

```c
void TINYSPLINE_API ts_bspline_domain ( const tsBSpline * spline , tsReal * min , tsReal * max )
```

Returns the domain of `spline.`

**Native result:** `void`.

**Call shape [`ts_bspline_domain`](../math.lm2#L38687):**

```lm2
math\spline\tinyspline\ts_bspline_domain(input_spline input_min input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1482)

Source: [tinyspline.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1883) · [tinyspline.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1894)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d523bff22a06794d"></a>
## `ts_bspline_elevate_degree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to be elevated. |
| `amount` | `size_t` | [in] How often to elevate the degree of `spline.` |
| `epsilon` | `tsReal` | [in] In order to elevate the degree of a spline, it must be decomposed into a sequence of bezier curves (see ::ts_bspline_to_beziers). After degree elevation, the split points of the bezier curves are merged again. This parameter is used to distinguish between the split points of the decomposition process and discontinuity points that should be retained. A viable default value is ::TS_POINT_EPSILON. If negative, the resulting spline, `elevated`, forms a sequence of bezier curves. |
| `elevated` | `@tsBSpline` | [out] The elevated spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_elevate_degree ( const tsBSpline * spline , size_t amount , tsReal epsilon , tsBSpline * elevated , tsStatus * status )
```

Elevates the degree of `spline` by `amount` and stores the result in elevated. If `spline` != `elevated`, the internal state of `spline` is not modified, that is, `elevated` is a new, independent ::tsBSpline instance.

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_elevate_degree`](../math.lm2#L38809):**

```lm2
math\spline\tinyspline\ts_bspline_elevate_degree(input_spline input_amount input_epsilon input_elevated input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:2377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2377)

Source: [tinyspline.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2390) · [tinyspline.h:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2418)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_3187c083f3c9565d"></a>
## `ts_bspline_equidistant_knot_seq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to query. |
| `num` | `size_t` | [in] Number of knots in `knots.` |
| `knots` | `@tsReal` | [out] Stores the generated knot sequence. |
| `num_samples` | `size_t` | [in] Number of knots to be sampled for the 'reparametrization by arc length'. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_equidistant_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots , size_t num_samples , tsStatus * status )
```

Short-cut function for ::ts_chord_lengths_equidistant_knot_seq. The ordering of the parameters (in particular, `num_samples` after `knots`) is aligned to ::ts_bspline_uniform_knot_seq so that it is easier for users to replace one call with the other.

200 yields a quite precise mapping (subpixel accuracy). For very,
very high precision requirements, `500` should be sufficient. If `0`,
the default value `200` is used as fallback.

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_equidistant_knot_seq`](../math.lm2#L38784):**

```lm2
math\spline\tinyspline\ts_bspline_equidistant_knot_seq(input_spline input_num input_knots input_num_samples input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1896)

Source: [tinyspline.h:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2094) · [tinyspline.h:2119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2119)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_37afc99e7f92c7fc"></a>
## `ts_bspline_eval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to evaluate. |
| `knot` | `tsReal` | [in] The knot to evaluate `spline` at. |
| `net` | `@tsDeBoorNet` | [out] Stores the evaluation result. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_eval ( const tsBSpline * spline , tsReal knot , tsDeBoorNet * net , tsStatus * status )
```

Evaluates `spline` at `knot` and stores the result (see ::tsDeBoorNet) in net.

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at `knot.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_eval`](../math.lm2#L38913):**

```lm2
math\spline\tinyspline\ts_bspline_eval(input_spline input_knot input_net input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1338)

Source: [tinyspline.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1721) · [tinyspline.h:1741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1741)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_a0ea985dde9d99b2"></a>
## `ts_bspline_eval_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to evaluate. |
| `knots` | `@const_tsReal` | [in] The knot values to evaluate. |
| `num` | `size_t` | [in] The number of knots in `us.` |
| `points` | `@@tsReal` | [out] The output parameter. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_eval_all ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * * points , tsStatus * status )
```

Evaluates `spline` at each knot in `knots` and stores the evaluated points (see ::ts_deboornet_result) in `points.` If `knots` contains one or more knots where `spline` is discontinuous at, only the first point of the corresponding evaluation result is taken. After calling this function \p points contains exactly \code num * ts_bspline_dimension(spline) \endcode values.

This function is in particular useful in cases where a multitude of knots
need to be evaluated, because only a single instance of ::tsDeBoorNet is
created and reused for all evaluation tasks (therefore the memory footprint
is reduced to a minimum).

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at one of the knot values in `us.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_eval_all`](../math.lm2#L38566):**

```lm2
math\spline\tinyspline\ts_bspline_eval_all(input_spline input_knots input_num input_points input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1356)

Source: [tinyspline.h:1746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1746) · [tinyspline.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1777)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8657027055ba7ff5"></a>
## `ts_bspline_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline to be released. |

```c
void TINYSPLINE_API ts_bspline_free ( tsBSpline * spline )
```

Releases the data of `spline.` After calling this function, the data of \p spline points to NULL.

**Native result:** `void`.

**Call shape [`ts_bspline_free`](../math.lm2#L39729):**

```lm2
math\spline\tinyspline\ts_bspline_free(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-568)

Source: [tinyspline.h:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1217) · [tinyspline.h:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1225)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f4652f5971a4ed11"></a>
## `ts_bspline_init`

### Arguments

No arguments.

**LMX result type:** `tsBSpline`.

```c
tsBSpline TINYSPLINE_API ts_bspline_init ( void )
```

Creates a new spline whose data points to NULL.

**Result:** A new spline whose data points to NULL.

**Call shape [`ts_bspline_init`](../math.lm2#L39509):**

```lm2
math\spline\tinyspline\ts_bspline_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tinyspline.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-401)

Source: [tinyspline.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1089) · [tinyspline.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1096)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0e97972d6b897f17"></a>
## `ts_bspline_insert_knot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline into which `knot` is inserted `num` times. |
| `knot` | `tsReal` | [in] The knot to be inserted. |
| `num` | `size_t` | [in] Number of insertions. |
| `result` | `@tsBSpline` | [out] The output spline. |
| `k` | `@size_t` | [out] Stores the last index of `knot` in `result.` |
| `status` | `@tsStatus` | The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_insert_knot ( const tsBSpline * spline , tsReal knot , size_t num , tsBSpline * result , size_t * k , tsStatus * status )
```

Inserts `knot` `num` times into the knot vector of `spline.` The operation fails if `result` would have an invalid knot vector (i.e., multiplicity(knot) > order(result)). If `spline` != `result`, the internal state of `spline` is not modified, that is, `result` is a new, independent ::tsBSpline instance.

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `knot` is not within the domain of `spline.`
TS_MULTIPLICITY
If the multiplicity of `knot` in `spline` plus `num` is greater than
the order of `spline.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_insert_knot`](../math.lm2#L38939):**

```lm2
math\spline\tinyspline\ts_bspline_insert_knot(input_spline input_knot input_num input_result input_k input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:2211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2211)

Source: [tinyspline.h:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2234) · [tinyspline.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2264)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_894237e6d03e2d01"></a>
## `ts_bspline_interpolate_catmull_rom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `points` | `@const_tsReal` | [in] The points to be interpolated. |
| `num_points` | `size_t` | [in] The number of points in `points.` If `1`, a cubic point (i.e., a spline with four times the same control point) is created. |
| `dimension` | `size_t` | [in] The dimensionality of the points. |
| `alpha` | `tsReal` | [in] Knot parameterization: 0 => uniform, 0.5 => centripetal, 1 => chordal. The input value is clamped to the domain [0, 1]. |
| `first` | `@const_tsReal` | [in] The first control point of the catmull-rom sequence. If NULL, an appropriate point is generated based on the first two points in |
| `last` | `@const_tsReal` | [in] The last control point of the catmull-rom sequence. If NULL, an appropriate point is generated based on the last two points in |
| `epsilon` | `tsReal` | [in] The maximum distance between points with "same" coordinates. That is, if the distance between neighboring points is less than or equal to |
| `spline` | `@tsBSpline` | [out] The interpolated spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_interpolate_catmull_rom ( const tsReal * points , size_t num_points , size_t dimension , tsReal alpha , const tsReal * first , const tsReal * last , tsReal epsilon , tsBSpline * spline , tsStatus * status )
```

Interpolates a piecewise cubic spline by translating the given catmull-rom control points into a sequence of bezier curves. In order to avoid division by zero, successive control points with distance less than or equal to \p epsilon are filtered out. If the resultant sequence contains only a single point, a cubic point (i.e., a spline with four times the same control point) is created. Optionally, the first and last control point can be specified (see `first` and `last`).

points. If the distance between `first` and the first control point
in `points` is less than or equals to `epsilon`, `first` is treated
as NULL. This is necessary to avoid division by zero.
points. If the distance between `last` and the last control point
in `points` is less than or equals to `epsilon`, `last` is treated
as NULL. This is necessary to avoid division by zero.
epsilon, they are considered equal. For the sake of fail-safeness,
the sign is removed with fabs. It is advisable to pass a value greater
than zero, however, it is not necessary.

**Result:** TS_SUCCESS
On success.
TS_DIM_ZERO
If `dimension` is 0.
TS_NUM_POINTS
If `num_points` is 0.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_interpolate_catmull_rom`](../math.lm2#L39290):**

```lm2
math\spline\tinyspline\ts_bspline_interpolate_catmull_rom(input_points input_num_points input_dimension input_alpha input_first input_last input_epsilon input_spline input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1036)

Source: [tinyspline.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1651) · [tinyspline.h:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1702)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_22bf8697fa005b0a"></a>
## `ts_bspline_interpolate_cubic_natural`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `points` | `@const_tsReal` | [in] The points to be interpolated. |
| `num_points` | `size_t` | [in] The number of points in `points.` If `1`, a cubic point (i.e., a spline with four times the same control point) is created. |
| `dimension` | `size_t` | [in] The dimensionality of the points. |
| `spline` | `@tsBSpline` | [out] The interpolated spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_interpolate_cubic_natural ( const tsReal * points , size_t num_points , size_t dimension , tsBSpline * spline , tsStatus * status )
```

Interpolates a cubic spline with natural end conditions. For more details see:

https://en.wikipedia.org/wiki/Tridiagonal_matrix_algorithm
http://www.math.ucla.edu/~baker/149.1.02w/handouts/dd_splines.pdf
http://www.bakoma-tex.com/doc/generic/pst-bspline/pst-bspline-doc.pdf

The interpolated spline is a sequence of bezier curves connecting each point
in `points.` Each bezier curve is of degree `3` with dimensionality \p
dimension. The total number of control points is:

min(1, `num_points` - 1) * 4

Note: `num_points` is the number of points in `points` and not the length
of `points.` For instance, the following point vector has
num_points = 4 and `dimension` = 2:

[x0, y0, x1, y1, x2, y2, x3, y3]

**Result:** TS_SUCCESS
On success.
TS_DIM_ZERO
If `dimension` is 0.
TS_NUM_POINTS
If `num_points` is 0.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_interpolate_cubic_natural`](../math.lm2#L39253):**

```lm2
math\spline\tinyspline\ts_bspline_interpolate_cubic_natural(input_points input_num_points input_dimension input_spline input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-946)

Source: [tinyspline.h:1604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1604) · [tinyspline.h:1645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1645)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_a4d026b7b3872551"></a>
## `ts_bspline_is_closed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to query. |
| `epsilon` | `tsReal` | [in] The maximum distance. |
| `closed` | `@int` | [out] The output parameter. 1 if true, 0 otherwise. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_is_closed ( const tsBSpline * spline , tsReal epsilon , int * closed , tsStatus * status )
```

Checks whether the distance of the endpoints of `spline` is less than or equal to `epsilon` for the first 'ts_bspline_degree - 1' derivatives (starting with the zeroth derivative).

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_is_closed`](../math.lm2#L38851):**

```lm2
math\spline\tinyspline\ts_bspline_is_closed(input_spline input_epsilon input_closed input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1493)

Source: [tinyspline.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1898) · [tinyspline.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1917)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5170e724aa0e6df2"></a>
## `ts_bspline_knot_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose knot is read at `index.` |
| `index` | `size_t` | [in] Zero-based index of the knot to be read. |
| `knot` | `@tsReal` | [out] The output value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_knot_at ( const tsBSpline * spline , size_t index , tsReal * knot , tsStatus * status )
```

Returns the knot of `spline` at `index.`

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If `index` is out of range.

**Call shape [`ts_bspline_knot_at`](../math.lm2#L38762):**

```lm2
math\spline\tinyspline\ts_bspline_knot_at(input_spline input_index input_knot input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-294)

Source: [tinyspline.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L960) · [tinyspline.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L977)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_522631c370b9ea3e"></a>
## `ts_bspline_knots`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose knots are read. |
| `knots` | `@@tsReal` | [out] The output array. `Note`: It is the responsibility of the client to release the allocated memory after use. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_knots ( const tsBSpline * spline , tsReal * * knots , tsStatus * status )
```

Returns a deep copy of the knots of `spline.`

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_knots`](../math.lm2#L38640):**

```lm2
math\spline\tinyspline\ts_bspline_knots(input_spline input_knots input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-282)

Source: [tinyspline.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L940) · [tinyspline.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L956)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d4dc7982c5ac9af7"></a>
## `ts_bspline_knots_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose pointer to the knot vector is returned. |

**LMX result type:** `@const_tsReal`.

```c
const tsReal TINYSPLINE_API * ts_bspline_knots_ptr ( const tsBSpline * spline )
```

Returns the pointer to the knot vector of `spline.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `spline.` If the knot vector of a spline needs to be changed, use ::ts_bspline_knots to obtain a copy of the knot vector and ::ts_bspline_set_knots to copy the changed values back to the spline.

**Result:** Pointer to the knot vector of `spline.`

**Call shape [`ts_bspline_knots_ptr`](../math.lm2#L39543):**

```lm2
math\spline\tinyspline\ts_bspline_knots_ptr(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-276)

Source: [tinyspline.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L922) · [tinyspline.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L938)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_e52f4f9af1a708ed"></a>
## `ts_bspline_len_control_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose length of the control point array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_len_control_points ( const tsBSpline * spline )
```

Returns the length of the control point array of `spline.`

**Result:** The length of the control point array of `spline.`

**Call shape [`ts_bspline_len_control_points`](../math.lm2#L39569):**

```lm2
math\spline\tinyspline\ts_bspline_len_control_points(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-183)

Source: [tinyspline.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L755) · [tinyspline.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L764)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d30a210085c3ff5b"></a>
## `ts_bspline_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | [in] Path of the JSON file to be loaded. |
| `spline` | `@tsBSpline` | [out] The output spline. |
| `status` | `@tsStatus` | [ou] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_load ( const char * path , tsBSpline * spline , tsStatus * status )
```

Loads `spline` from a JSON ASCII file.

**Result:** TS_SUCCESS
On success.
TS_IO_ERROR
If `path` does not exist.
TS_PARSE_ERROR
If an error occurred while parsing the contents of `path.`
TS_DIM_ZERO
If the dimension is `0.`
TS_LCTRLP_DIM_MISMATCH
If the length of the control point array modulo dimension is not `0.`
TS_DEG_GE_NCTRLP
If the degree is greater or equals to the number of control points.
TS_NUM_KNOTS
If the number of knots does not match to the number of control points
plus the degree of the spline.
TS_KNOTS_DECR
If the knot vector is decreasing.
TS_MULTIPLICITY
If there is a knot with multiplicity greater than order.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_load`](../math.lm2#L38445):**

```lm2
math\spline\tinyspline\ts_bspline_load(input_path input_spline input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3112)

Source: [tinyspline.h:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2597) · [tinyspline.h:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2629)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_1c956098b7f6f2cd"></a>
## `ts_bspline_morph`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `@const_tsBSpline` | [in] Origin spline. |
| `target` | `@const_tsBSpline` | [in] Target spline. |
| `t` | `tsReal` | [in] The time parameter. If 0, `out` becomes `origin.` If 1, `out` becomes |
| `epsilon` | `tsReal` | [in] If `origin` and `target` must be aligned, this parameter is passed ::ts_bspline_elevate_degree to check whether two control points, `p1` and `p2`, are "equal", that is, the distance between `p1` and `p2` is less than or equal to `epsilon.` A viable default value is ::TS_POINT_EPSILON. |
| `out` | `@tsBSpline` | [out] The resulting spline. |
| `status` | `@tsStatus` | Optional status record receiving an error code and explanatory message for the spline morph operation. † |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_morph ( const tsBSpline * origin , const tsBSpline * target , tsReal t , tsReal epsilon , tsBSpline * out , tsStatus * status )
```

Interpolates between `origin` and `target` with respect to the time parameter `t` (domain: [0, 1]; clamped if necessary). The resulting spline is stored in `out.` Because it is to be expected that this function is called several times in a row (e.g., to have a smooth transition from one spline to another), memory for `out` is allocated only if it points to NULL or if it has to be enlarged to store the result of the interpolation (which can only happen if `origin` or `target`---or both---have been changed since the last call). This way, this function can be used as follows:

tsReal t;
tsBSpline origin = ...
tsBSpline target = ...
tsBSpline morph = ts_bspline_init();
for (t = (tsReal) 0.0; t <= (tsReal) 1.0; t += (tsReal) 0.001)
ts_bspline_morph(&origin, &target, t, ..., &morph, ...);
ts_bspline_free(&morph);

It should be noted that this function, if necessary, aligns `origin` and \p
target using ::ts_bspline_align. In order to avoid the overhead of spline
alignment, `origin` and `target` should be aligned in advance.

target. Note that the value passed is clamped to the domain [0, 1].

**Result:** [out] TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_morph`](../math.lm2#L38517):**

```lm2
math\spline\tinyspline\ts_bspline_morph(input_origin input_target input_t input_epsilon input_out input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:2730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2730)

Source: [tinyspline.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2461) · [tinyspline.h:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2504)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_503dc6452e631239"></a>
## `ts_bspline_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@tsBSpline` | [in, out] The spline whose data is moved to `dest.` |
| `dest` | `@tsBSpline` | [out] The spline that receives the data of `src.` |

```c
void TINYSPLINE_API ts_bspline_move ( tsBSpline * src , tsBSpline * dest )
```

Moves the ownership of the data of `src` to `dest.` After calling this function, the data of `src` points to NULL. Does not release the data of \p dest. `src` and `dest` can be the same instance (in this case, the data of src remains).

**Native result:** `void`.

**Call shape [`ts_bspline_move`](../math.lm2#L39742):**

```lm2
math\spline\tinyspline\ts_bspline_move(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-559)

Source: [tinyspline.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1202) · [tinyspline.h:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1214)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_9764fc9f72f28155"></a>
## `ts_bspline_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_control_points` | `size_t` | [in] The number of control points of `spline.` |
| `dimension` | `size_t` | [in] The dimension of the control points of `spline.` |
| `degree` | `size_t` | [in] The degree of `spline.` |
| `type` | `tsBSplineType` | [in] How to setup the knot vector of `spline.` |
| `spline` | `@tsBSpline` | [out] The output spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_new ( size_t num_control_points , size_t dimension , size_t degree , tsBSplineType type , tsBSpline * spline , tsStatus * status )
```

Creates a new spline and stores the result in `spline.`

**Result:** TS_SUCCESS
On success.
TS_DIM_ZERO
If `dimension` is `0.`
TS_DEG_GE_NCTRLP
If `degree` >= `num_control_points.`
TS_NUM_KNOTS
If `type` is ::TS_BEZIERS and
(`num_control_points` % `degree` + 1) != 0.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_new`](../math.lm2#L39498):**

```lm2
math\spline\tinyspline\ts_bspline_new(input_num_control_points input_dimension input_degree input_type input_spline input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-459)

Source: [tinyspline.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1098) · [tinyspline.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1126)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_24c2519de7526684"></a>
## `ts_bspline_new_with_control_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_control_points` | `size_t` | [in] The number of control points of `spline.` |
| `dimension` | `size_t` | [in] The dimension of the control points of `spline.` |
| `degree` | `size_t` | [in] The degree of `spline.` |
| `type` | `tsBSplineType` | [in] How to setup the knot vector of `spline.` |
| `spline` | `@tsBSpline` | [out] The output spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |
| `first` | `double` | [in] The first component of the first control point. |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_new_with_control_points ( size_t num_control_points , size_t dimension , size_t degree , tsBSplineType type , tsBSpline * spline , tsStatus * status , double first , ... )
```

Creates a new spline with given control points (varargs) and stores the result in `spline.` As all splines have at least one control point (with minimum dimensionality one), the first component of the first control point has a named parameter. Note that, by design of varargs in C, the last named parameter must not be float. Thus, `first` is of type double instead of ::tsReal.

[in] ...
The remaining components (control points).

**Result:** TS_SUCCESS
On success.
TS_DIM_ZERO
If `dimension` is `0.`
TS_DEG_GE_NCTRLP
If `degree` >= `num_control_points.`
TS_NUM_KNOTS
If `type` is ::TS_BEZIERS and
(`num_control_points` % `degree` + 1) != 0.
TS_MALLOC
If allocating memory failed.

**Call form `ts_bspline_new_with_control_points`:** variadic arguments require a finite typed specialization

**C implementation:** [tinyspline.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-511)

Source: [tinyspline.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1133) · [tinyspline.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1170)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7b197ea5261c1951"></a>
## `ts_bspline_num_control_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose number of control points is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_num_control_points ( const tsBSpline * spline )
```

Returns the number of control points of `spline.`

**Result:** The number of control points of `spline.`

**Call shape [`ts_bspline_num_control_points`](../math.lm2#L39576):**

```lm2
math\spline\tinyspline\ts_bspline_num_control_points(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-190)

Source: [tinyspline.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L766) · [tinyspline.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L775)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0e7bd610b395c7f5"></a>
## `ts_bspline_num_knots`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose number of knots is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_num_knots ( const tsBSpline * spline )
```

Returns the number of knots of `spline.`

**Result:** The number of knots of `spline.`

**Call shape [`ts_bspline_num_knots`](../math.lm2#L39583):**

```lm2
math\spline\tinyspline\ts_bspline_num_knots(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-264)

Source: [tinyspline.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L899) · [tinyspline.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L908)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_69578d70d1f9f4d1"></a>
## `ts_bspline_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose order is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_order ( const tsBSpline * spline )
```

Returns the order (degree + 1) of `spline.`

**Result:** The order of `spline.`

**Call shape [`ts_bspline_order`](../math.lm2#L39590):**

```lm2
math\spline\tinyspline\ts_bspline_order(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-171)

Source: [tinyspline.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L731) · [tinyspline.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L740)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c87a34de1164300d"></a>
## `ts_bspline_parse_json`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const_char_ptr` | [in] The JSON string to be parsed. |
| `spline` | `@tsBSpline` | [out] The output spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_parse_json ( const char * json , tsBSpline * spline , tsStatus * status )
```

Parses `json` and stores the result in `spline.`

**Result:** TS_SUCCESS
On success.
TS_PARSE_ERROR
If an error occurred while parsing `json.`
TS_DIM_ZERO
If the dimension is `0.`
TS_LCTRLP_DIM_MISMATCH
If the length of the control point array modulo dimension is not `0.`
TS_DEG_GE_NCTRLP
If the degree is greater or equals to the number of control points.
TS_NUM_KNOTS
If the number of knots does not match to the number of control points
plus the degree of the spline.
TS_KNOTS_DECR
If the knot vector is decreasing.
TS_MULTIPLICITY
If there is a knot with multiplicity greater than order.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_parse_json`](../math.lm2#L38425):**

```lm2
math\spline\tinyspline\ts_bspline_parse_json(input_json input_spline input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3074)

Source: [tinyspline.h:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2542) · [tinyspline.h:2572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2572)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_fac91a60d66a3c93"></a>
## `ts_bspline_sample`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to be evaluate. |
| `num` | `size_t` | [in] The number of knots to be generate. |
| `points` | `@@tsReal` | [out] The output parameter. |
| `actual_num` | `@size_t` | [out] The actual number of generated knots. Differs from `num` only if |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_sample ( const tsBSpline * spline , size_t num , tsReal * * points , size_t * actual_num , tsStatus * status )
```

Generates a sequence of `num` different knots, passes this sequence to ::ts_bspline_eval_all, and stores the resultant points in `points.` The sequence of knots is generated using ::ts_bspline_uniform_knot_seq. If \p num is 0, the default value `100` is used as fallback.

For the sake of stability regarding future changes, the actual number of
generated knots (which only differs from `num` if `num` is 0) is stored in
actual_num. If `num` is 1, the point located at the minimum of the
domain of `spline` is evaluated.

num is 0. Must not be NULL.

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_sample`](../math.lm2#L38729):**

```lm2
math\spline\tinyspline\ts_bspline_sample(input_spline input_num input_points input_actual_num input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1393)

Source: [tinyspline.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1783) · [tinyspline.h:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1811)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_204054b3e0e0b02f"></a>
## `ts_bspline_save`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to be saved. |
| `path` | `const_char_ptr` | [in] Path of the JSON file. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_save ( const tsBSpline * spline , const char * path , tsStatus * status )
```

Saves `spline` as JSON ASCII file.

**Result:** TS_SUCCESS
On success.
TS_IO_ERROR
If an error occurred while saving `spline.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_save`](../math.lm2#L38462):**

```lm2
math\spline\tinyspline\ts_bspline_save(input_spline input_path input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3096)

Source: [tinyspline.h:2576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2576) · [tinyspline.h:2593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2593)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_82a94117953eb0b9"></a>
## `ts_bspline_set_control_point_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline whose control point is set at `index.` |
| `index` | `size_t` | [in] Zero-based index of the control point to be set. |
| `ctrlp` | `@const_tsReal` | [in] The value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_control_point_at ( tsBSpline * spline , size_t index , const tsReal * ctrlp , tsStatus * status )
```

Sets the control point of `spline` at `index.` Creates a deep copy of ctrlp.

ctrlp has length ::ts_bspline_dimension.

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If `index` is out of range.

pre:

**Call shape [`ts_bspline_set_control_point_at`](../math.lm2#L39356):**

```lm2
math\spline\tinyspline\ts_bspline_set_control_point_at(input_spline input_index input_ctrlp input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-247)

Source: [tinyspline.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L874) · [tinyspline.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L894)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_6940683127885d1b"></a>
## `ts_bspline_set_control_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline whose control points are set. |
| `ctrlp` | `@const_tsReal` | [in] The value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_control_points ( tsBSpline * spline , const tsReal * ctrlp , tsStatus * status )
```

Sets the control points of `spline.` Creates a deep copy of `ctrlp.`

ctrlp has length ::ts_bspline_len_control_points.

**Result:** TS_SUCCESS
On success.

pre:

**Call shape [`ts_bspline_set_control_points`](../math.lm2#L39322):**

```lm2
math\spline\tinyspline\ts_bspline_set_control_points(input_spline input_ctrlp input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-237)

Source: [tinyspline.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L855) · [tinyspline.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L870)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_af9820033ee8c061"></a>
## `ts_bspline_set_knot_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [in] The spline whose knot is set at `index.` |
| `index` | `size_t` | [in] Zero-based index of the knot to be set. |
| `knot` | `tsReal` | [in] The value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_knot_at ( tsBSpline * spline , size_t index , tsReal knot , tsStatus * status )
```

Sets the knot of `spline` at `index.`

knot with multiplicity greater than the order of `spline.`

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If `index` is out of range.
TS_KNOTS_DECR
If setting the knot at `index` results in a decreasing knot vector.
TS_MULTIPLICITY
If setting the knot at `index` results in a knot vector containing

**Call shape [`ts_bspline_set_knot_at`](../math.lm2#L39376):**

```lm2
math\spline\tinyspline\ts_bspline_set_knot_at(input_spline input_index input_knot input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-368)

Source: [tinyspline.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1039) · [tinyspline.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1061)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8c03d25cc10c2567"></a>
## `ts_bspline_set_knots`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline whose knots are set. |
| `knots` | `@const_tsReal` | [in] The value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_knots ( tsBSpline * spline , const tsReal * knots , tsStatus * status )
```

Sets the knots of `spline.` Creates a deep copy of `knots.`

knots has length ::ts_bspline_num_knots.

**Result:** TS_SUCCESS
On success.
TS_KNOTS_DECR
If the knot vector is decreasing.
TS_MULTIPLICITY
If there is a knot with multiplicity > order

pre:

**Call shape [`ts_bspline_set_knots`](../math.lm2#L39338):**

```lm2
math\spline\tinyspline\ts_bspline_set_knots(input_spline input_knots input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-303)

Source: [tinyspline.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L982) · [tinyspline.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1001)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d76819be90614b1f"></a>
## `ts_bspline_set_knots_varargs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline whose knots are set. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |
| `knot0` | `tsReal` | [in] The first knot. |
| `knot1` | `double` | [in] the second knot. |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_knots_varargs ( tsBSpline * spline , tsStatus * status , tsReal knot0 , double knot1 , ... )
```

Sets the knots of `spline` supplied as varargs. As all splines have at least two knots, the first two knots have a named parameter. Note that, by design of varargs in C, the last named parameter must not be float. Thus, knot1 is of type double instead of ::tsReal.

[in] ...
The remaining knots.

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.
TS_KNOTS_DECR
If the knot vector is decreasing.
TS_MULTIPLICITY
If there is a knot with multiplicity > order

pre:
::ts_bspline_num_knots knots are supplied as varargs.

**Call form `ts_bspline_set_knots_varargs`:** variadic arguments require a finite typed specialization

**C implementation:** [tinyspline.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-338)

Source: [tinyspline.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1005) · [tinyspline.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1033)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7a6f044689f7e607"></a>
## `ts_bspline_sof_control_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose size of the control point array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_sof_control_points ( const tsBSpline * spline )
```

Returns the size of the control point array of `spline.` This function may be useful when copying control points using `memcpy` or `memmove.`

**Result:** The size of the control point array of `spline.`

**Call shape [`ts_bspline_sof_control_points`](../math.lm2#L39598):**

```lm2
math\spline\tinyspline\ts_bspline_sof_control_points(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-196)

Source: [tinyspline.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L777) · [tinyspline.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L787)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0c096a11049bf1f0"></a>
## `ts_bspline_sof_knots`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline whose size of the knot array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_sof_knots ( const tsBSpline * spline )
```

Returns the size of the knot array of `spline.` This function may be useful when copying knots using `memcpy` or `memmove.`

**Result:** TS_SUCCESS
The size of the knot array of `spline.`

**Call shape [`ts_bspline_sof_knots`](../math.lm2#L39606):**

```lm2
math\spline\tinyspline\ts_bspline_sof_knots(input_spline)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-270)

Source: [tinyspline.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L910) · [tinyspline.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L920)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_01f096ef287d5061"></a>
## `ts_bspline_split`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to be split. |
| `knot` | `tsReal` | [in] The split point (knot). |
| `split` | `@tsBSpline` | [out] The split spline. |
| `k` | `@size_t` | [out] Stores the last index of `knot` in `split.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_split ( const tsBSpline * spline , tsReal knot , tsBSpline * split , size_t * k , tsStatus * status )
```

Splits `spline` at `knot.` That is, `knot` is inserted into `spline` \c n times such that the multiplicity of `knot` is equal the spline's order. If `spline` != `split`, the internal state of `spline` is not modified, that is, `split` is a new, independent ::tsBSpline instance.

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at `knot.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_split`](../math.lm2#L38874):**

```lm2
math\spline\tinyspline\ts_bspline_split(input_spline input_knot input_split input_k input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2239)

Source: [tinyspline.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2270) · [tinyspline.h:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2294)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_cba29c1ba89ed05a"></a>
## `ts_bspline_sub_spline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to query. |
| `knot0` | `tsReal` | [in] Lower bound of the domain of the queried sub-spline if `knot0` is less than `knot1.` Upper bound otherwise. |
| `knot1` | `tsReal` | [in] Upper bound of the domain of the queried sub-spline if `knot1` is greater than `knot0.` Lower bound otherwise. |
| `sub` | `@tsBSpline` | [out] The queried sub-spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_sub_spline ( const tsBSpline * spline , tsReal knot0 , tsReal knot1 , tsBSpline * sub , tsStatus * status )
```

Extracts a sub-spline from `spline` with respect to the given domain <tt>[knot0, knot1]</tt>. The knots `knot0` and `knot1` must lie within the domain of `spline` and must not be equal according to ::ts_knots_equal. However, `knot0` can be greater than `knot1.` In this case, the control points of the sub-spline are reversed.

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at `knot0` or `knot1.`
TS_NO_RESULT
If `knot0` and `knot1` are equal according to ::ts_knots_equal.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_sub_spline`](../math.lm2#L38996):**

```lm2
math\spline\tinyspline\ts_bspline_sub_spline(input_spline input_knot0 input_knot1 input_sub input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1743)

Source: [tinyspline.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2043) · [tinyspline.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2072)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7f3c3fef0d0b83dd"></a>
## `ts_bspline_tension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to be straightened. |
| `beta` | `tsReal` | [in] The straightening factor. The value is clamped to the domain [0, 1]. |
| `out` | `@tsBSpline` | [out] The straightened spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_tension ( const tsBSpline * spline , tsReal beta , tsBSpline * out , tsStatus * status )
```

Straightens the control points of `spline` according to `beta` (0 yields a line connecting the first and the last control point; 1 keeps the original shape). The value of `beta` is clamped to [0, 1]. If `spline` != `out`, the internal state of `spline` is not modified, that is, `out` is a new, independent ::tsBSpline instance.

This function is based on:

{10.1109/TVCG.2006.147,
author =       {Holten, Danny},
journal =      {IEEE Transactions on Visualization and Computer
Graphics},
title =        {Hierarchical Edge Bundles: Visualization of
Adjacency Relations in Hierarchical Data},
year =         {2006},
volume =       {12},
number =       {5},
pages =        {741-748},
abstract =     {A compound graph is a frequently encountered type of
data set. Relations are given between items, and a
hierarchy is defined on the items as well. We
present a new method for visualizing such compound
graphs. Our approach is based on visually bundling
the adjacency edges, i.e., non-hierarchical edges,
together. We realize this as follows. We assume that
the hierarchy is shown via a standard tree
visualization method. Next, we bend each adjacency
edge, modeled as a B-spline curve, toward the
polyline defined by the path via the inclusion edges
from one node to another. This hierarchical bundling
reduces visual clutter and also visualizes implicit
adjacency edges between parent nodes that are the
result of explicit adjacency edges between their
respective child nodes. Furthermore, hierarchical
edge bundling is a generic method which can be used
in conjunction with existing tree visualization
techniques. We illustrate our technique by providing
example visualizations and discuss the results based
on an informal evaluation provided by potential
users of such visualizations.},
keywords =     {},
doi =          {10.1109/TVCG.2006.147},
ISSN =         {1941-0506},
month =        {Sep.},
}

Holten calls it "straightening" (page 744, equation 1).

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_tension`](../math.lm2#L38894):**

```lm2
math\spline\tinyspline\ts_bspline_tension(input_spline input_beta input_out input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:2273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2273)

Source: [tinyspline.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2300) · [tinyspline.h:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2363)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_916c92613fb4dca3"></a>
## `ts_bspline_to_beziers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to be decomposed. |
| `beziers` | `@tsBSpline` | [out] The bezier decomposition of `spline.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_to_beziers ( const tsBSpline * spline , tsBSpline * beziers , tsStatus * status )
```

Decomposes `spline` into a sequence of Bezier curves by splitting it at each internal knot. If `spline` != `beziers`, the internal state of \p spline is not modified, that is, `beziers` is a new, independent ::tsBSpline instance.

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_to_beziers`](../math.lm2#L38658):**

```lm2
math\spline\tinyspline\ts_bspline_to_beziers(input_spline input_beziers input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:2306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2306)

Source: [tinyspline.h:2368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2368) · [tinyspline.h:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2386)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b989097404b3469d"></a>
## `ts_bspline_to_json`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to be serialized. |
| `json` | `@@char` | [out] The serialized JSON string. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_to_json ( const tsBSpline * spline , char * * json , tsStatus * status )
```

Serializes `spline` to a null-terminated JSON string and stores the result in `json.`

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_to_json`](../math.lm2#L38607):**

```lm2
math\spline\tinyspline\ts_bspline_to_json(input_spline input_json input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3058)

Source: [tinyspline.h:2522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2522) · [tinyspline.h:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2538)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7da49a458f204949"></a>
## `ts_bspline_uniform_knot_seq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] The spline to query. |
| `num` | `size_t` | [in] Number of knots in `knots.` |
| `knots` | `@tsReal` | [out] Stores the generated knot sequence. |

```c
void TINYSPLINE_API ts_bspline_uniform_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots )
```

Generates a sequence of `num` knots with uniform distribution. `Uniform` means that consecutive knots in `knots` have the same distance.

**Native result:** `void`.

**Call shape [`ts_bspline_uniform_knot_seq`](../math.lm2#L38744):**

```lm2
math\spline\tinyspline\ts_bspline_uniform_knot_seq(input_spline input_num input_knots)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1876)

Source: [tinyspline.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2078) · [tinyspline.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2090)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ff2f536d6bf71f54"></a>
## `ts_chord_lengths_equidistant_knot_seq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `knots` | `@const_tsReal` | [in] Knots that were passed to ::ts_bspline_chord_lengths. |
| `lengths` | `@const_tsReal` | [in] Cumulative chord lengths as computed by ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Number of values in `knots` and `lengths.` |
| `num_knot_seq` | `size_t` | [in] Number of knots in `knot_seq.` |
| `knot_seq` | `@tsReal` | [out] Stores the generated knot sequence. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_chord_lengths_equidistant_knot_seq ( const tsReal * knots , const tsReal * lengths , size_t num , size_t num_knot_seq , tsReal * knot_seq , tsStatus * status )
```

Generates a sequence of `num_knot_seq` knots with equidistant distribution. Equidistant means that the points evaluated from consecutive knots in \p knot_seq have the same distance along the spline. This is also known as 'reparametrization by arc length'.

lengths is monotonically increasing and contains only non-negative
values (distances cannot be negative).

**Result:** TS_SUCCESS
On success.
TS_NO_RESULT
If `num` is `0.`

pre:

**Call shape [`ts_chord_lengths_equidistant_knot_seq`](../math.lm2#L39154):**

```lm2
math\spline\tinyspline\ts_chord_lengths_equidistant_knot_seq(input_knots input_lengths input_num input_num_knot_seq input_knot_seq input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3418)

Source: [tinyspline.h:3016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3016) · [tinyspline.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3043)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_41cfd8d301e8c6d3"></a>
## `ts_chord_lengths_length_to_knot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `knots` | `@const_tsReal` | [in] Knots that were passed to ::ts_bspline_chord_lengths. |
| `lengths` | `@const_tsReal` | [in] Cumulative chord lengths as computed by ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Number of values in `knots` and `lengths.` |
| `len` | `tsReal` | [in] Length to be mapped. Clamped to the domain of `lengths.` |
| `knot` | `@tsReal` | [out] A knot, such that <tt>ts_bspline_eval(..., knot ...)</tt> yields a point whose length, with respect to <tt>knots[0]</tt>, is close to \p len. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError ts_chord_lengths_length_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal len , tsReal * knot , tsStatus * status )
```

Maps `len` to a knot, `k`, such that <tt>ts_bspline_eval(..., k ...)</tt> yields a point whose length, with respect to <tt>knots[0]</tt>, is close to len. Note that `len` is clamped to the domain of `lengths.` The domain of the result, `knot`, is <tt>[knots[0], knots[num-1]]</tt>.

The precision of the mapping depends on the resolution of `knots` and \p
lengths. That is, the more chord lengths were computed, the more precise the
length-to-knot-mapping becomes. Generally, `200` chord lengths yields a
quite precise mapping (subpixel accuracy). For very, very high precision
requirements, `500` chord lengths should be sufficient.

lengths is monotonically increasing and contains only non-negative
values (distances cannot be negative).

**Result:** :TS_NO_RESULT if `num` is `0.`

TS_SUCCESS
On success.
TS_NO_RESULT
If `num` is `0.`

pre:

**Call shape [`ts_chord_lengths_length_to_knot`](../math.lm2#L39179):**

```lm2
math\spline\tinyspline\ts_chord_lengths_length_to_knot(input_knots input_lengths input_num input_len input_knot input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3336)

Source: [tinyspline.h:2935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2935) · [tinyspline.h:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2972)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_afc6e9ad862f41c0"></a>
## `ts_chord_lengths_t_to_knot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `knots` | `@const_tsReal` | [in] Knots that were passed to ::ts_bspline_chord_lengths. |
| `lengths` | `@const_tsReal` | [in] Cumulative chord lengths as computed by ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Number of values in `knots` and `lengths.` |
| `t` | `tsReal` | [in] Chord length parameter (relative proportion of the total length). Clamped to the domain [0, 1]. |
| `knot` | `@tsReal` | [out] A knot, such that <tt>ts_bspline_eval(..., knot ...)</tt> yields a point whose length, with respect to <tt>knots[0]</tt>, is close to <tt>t * lengths[num-1]<tt> |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_chord_lengths_t_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal t , tsReal * knot , tsStatus * status )
```

Same as ::ts_chord_lengths_length_to_knot, except that this function takes a chord length parameter, `t`, with domain [0, 1] (clamped), which indicates the to be evaluated relative proportion of the total length (<tt>lengths[num-1]</tt>).

lengths is monotonically increasing and contains only non-negative
values (distances cannot be negative).

**Result:** TS_SUCCESS
On success.
TS_NO_RESULT
If `num` is `0.`

pre:

**Call shape [`ts_chord_lengths_t_to_knot`](../math.lm2#L39204):**

```lm2
math\spline\tinyspline\ts_chord_lengths_t_to_knot(input_knots input_lengths input_num input_t input_knot input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3399)

Source: [tinyspline.h:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2979) · [tinyspline.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3009)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0226c6eb97a130a3"></a>
## `ts_deboornet_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_tsDeBoorNet` | [in] The net to be deep copied. |
| `dest` | `@tsDeBoorNet` | [out] The output net. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_copy ( const tsDeBoorNet * src , tsDeBoorNet * dest , tsStatus * status )
```

Creates a deep copy of `src` and stores the copied data in `dest.` `src` and `dest` can be the same instance.

Note: Unlike `memcpy` and `memmove`, the first parameter is the source
and the second parameter is the destination.

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_deboornet_copy`](../math.lm2#L39045):**

```lm2
math\spline\tinyspline\ts_deboornet_copy(input_src input_dest input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-737)

Source: [tinyspline.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1543) · [tinyspline.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1562)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4c3418ee73e68b5b"></a>
## `ts_deboornet_dimension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose dimension is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_dimension ( const tsDeBoorNet * net )
```

Returns the dimensionality of `net`, that is, the number of components of its points (::ts_deboornet_points) and result (::ts_deboornet_result). One-dimensional nets are possible, albeit their benefit might be questionable.

**Result:** The dimensionality of `net` (>= 1).

**Call shape [`ts_deboornet_dimension`](../math.lm2#L39643):**

```lm2
math\spline\tinyspline\ts_deboornet_dimension(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-606)

Source: [tinyspline.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1356) · [tinyspline.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1368)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c122e749cb3877d8"></a>
## `ts_deboornet_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@tsDeBoorNet` | [out] The net to be released. |

```c
void TINYSPLINE_API ts_deboornet_free ( tsDeBoorNet * net )
```

Releases the data of `net.` After calling this function, the data of `net` points to NULL.

**Native result:** `void`.

**Call shape [`ts_deboornet_free`](../math.lm2#L39752):**

```lm2
math\spline\tinyspline\ts_deboornet_free(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-730)

Source: [tinyspline.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1581) · [tinyspline.h:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1589)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_89c6be87f7acbfb0"></a>
## `ts_deboornet_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose index is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_index ( const tsDeBoorNet * net )
```

Returns the index of the knot of `net.`

**Result:** The index [u_k, u_k+1) with `u` being the knot of `net.`

**Call shape [`ts_deboornet_index`](../math.lm2#L39650):**

```lm2
math\spline\tinyspline\ts_deboornet_index(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-588)

Source: [tinyspline.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1321) · [tinyspline.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1330)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b573617556259361"></a>
## `ts_deboornet_init`

### Arguments

No arguments.

**LMX result type:** `tsDeBoorNet`.

```c
tsDeBoorNet TINYSPLINE_API ts_deboornet_init ( void )
```

Creates a new net whose data points to NULL.

**Result:** A new net whose data points to NULL.

**Call shape [`ts_deboornet_init`](../math.lm2#L39519):**

```lm2
math\spline\tinyspline\ts_deboornet_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tinyspline.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-693)

Source: [tinyspline.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1534) · [tinyspline.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1541)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c8ff36c353804dc7"></a>
## `ts_deboornet_knot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose knot is read. |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_deboornet_knot ( const tsDeBoorNet * net )
```

Returns the knot (sometimes also referred to as `u` or `t`) of `net.`

**Result:** The knot of `net.`

**Call shape [`ts_deboornet_knot`](../math.lm2#L39719):**

```lm2
math\spline\tinyspline\ts_deboornet_knot(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-582)

Source: [tinyspline.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1310) · [tinyspline.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1319)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_bd316808e8f29b56"></a>
## `ts_deboornet_len_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose length of the point array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_len_points ( const tsDeBoorNet * net )
```

Returns the length of the point array of `net.`

**Result:** The length of the point array of `net.`

**Call shape [`ts_deboornet_len_points`](../math.lm2#L39657):**

```lm2
math\spline\tinyspline\ts_deboornet_len_points(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-612)

Source: [tinyspline.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1370) · [tinyspline.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1379)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_82f91564951781e9"></a>
## `ts_deboornet_len_result`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose length of the result array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_len_result ( const tsDeBoorNet * net )
```

Returns the length of the result array of `net.`

**Result:** The length of the result array of `net.`

**Call shape [`ts_deboornet_len_result`](../math.lm2#L39664):**

```lm2
math\spline\tinyspline\ts_deboornet_len_result(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-649)

Source: [tinyspline.h:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1440) · [tinyspline.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1449)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b9943cd4b522823b"></a>
## `ts_deboornet_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@tsDeBoorNet` | [out] The net whose data is moved to `dest.` |
| `dest` | `@tsDeBoorNet` | [out] The net that receives the data of `src.` |

```c
void TINYSPLINE_API ts_deboornet_move ( tsDeBoorNet * src , tsDeBoorNet * dest )
```

Moves the ownership of the data of `src` to `dest.` After calling this function, the data of `src` points to NULL. Does not release the data of \p dest. `src` and `dest` can be the same instance (in this case, the data of src remains).

**Native result:** `void`.

**Call shape [`ts_deboornet_move`](../math.lm2#L39765):**

```lm2
math\spline\tinyspline\ts_deboornet_move(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-752)

Source: [tinyspline.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1566) · [tinyspline.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1578)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_327a15fa40419f0a"></a>
## `ts_deboornet_multiplicity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose multiplicity is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_multiplicity ( const tsDeBoorNet * net )
```

Returns the multiplicity of the knot of `net.`

**Result:** The multiplicity of the knot of `net.`

**Call shape [`ts_deboornet_multiplicity`](../math.lm2#L39671):**

```lm2
math\spline\tinyspline\ts_deboornet_multiplicity(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-594)

Source: [tinyspline.h:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1332) · [tinyspline.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1341)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_9dea3e64d3857fc3"></a>
## `ts_deboornet_num_insertions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose number of insertions of its knot is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_insertions ( const tsDeBoorNet * net )
```

Returns the number of insertion that were necessary to evaluate the knot of net.

**Result:** The number of insertions that were necessary to evaluate the knot of \p
net.

**Call shape [`ts_deboornet_num_insertions`](../math.lm2#L39678):**

```lm2
math\spline\tinyspline\ts_deboornet_num_insertions(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-600)

Source: [tinyspline.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1343) · [tinyspline.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1354)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_af70ee10e6bb6d9a"></a>
## `ts_deboornet_num_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose number of points is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_points ( const tsDeBoorNet * net )
```

Returns the number of points of `net.`

**Result:** The number of points of `net.`

**Call shape [`ts_deboornet_num_points`](../math.lm2#L39685):**

```lm2
math\spline\tinyspline\ts_deboornet_num_points(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-619)

Source: [tinyspline.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1381) · [tinyspline.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1390)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ae9eb1c9b5d8f34f"></a>
## `ts_deboornet_num_result`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose number of points in the result array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_result ( const tsDeBoorNet * net )
```

Returns the number of points in the result array of `net` (1 <= num_result <= 2).

**Result:** The number of points in the result array of `net.`

**Call shape [`ts_deboornet_num_result`](../math.lm2#L39692):**

```lm2
math\spline\tinyspline\ts_deboornet_num_result(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-656)

Source: [tinyspline.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1451) · [tinyspline.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1461)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_21321713ff2d87ff"></a>
## `ts_deboornet_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose points are read. |
| `points` | `@@tsReal` | [out] The output array. `Note`: It is the responsibility of the client to release the allocated memory after use. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_points ( const tsDeBoorNet * net , tsReal * * points , tsStatus * status )
```

Returns a deep copy of the points of `net.`

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_deboornet_points`](../math.lm2#L39013):**

```lm2
math\spline\tinyspline\ts_deboornet_points(input_net input_points input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-637)

Source: [tinyspline.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1420) · [tinyspline.h:1436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1436)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4ca3b621019c8fb2"></a>
## `ts_deboornet_points_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose pointer to the point array is returned. |

**LMX result type:** `@const_tsReal`.

```c
const tsReal TINYSPLINE_API * ts_deboornet_points_ptr ( const tsDeBoorNet * net )
```

Returns the pointer to the point array of `net.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `net.` To obtain a copy of the points of `net`, use ::ts_deboornet_points.

**Result:** Pointer to the point array of `net.`

**Call shape [`ts_deboornet_points_ptr`](../math.lm2#L39621):**

```lm2
math\spline\tinyspline\ts_deboornet_points_ptr(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-631)

Source: [tinyspline.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1404) · [tinyspline.h:1418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1418)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_12a3d0efd1a73671"></a>
## `ts_deboornet_result`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose result is read. |
| `result` | `@@tsReal` | [out] The output array. `Note`: It is the responsibility of the client to release the allocated memory after use. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_result ( const tsDeBoorNet * net , tsReal * * result , tsStatus * status )
```

Returns a deep copy of the result of `net.`

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_deboornet_result`](../math.lm2#L39029):**

```lm2
math\spline\tinyspline\ts_deboornet_result(input_net input_result input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-674)

Source: [tinyspline.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1491) · [tinyspline.h:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1507)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ee9a252266b30df6"></a>
## `ts_deboornet_result_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose pointer to the result array is returned. |

**LMX result type:** `@const_tsReal`.

```c
const tsReal TINYSPLINE_API * ts_deboornet_result_ptr ( const tsDeBoorNet * net )
```

Returns the pointer to the result array of `net.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `net.` To obtain a copy of the result of `net`, use ::ts_deboornet_result.

**Result:** Pointer to the result array of `net.`

**Call shape [`ts_deboornet_result_ptr`](../math.lm2#L39631):**

```lm2
math\spline\tinyspline\ts_deboornet_result_ptr(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-668)

Source: [tinyspline.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1475) · [tinyspline.h:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1489)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_1fd79a9387494c7a"></a>
## `ts_deboornet_sof_points`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose size of the point array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_sof_points ( const tsDeBoorNet * net )
```

Returns the size of the point array of `net.` This function may be useful when copying points using `memcpy` or `memmove.`

**Result:** The size of the point array of `net.`

**Call shape [`ts_deboornet_sof_points`](../math.lm2#L39700):**

```lm2
math\spline\tinyspline\ts_deboornet_sof_points(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-625)

Source: [tinyspline.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1392) · [tinyspline.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1402)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5b523ea906c4d164"></a>
## `ts_deboornet_sof_result`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] The net whose size of the result array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_sof_result ( const tsDeBoorNet * net )
```

Returns the size of the result array of `net.` This function may be useful when copying results using `memcpy` or `memmove.`

**Result:** TS_SUCCESS
The size of the result array of `net.`

**Call shape [`ts_deboornet_sof_result`](../math.lm2#L39708):**

```lm2
math\spline\tinyspline\ts_deboornet_sof_result(input_net)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-662)

Source: [tinyspline.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1463) · [tinyspline.h:1473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1473)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_11cf973f7a63348a"></a>
## `ts_distance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] First point. |
| `y` | `@const_tsReal` | [in] Second point. |
| `dim` | `size_t` | [in] Dimensionality of `x` and `y.` |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_distance ( const tsReal * x , const tsReal * y , size_t dim )
```

Returns the euclidean distance of the points `x` and `y.`

**Result:** The euclidean distance of the points `x` and `y.`

**Call shape [`ts_distance`](../math.lm2#L39096):**

```lm2
math\spline\tinyspline\ts_distance(input_x input_y input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3466)

Source: [tinyspline.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3090) · [tinyspline.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3103)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_469ec2746db6e862"></a>
## `ts_knots_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `tsReal` | [in] First knot. |
| `y` | `tsReal` | [in] Second knot. |

**LMX result type:** `int`.

```c
int TINYSPLINE_API ts_knots_equal ( tsReal x , tsReal y )
```

Returns whether the knots `x` and `y` are equal with respect to the epsilon environment ::TS_KNOT_EPSILON (i.e., their distance is <u>less</u> than ::TS_KNOT_EPSILON).

**Result:** 1
If `x` and `y` are equal.
0
If `x` and `y` are not equal.

**Call shape [`ts_knots_equal`](../math.lm2#L39840):**

```lm2
math\spline\tinyspline\ts_knots_equal(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3451)

Source: [tinyspline.h:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3057) · [tinyspline.h:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3072)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_923e11b4323d2be7"></a>
## `ts_vec2_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `tsReal` | [in] The x value. |
| `y` | `tsReal` | [in] The y value. |

```c
void TINYSPLINE_API ts_vec2_init ( tsReal * out , tsReal x , tsReal y )
```

Initializes vector `out` with `x` and `y.`

out has dimensionality `2.`

**Native result:** `void`.

pre:

**Call shape [`ts_vec2_init`](../math.lm2#L39440):**

```lm2
math\spline\tinyspline\ts_vec2_init(input_out input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3148)

Source: [tinyspline.h:2646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2646) · [tinyspline.h:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2659)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_71da2152710458bf"></a>
## `ts_vec2_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `@const_tsReal` | [in] Vector to read the values from. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |

```c
void TINYSPLINE_API ts_vec2_set ( tsReal * out , const tsReal * x , size_t dim )
```

Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `2`). If `dim` is less than \c 2, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `2`) are ignored.

out has dimensionality `2.`

**Native result:** `void`.

pre:

**Call shape [`ts_vec2_set`](../math.lm2#L39392):**

```lm2
math\spline\tinyspline\ts_vec2_set(input_out input_x input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3181)

Source: [tinyspline.h:2706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2706) · [tinyspline.h:2722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2722)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8519118d6296158d"></a>
## `ts_vec3_cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] First vector. |
| `y` | `@const_tsReal` | [in] Second vector. |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x` or `y`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec3_cross ( const tsReal * x , const tsReal * y , tsReal * out )
```

Computes the cross product (also known as vector product or directed area product) of the vectors `x` and `y.`

**Native result:** `void`.

pre: `x` and `y` have dimensionality `3.`

**Call shape [`ts_vec3_cross`](../math.lm2#L39059):**

```lm2
math\spline\tinyspline\ts_vec3_cross(input_x input_y input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3278)

Source: [tinyspline.h:2854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2854) · [tinyspline.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2868)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f378123879926c64"></a>
## `ts_vec3_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `tsReal` | [in] The x value. |
| `y` | `tsReal` | [in] The y value. |
| `z` | `tsReal` | [in] The z value. |

```c
void TINYSPLINE_API ts_vec3_init ( tsReal * out , tsReal x , tsReal y , tsReal z )
```

Initializes vector `out` with `x`, `y`, and `z.`

out has dimensionality `3.`

**Native result:** `void`.

pre:

**Call shape [`ts_vec3_init`](../math.lm2#L39456):**

```lm2
math\spline\tinyspline\ts_vec3_init(input_out input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3157)

Source: [tinyspline.h:2663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2663) · [tinyspline.h:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2678)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8a20ae5ad8133ebe"></a>
## `ts_vec3_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `@const_tsReal` | [in] Vector to read the values from. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |

```c
void TINYSPLINE_API ts_vec3_set ( tsReal * out , const tsReal * x , size_t dim )
```

Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `3`). If `dim` is less than \c 3, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `3`) are ignored.

out has dimensionality `3.`

**Native result:** `void`.

pre:

**Call shape [`ts_vec3_set`](../math.lm2#L39402):**

```lm2
math\spline\tinyspline\ts_vec3_set(input_out input_x input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3192)

Source: [tinyspline.h:2726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2726) · [tinyspline.h:2742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2742)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_dbe6ab8567f68cdb"></a>
## `ts_vec4_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `tsReal` | [in] The x value. |
| `y` | `tsReal` | [in] The y value. |
| `z` | `tsReal` | [in] The z value. |
| `w` | `tsReal` | [in] The w value. |

```c
void TINYSPLINE_API ts_vec4_init ( tsReal * out , tsReal x , tsReal y , tsReal z , tsReal w )
```

Initializes vector `out` with `x`, `y`, `z`, and `w.`

out has dimensionality `4.`

**Native result:** `void`.

pre:

**Call shape [`ts_vec4_init`](../math.lm2#L39474):**

```lm2
math\spline\tinyspline\ts_vec4_init(input_out input_x input_y input_z input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3168)

Source: [tinyspline.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2683) · [tinyspline.h:2700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2700)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5b2487291c05da22"></a>
## `ts_vec4_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `@const_tsReal` | [in] Vector to read the values from. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |

```c
void TINYSPLINE_API ts_vec4_set ( tsReal * out , const tsReal * x , size_t dim )
```

Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `4`). If `dim` is less than \c 4, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `4`) are ignored.

out has dimensionality `4.`

**Native result:** `void`.

pre:

**Call shape [`ts_vec4_set`](../math.lm2#L39412):**

```lm2
math\spline\tinyspline\ts_vec4_set(input_out input_x input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3203)

Source: [tinyspline.h:2746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2746) · [tinyspline.h:2762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2762)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b3777778aa982c37"></a>
## `ts_vec_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] First vector. |
| `y` | `@const_tsReal` | [in] Second vector. |
| `dim` | `size_t` | [in] Dimensionality of `x`, `y`, and `out.` |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x` or `y`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec_add ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )
```

Adds vector `y` to vector `x` and stores the result in vector `out.`

**Native result:** `void`.

**Call shape [`ts_vec_add`](../math.lm2#L39121):**

```lm2
math\spline\tinyspline\ts_vec_add(input_x input_y input_dim input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3214)

Source: [tinyspline.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2766) · [tinyspline.h:2780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2780)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_2cf94013f85c7b9c"></a>
## `ts_vec_angle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] First vector. |
| `y` | `@const_tsReal` | [in] Second vector. |
| `buf` | `@tsReal` | [out] A buffer in which the normalized vectors of `x` and \y are stored. If |
| `dim` | `size_t` | [in] Dimensionality of `x` and `y.` |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_angle ( const tsReal * x , const tsReal * y , tsReal * buf , size_t dim )
```

Computes the angle in degrees between the vectors `x` and `y.` The angle returned is unsigned, that is, the smaller of the two possible angles is computed. The nullable parameter `buf` servers as a buffer in case `x` or y (or both) are not normalized. If `buf` is `NULL`, it is expected that x and `y` are already normalized. If `buf` is not `NULL`, a storage twice the size of `dim` is expected in which the normalized vectors of `x` and `y` are stored.

buf is either `NULL` or has length <tt>2 * dim</tt>.
NULL, it is expected that `x` and `y` are already normalized.

**Result:** The angle between `x` and \y with <tt>0.0 <= angle <= 180.0</tt>.

pre:

**Call shape [`ts_vec_angle`](../math.lm2#L39080):**

```lm2
math\spline\tinyspline\ts_vec_angle(input_x input_y input_buf input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3253)

Source: [tinyspline.h:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2825) · [tinyspline.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2849)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ad6807bb3254aaed"></a>
## `ts_vec_dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] First vector. |
| `y` | `@const_tsReal` | [in] Second vector. |
| `dim` | `size_t` | [in] Dimensionality of `x` and `y.` |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_dot ( const tsReal * x , const tsReal * y , size_t dim )
```

Computes the dot product (also known as scalar product) of the vectors `x` and `y.`

0 if `dim` is `0.`

**Result:** The dot product of `x` and \y.

post:

**Call shape [`ts_vec_dot`](../math.lm2#L39105):**

```lm2
math\spline\tinyspline\ts_vec_dot(input_x input_y input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3241)

Source: [tinyspline.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2805) · [tinyspline.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2821)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f9d257dbf8abb87c"></a>
## `ts_vec_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] A vector. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_mag ( const tsReal * x , size_t dim )
```

Determines the length of vector `x.`

0 if `dim` is `0.`

**Native result:** `tsReal`.

post:

**Call shape [`ts_vec_mag`](../math.lm2#L39217):**

```lm2
math\spline\tinyspline\ts_vec_mag(input_x input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3307)

Source: [tinyspline.h:2891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2891) · [tinyspline.h:2902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2902)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4cf8935b54fa8dfb"></a>
## `ts_vec_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] A vector. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |
| `val` | `tsReal` | [in] Scalar value. |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec_mul ( const tsReal * x , size_t dim , tsReal val , tsReal * out )
```

Multiplies vector `x` with scalar `val` and stores the result in vector \p out.

**Native result:** `void`.

**Call shape [`ts_vec_mul`](../math.lm2#L39306):**

```lm2
math\spline\tinyspline\ts_vec_mul(input_x input_dim input_val input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3318)

Source: [tinyspline.h:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2905) · [tinyspline.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2920)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_36c6b931971c960a"></a>
## `ts_vec_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] A vector. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec_norm ( const tsReal * x , size_t dim , tsReal * out )
```

Normalizes vector `x.`

0 if the length of `x` (see ::ts_vec_mag) is less than
::TS_LENGTH_ZERO.

**Native result:** `void`.

post:

**Call shape [`ts_vec_norm`](../math.lm2#L39231):**

```lm2
math\spline\tinyspline\ts_vec_norm(input_x input_dim input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3292)

Source: [tinyspline.h:2872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2872) · [tinyspline.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2887)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_17a52aac4cc7c273"></a>
## `ts_vec_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_tsReal` | [in] First vector. |
| `y` | `@const_tsReal` | [in] Second vector. |
| `dim` | `size_t` | [in] Dimensionality of `x`, `y`, and `out.` |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x` or `y`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec_sub ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )
```

Subtracts vector `y` from vector `x` and stores the result in vector \p out.

**Native result:** `void`.

**Call shape [`ts_vec_sub`](../math.lm2#L39130):**

```lm2
math\spline\tinyspline\ts_vec_sub(input_x input_y input_dim input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinyspline.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3225)

Source: [tinyspline.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2785) · [tinyspline.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2800)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)
