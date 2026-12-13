# base:tinyspline — method reference

Pinned source version: `0.6.0`. License: MIT.

<a id="example"></a>
## LMX example · `ts_bspline_degree`

Some curve formulas require the spline order. TinySpline can report the degree of the polynomials forming the curve.

```lm2
SplineOrder:
    const: @math\spline\tinyspline\tsBSpline: spline
    return: size_t
    run:
        size_t: degree := math\spline\tinyspline\ts_bspline_degree(spline)
        return: degree + 1
```

A cubic spline has degree 3. The order is one greater, giving 4.

[`ts_bspline_degree`](#method-capi_b9568333041150bd)

## Practical examples

- [A point on a linear spline](#scenario-more_science_linear_spline_point)

## Function examples

[`ts_bspline_derive`](#worked-capi_cc7b674cff9a5f6d) · [`ts_bspline_eval`](#worked-capi_37afc99e7f92c7fc) · [`ts_bspline_num_knots`](#worked-capi_0e7bd610b395c7f5) · [`ts_bspline_order`](#worked-capi_69578d70d1f9f4d1)

[`ts_deboornet_len_points`](#worked-capi_bd316808e8f29b56) · [`ts_deboornet_len_result`](#worked-capi_82f91564951781e9) · [`ts_knots_equal`](#worked-capi_469ec2746db6e862) · [`ts_vec_dot`](#worked-capi_ad6807bb3254aaed)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_aefed93ad97c6831"></a>
## `ts_arr_fill`

Fills the given array `arr` with `val.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@tsReal` | [in] The array to be filled. |
| `num` | `size_t` | [in] Fill length. |
| `val` | `tsReal` | [in] The value to fill into `arr.` |

```c
void TINYSPLINE_API ts_arr_fill ( tsReal * arr , size_t num , tsReal val )
```

**Native result:** `void`.

**Call shape [`ts_arr_fill`](../math.lm2#L39190):**

```lm2
math\spline\tinyspline\ts_arr_fill(input_arr input_num input_val)
```

**C implementation:** [tinyspline.c:3457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3457)

Source: [tinyspline.h:3075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3075) · [LMX adapter: math.lm2:39181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39181) · [tinyspline.h:3086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3086) · [LMX adapter: math.lm2:39181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39181)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7b6db2ab32a288d0"></a>
## `ts_bspline_align`

Modifies the splines `s1` and `s2` such that they have same degree and number of control points/knots (without modifying the shape of `s1` and s2). The resulting splines are stored in `s1_out` and `s2_out.` If s1 != `s1_out`, the internal state of `s1` is not modified, that is, s1_out is a new, independent ::tsBSpline instance. The same is true for s2 and `s2_out.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: @tsBSpline` | [in] The spline which is to be aligned with `s2.` |
| `s2` | `const: @tsBSpline` | [in] The spline which is to be aligned with `s1.` |
| `epsilon` | `tsReal` | [in] Spline alignment relies on degree elevation. This parameter is used in ::ts_bspline_elevate_degree to check whether two control points, `p1` and `p2`, are "equal", that is, the distance between `p1` and `p2` is less than or equal to `epsilon.` A viable default value is ::TS_POINT_EPSILON. |
| `s1_out` | `@tsBSpline` | [out] The aligned version of `s1.` |
| `s2_out` | `@tsBSpline` | [out] The aligned version of `s2.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_align ( const tsBSpline * s1 , const tsBSpline * s2 , tsReal epsilon , tsBSpline * s1_out , tsBSpline * s2_out , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_align`](../math.lm2#L38269):**

```lm2
math\spline\tinyspline\ts_bspline_align(input_s1 input_s2 input_epsilon input_s1_out input_s2_out input_status)
```

**C implementation:** [tinyspline.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2630)

Source: [tinyspline.h:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2424) · [LMX adapter: math.lm2:38248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38248) · [tinyspline.h:2454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2454) · [LMX adapter: math.lm2:38248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38248)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_a837e2c0527b211c"></a>
## `ts_bspline_bisect`

Tries to find a point P on `spline` such that:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to evaluate |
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

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If the dimension of the control points of `spline` <= `index.`
TS_NO_RESULT
If `persnickety` is enabled (!= 0) and there is no point P satisfying
the distance condition.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_bisect`](../math.lm2#L38747):**

```lm2
math\spline\tinyspline\ts_bspline_bisect(input_spline input_value input_epsilon input_persnickety input_index input_ascending input_max_iter input_net input_status)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [tinyspline.c:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1419)

Source: [tinyspline.h:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1817) · [LMX adapter: math.lm2:38721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38721) · [tinyspline.h:1873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1873) · [LMX adapter: math.lm2:38721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38721)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c5e2a8abe1aefce7"></a>
## `ts_bspline_chord_lengths`

Computes the cumulative chord lengths of the points of the given knots. Note that the first length (i.e., <tt>lengths[0]</tt>) is always `0`, even if the minimum of the domain of `spline` is less than the first knot (i.e., <tt>knots[0]</tt>). Also, the returned lengths may be inaccurate if `spline` is discontinuous (i.e., the multiplicity of one of the interior knots is equal to the order of spline) with unequal evaluation points---in such case only the first result of the evaluation is included in the calculation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to query. |
| `knots` | `const: @tsReal` | [in] The knots to evaluate `spline` at. |
| `num` | `size_t` | [in] Number of knots in `knots.` |
| `lengths` | `@tsReal` | [out] The cumulative chord lengths. <tt>lengths[i]</tt> is the length of \p spline at knot <tt>i</tt> (<tt>knots[i]</tt>). |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_chord_lengths ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * lengths , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at one of the knots in `knots.`
TS_KNOTS_DECR
If `knots` is not monotonically increasing.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_chord_lengths`](../math.lm2#L38369):**

```lm2
math\spline\tinyspline\ts_bspline_chord_lengths(input_spline input_knots input_num input_lengths input_status)
```

<details>
<summary>Details from the library documentation</summary>

pre: `knots` and `lengths` have length `num.`

</details>

**C implementation:** [tinyspline.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1691)

Source: [tinyspline.h:2005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2005) · [LMX adapter: math.lm2:38349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38349) · [tinyspline.h:2037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2037) · [LMX adapter: math.lm2:38349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38349)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b32bba86cf117101"></a>
## `ts_bspline_compute_rmf`

Computes a sequence of three-dimensional frames (see ::tsFrame) for the spline `spline.` The position of the frames corresponds to the knots in \p knots. The implementation is based on:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to query. |
| `knots` | `const: @tsReal` | [in] The knots to query `spline` at. |
| `num` | `size_t` | [in] Number of elements in `knots` and `frames.` Can be `0.` |
| `has_first_normal` | `int` | [in] Indicates whether the normal of the first element of `frames` should be taken as starting value for the algorithm. If `0`, the starting normal is determined based on the tangent of `spline` at `knots`[0]. Note that, if the argument value is not `0`, it is up to the caller of this function to ensure that the supplied normal is valid. The function only normalizes the supplied value. |
| `frames` | `@tsFrame` | [in, out] Stores the computed frames. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_compute_rmf ( const tsBSpline * spline , const tsReal * knots , size_t num , int has_first_normal , tsFrame * frames , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_compute_rmf`](../math.lm2#L38321):**

```lm2
math\spline\tinyspline\ts_bspline_compute_rmf(input_spline input_knots input_num input_has_first_normal input_frames input_status)
```

<details>
<summary>Details from the library documentation</summary>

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
planning in CAD/CAM.

We present a novel simple and
efficient method for accurate and stable computation
of RMF of a curve in 3D. This method, called the
double reflection method, uses two reflections to
compute each frame from its preceding one to yield a
sequence of frames to approximate an exact RMF.

The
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
though they have the same accuracy.

We also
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

pre: `knots` and `frames` have `num` entries.

</details>

**C implementation:** [tinyspline.c:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1537)

Source: [tinyspline.h:1922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1922) · [LMX adapter: math.lm2:38300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38300) · [tinyspline.h:1998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1998) · [LMX adapter: math.lm2:38300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38300)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_e19fa71767afcd8f"></a>
## `ts_bspline_control_point_at_ptr`

Returns the pointer to the control point of `spline` at `index.` Note that the type of the out parameter `ctrlp` is `const` for a reason. Clients should only read the returned array. When suppressing the constness of \p ctrlp and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of \p spline. If one of the control points of a spline needs to be changed, use ::ts_bspline_set_control_points to copy the new control point to the spline.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose pointer to the control point at `index` is returned. |
| `index` | `size_t` | [in] Zero-based index of the control point to be returned. |
| `ctrlp` | `const: @@tsReal` | [out] Pointer to the control point of `spline` at `index.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_control_point_at_ptr ( const tsBSpline * spline , size_t index , const tsReal * * ctrlp , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If `index` is out of range.

**Call shape [`ts_bspline_control_point_at_ptr`](../math.lm2#L38484):**

```lm2
math\spline\tinyspline\ts_bspline_control_point_at_ptr(input_spline input_index input_ctrlp input_status)
```

**C implementation:** [tinyspline.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-220)

Source: [tinyspline.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-827) · [LMX adapter: math.lm2:38469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38469) · [tinyspline.h:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-850) · [LMX adapter: math.lm2:38469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38469)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_6f87a8888e8bc9cd"></a>
## `ts_bspline_control_points`

Returns a deep copy of the control points of `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose control points are read. |
| `ctrlp` | `@@tsReal` | [out] The output array. `Note`: It is the responsibility of the client to release the allocated memory after use. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_control_points ( const tsBSpline * spline , tsReal * * ctrlp , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_control_points`](../math.lm2#L38402):**

```lm2
math\spline\tinyspline\ts_bspline_control_points(input_spline input_ctrlp input_status)
```

**C implementation:** [tinyspline.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-208)

Source: [tinyspline.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-807) · [LMX adapter: math.lm2:38390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38390) · [tinyspline.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-823) · [LMX adapter: math.lm2:38390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38390)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_84de9b6415bcccab"></a>
## `ts_bspline_control_points_ptr`

Returns the pointer to the control point array of `spline.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `spline.` If the control points of a spline need to be changed, use ::ts_bspline_control_points to obtain a copy of the control point array and ::ts_bspline_set_control_points to copy the changed values back to the spline.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose pointer to the control point array is returned. |

**LMX result type:** `const: @tsReal`.

```c
const tsReal TINYSPLINE_API * ts_bspline_control_points_ptr ( const tsBSpline * spline )
```

**Result:** Pointer to the control point array of `spline.`

**Call shape [`ts_bspline_control_points_ptr`](../math.lm2#L39290):**

```lm2
math\spline\tinyspline\ts_bspline_control_points_ptr(input_spline)
```

**C implementation:** [tinyspline.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-202)

Source: [tinyspline.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-789) · [LMX adapter: math.lm2:39280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39280) · [tinyspline.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-805) · [LMX adapter: math.lm2:39280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39280)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0eae1124a01e6d90"></a>
## `ts_bspline_copy`

Creates a deep copy of `src` and stores the copied data in `dest.` `src` and `dest` can be the same instance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @tsBSpline` | [in] The spline to be deep copied. |
| `dest` | `@tsBSpline` | [out] The output spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_copy ( const tsBSpline * src , tsBSpline * dest , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_copy`](../math.lm2#L38451):**

```lm2
math\spline\tinyspline\ts_bspline_copy(input_src input_dest input_status)
```

<details>
<summary>Details from the library documentation</summary>

Note: Unlike `memcpy` and `memmove`, the first parameter is the source
and the second parameter is the destination.

</details>

**C implementation:** [tinyspline.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-544)

Source: [tinyspline.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1179) · [LMX adapter: math.lm2:38440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38440) · [tinyspline.h:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1198) · [LMX adapter: math.lm2:38440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38440)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b9568333041150bd"></a>
## `ts_bspline_degree`

Returns the degree of `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose degree is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_degree ( const tsBSpline * spline )
```

**Result:** The degree of `spline.`

**Call shape [`ts_bspline_degree`](../math.lm2#L39310):**

```lm2
math\spline\tinyspline\ts_bspline_degree(input_spline)
```

**C implementation:** [tinyspline.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-165)

Source: [tinyspline.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-720) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303) · [tinyspline.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-729) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_cc7b674cff9a5f6d"></a>
## `ts_bspline_derive`

Returns the `n`'th derivative of `spline` as ::tsBSpline instance. The derivative of a spline `s` of degree `d` (`d` > 0) with `m` control points and `n` knots is another spline `s`' of degree `d`-1 with `m`-1 control points and `n`-2 knots, defined over `s` as:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to be derived. |
| `n` | `size_t` | [in] Number of derivations. |
| `epsilon` | `tsReal` | [in] The maximum distance of discontinuous points. If negative, discontinuity is ignored and the derivative is computed based on the first result of the corresponding ::tsDeBoorNet. |
| `deriv` | `@tsBSpline` | [out] The derivative of `spline.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_derive ( const tsBSpline * spline , size_t n , tsReal epsilon , tsBSpline * deriv , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_UNDERIVABLE
If `spline` is discontinuous at an internal knot and the distance
between the corresponding points is greater than `epsilon.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_derive`](../math.lm2#L38609):**

```lm2
math\spline\tinyspline\ts_bspline_derive(input_spline input_n input_epsilon input_deriv input_status)
```

<a id="worked-capi_cc7b674cff9a5f6d"></a>
**LMX example · `ts_bspline_derive`**

Collect the inputs of `ts_bspline_derive` in one method description.

```lm2
ReadTsBsplineDerive:
    const: @math\spline\tinyspline\tsBSpline: spline
    size_t: n
    math\spline\tinyspline\tsReal: epsilon
    @math\spline\tinyspline\tsBSpline: deriv
    @math\spline\tinyspline\tsStatus: status
    return: math\spline\tinyspline\tsError
    run:
        return: math\spline\tinyspline\ts_bspline_derive(spline n epsilon deriv status)
```

Calling `run` yields a `tsError` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [tinyspline.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1988)

Source: [tinyspline.h:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2175) · [LMX adapter: math.lm2:38590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38590) · [tinyspline.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2228) · [LMX adapter: math.lm2:38590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38590)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8404a984ba4244d3"></a>
## `ts_bspline_dimension`

Returns the dimensionality of `spline`, that is, the number of components of its control points (::ts_bspline_control_points). One-dimensional splines are possible, albeit their benefit might be questionable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose dimension is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_dimension ( const tsBSpline * spline )
```

**Result:** The dimension of `spline` (>= 1).

**Call shape [`ts_bspline_dimension`](../math.lm2#L39318):**

```lm2
math\spline\tinyspline\ts_bspline_dimension(input_spline)
```

**C implementation:** [tinyspline.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-177)

Source: [tinyspline.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-742) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303) · [tinyspline.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-753) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_72e6f7af0c67fd49"></a>
## `ts_bspline_domain`

Returns the domain of `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to query. |
| `min` | `@tsReal` | [out] The lower bound of the domain of `spline.` |
| `max` | `@tsReal` | [out] The upper bound of the domain of `spline.` |

```c
void TINYSPLINE_API ts_bspline_domain ( const tsBSpline * spline , tsReal * min , tsReal * max )
```

**Native result:** `void`.

**Call shape [`ts_bspline_domain`](../math.lm2#L38464):**

```lm2
math\spline\tinyspline\ts_bspline_domain(input_spline input_min input_max)
```

**C implementation:** [tinyspline.c:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1482)

Source: [tinyspline.h:1883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1883) · [LMX adapter: math.lm2:38456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38456) · [tinyspline.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1894) · [LMX adapter: math.lm2:38456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38456)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d523bff22a06794d"></a>
## `ts_bspline_elevate_degree`

Elevates the degree of `spline` by `amount` and stores the result in elevated. If `spline` != `elevated`, the internal state of `spline` is not modified, that is, `elevated` is a new, independent ::tsBSpline instance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to be elevated. |
| `amount` | `size_t` | [in] How often to elevate the degree of `spline.` |
| `epsilon` | `tsReal` | [in] In order to elevate the degree of a spline, it must be decomposed into a sequence of bezier curves (see ::ts_bspline_to_beziers). After degree elevation, the split points of the bezier curves are merged again. This parameter is used to distinguish between the split points of the decomposition process and discontinuity points that should be retained. A viable default value is ::TS_POINT_EPSILON. If negative, the resulting spline, `elevated`, forms a sequence of bezier curves. |
| `elevated` | `@tsBSpline` | [out] The elevated spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_elevate_degree ( const tsBSpline * spline , size_t amount , tsReal epsilon , tsBSpline * elevated , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_elevate_degree`](../math.lm2#L38586):**

```lm2
math\spline\tinyspline\ts_bspline_elevate_degree(input_spline input_amount input_epsilon input_elevated input_status)
```

**C implementation:** [tinyspline.c:2377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2377)

Source: [tinyspline.h:2390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2390) · [LMX adapter: math.lm2:38566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38566) · [tinyspline.h:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2418) · [LMX adapter: math.lm2:38566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38566)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_3187c083f3c9565d"></a>
## `ts_bspline_equidistant_knot_seq`

Short-cut function for ::ts_chord_lengths_equidistant_knot_seq. The ordering of the parameters (in particular, `num_samples` after `knots`) is aligned to ::ts_bspline_uniform_knot_seq so that it is easier for users to replace one call with the other.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to query. |
| `num` | `size_t` | [in] Number of knots in `knots.` |
| `knots` | `@tsReal` | [out] Stores the generated knot sequence. |
| `num_samples` | `size_t` | [in] Number of knots to be sampled for the 'reparametrization by arc length'. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_equidistant_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots , size_t num_samples , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_equidistant_knot_seq`](../math.lm2#L38561):**

```lm2
math\spline\tinyspline\ts_bspline_equidistant_knot_seq(input_spline input_num input_knots input_num_samples input_status)
```

<details>
<summary>Details from the library documentation</summary>

200 yields a quite precise mapping (subpixel accuracy). For very,
very high precision requirements, `500` should be sufficient. If `0`,
the default value `200` is used as fallback.

</details>

**C implementation:** [tinyspline.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1896)

Source: [tinyspline.h:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2094) · [LMX adapter: math.lm2:38544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38544) · [tinyspline.h:2119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2119) · [LMX adapter: math.lm2:38544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38544)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_37afc99e7f92c7fc"></a>
## `ts_bspline_eval`

Evaluates `spline` at `knot` and stores the result (see ::tsDeBoorNet) in net.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to evaluate. |
| `knot` | `tsReal` | [in] The knot to evaluate `spline` at. |
| `net` | `@tsDeBoorNet` | [out] Stores the evaluation result. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_eval ( const tsBSpline * spline , tsReal knot , tsDeBoorNet * net , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at `knot.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_eval`](../math.lm2#L38690):**

```lm2
math\spline\tinyspline\ts_bspline_eval(input_spline input_knot input_net input_status)
```

<a id="worked-capi_37afc99e7f92c7fc"></a>
**LMX example · `ts_bspline_eval`**

Collect the inputs of `ts_bspline_eval` in one method description.

```lm2
ReadTsBsplineEval:
    const: @math\spline\tinyspline\tsBSpline: spline
    math\spline\tinyspline\tsReal: knot
    @math\spline\tinyspline\tsDeBoorNet: net
    @math\spline\tinyspline\tsStatus: status
    return: math\spline\tinyspline\tsError
    run:
        return: math\spline\tinyspline\ts_bspline_eval(spline knot net status)
```

Calling `run` yields a `tsError` value that another method of the same input type can receive.

**C implementation:** [tinyspline.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1338)

Source: [tinyspline.h:1721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1721) · [LMX adapter: math.lm2:38676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38676) · [tinyspline.h:1741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1741) · [LMX adapter: math.lm2:38676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38676)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="scenario-more_science_linear_spline_point"></a>
**A point on a linear spline**

Create a two-dimensional degree-one spline with control points (0,0) and (4,8). CLAMPED knots anchor its endpoints at those points.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_tinyspline.lm2"

LinearSplinePoint:
    return: int
    run:
        math\spline\tinyspline\tsBSpline: spline := math\spline\ts_bspline_init()
        math\spline\tinyspline\tsDeBoorNet: net := math\spline\ts_deboornet_init()
        [4]double: control := [0, 0, 4, 8]
        Standard\assert(math\spline\ts_bspline_new(2 2 1 TinySplineNative\clampedSpline() @spline 0) = TinySplineNative\success())
        Standard\assert(math\spline\ts_bspline_set_control_points(@spline @control[0] 0) = TinySplineNative\success())
        Standard\assert(math\spline\ts_bspline_eval(@spline 0.25 @net 0) = TinySplineNative\success())
        const: @double: point := math\spline\ts_deboornet_result_ptr(@net)
        Standard\assert(math\fabs(point[0] - 1) < 1e-12 && math\fabs(point[1] - 2) < 1e-12)
        math\spline\ts_deboornet_free(@net)
        math\spline\ts_bspline_free(@spline)
        Standard\puts("spline(0.25) = (1, 2)")
        return: 0
```

Parameter 0.25 gives (1,2) within 10⁻¹². The result belongs to the De Boor net, so read it before freeing the net and spline.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_spline_point.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_spline_point.lm3&lang=en&ref=main#line-1)


<a id="method-capi_a0ea985dde9d99b2"></a>
## `ts_bspline_eval_all`

Evaluates `spline` at each knot in `knots` and stores the evaluated points (see ::ts_deboornet_result) in `points.` If `knots` contains one or more knots where `spline` is discontinuous at, only the first point of the corresponding evaluation result is taken. After calling this function \p points contains exactly \code num * ts_bspline_dimension(spline) \endcode values.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to evaluate. |
| `knots` | `const: @tsReal` | [in] The knot values to evaluate. |
| `num` | `size_t` | [in] The number of knots in `us.` |
| `points` | `@@tsReal` | [out] The output parameter. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_eval_all ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * * points , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at one of the knot values in `us.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_eval_all`](../math.lm2#L38344):**

```lm2
math\spline\tinyspline\ts_bspline_eval_all(input_spline input_knots input_num input_points input_status)
```

<details>
<summary>Details from the library documentation</summary>

This function is in particular useful in cases where a multitude of knots
need to be evaluated, because only a single instance of ::tsDeBoorNet is
created and reused for all evaluation tasks (therefore the memory footprint
is reduced to a minimum).

</details>

**C implementation:** [tinyspline.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1356)

Source: [tinyspline.h:1746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1746) · [LMX adapter: math.lm2:38326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38326) · [tinyspline.h:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1777) · [LMX adapter: math.lm2:38326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38326)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8657027055ba7ff5"></a>
## `ts_bspline_free`

Releases the data of `spline.` After calling this function, the data of \p spline points to NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline to be released. |

```c
void TINYSPLINE_API ts_bspline_free ( tsBSpline * spline )
```

**Native result:** `void`.

**Call shape [`ts_bspline_free`](../math.lm2#L39485):**

```lm2
math\spline\tinyspline\ts_bspline_free(input_spline)
```

**C implementation:** [tinyspline.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-568)

Source: [tinyspline.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1217) · [LMX adapter: math.lm2:39480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39480) · [tinyspline.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1225) · [LMX adapter: math.lm2:39480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39480)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f4652f5971a4ed11"></a>
## `ts_bspline_init`

Creates a new spline whose data points to NULL.

### Arguments

No arguments.

**LMX result type:** `tsBSpline`.

```c
tsBSpline TINYSPLINE_API ts_bspline_init ( void )
```

**Result:** A new spline whose data points to NULL.

**Call shape [`ts_bspline_init`](../math.lm2#L39265):**

```lm2
math\spline\tinyspline\ts_bspline_init()
```

**C implementation:** [tinyspline.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-401)

Source: [tinyspline.h:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1089) · [LMX adapter: math.lm2:39258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39258) · [tinyspline.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1096) · [LMX adapter: math.lm2:39258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0e97972d6b897f17"></a>
## `ts_bspline_insert_knot`

Inserts `knot` `num` times into the knot vector of `spline.` The operation fails if `result` would have an invalid knot vector (i.e., multiplicity(knot) > order(result)). If `spline` != `result`, the internal state of `spline` is not modified, that is, `result` is a new, independent ::tsBSpline instance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline into which `knot` is inserted `num` times. |
| `knot` | `tsReal` | [in] The knot to be inserted. |
| `num` | `size_t` | [in] Number of insertions. |
| `result` | `@tsBSpline` | [out] The output spline. |
| `k` | `@size_t` | [out] Stores the last index of `knot` in `result.` |
| `status` | `@tsStatus` | The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_insert_knot ( const tsBSpline * spline , tsReal knot , size_t num , tsBSpline * result , size_t * k , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `knot` is not within the domain of `spline.`
TS_MULTIPLICITY
If the multiplicity of `knot` in `spline` plus `num` is greater than
the order of `spline.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_insert_knot`](../math.lm2#L38716):**

```lm2
math\spline\tinyspline\ts_bspline_insert_knot(input_spline input_knot input_num input_result input_k input_status)
```

**C implementation:** [tinyspline.c:2211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2211)

Source: [tinyspline.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2234) · [LMX adapter: math.lm2:38695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38695) · [tinyspline.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2264) · [LMX adapter: math.lm2:38695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38695)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_894237e6d03e2d01"></a>
## `ts_bspline_interpolate_catmull_rom`

Interpolates a piecewise cubic spline by translating the given catmull-rom control points into a sequence of bezier curves. In order to avoid division by zero, successive control points with distance less than or equal to \p epsilon are filtered out. If the resultant sequence contains only a single point, a cubic point (i.e., a spline with four times the same control point) is created. Optionally, the first and last control point can be specified (see `first` and `last`).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `points` | `const: @tsReal` | [in] The points to be interpolated. |
| `num_points` | `size_t` | [in] The number of points in `points.` If `1`, a cubic point (i.e., a spline with four times the same control point) is created. |
| `dimension` | `size_t` | [in] The dimensionality of the points. |
| `alpha` | `tsReal` | [in] Knot parameterization: 0 => uniform, 0.5 => centripetal, 1 => chordal. The input value is clamped to the domain [0, 1]. |
| `first` | `const: @tsReal` | [in] The first control point of the catmull-rom sequence. If NULL, an appropriate point is generated based on the first two points in |
| `last` | `const: @tsReal` | [in] The last control point of the catmull-rom sequence. If NULL, an appropriate point is generated based on the last two points in |
| `epsilon` | `tsReal` | [in] The maximum distance between points with "same" coordinates. That is, if the distance between neighboring points is less than or equal to |
| `spline` | `@tsBSpline` | [out] The interpolated spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_interpolate_catmull_rom ( const tsReal * points , size_t num_points , size_t dimension , tsReal alpha , const tsReal * first , const tsReal * last , tsReal epsilon , tsBSpline * spline , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_DIM_ZERO
If `dimension` is 0.
TS_NUM_POINTS
If `num_points` is 0.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_interpolate_catmull_rom`](../math.lm2#L39054):**

```lm2
math\spline\tinyspline\ts_bspline_interpolate_catmull_rom(input_points input_num_points input_dimension input_alpha input_first input_last input_epsilon input_spline input_status)
```

<details>
<summary>Details from the library documentation</summary>

points. If the distance between `first` and the first control point
in `points` is less than or equals to `epsilon`, `first` is treated
as NULL. This is necessary to avoid division by zero.
points. If the distance between `last` and the last control point
in `points` is less than or equals to `epsilon`, `last` is treated
as NULL. This is necessary to avoid division by zero.
epsilon, they are considered equal. For the sake of fail-safeness,
the sign is removed with fabs. It is advisable to pass a value greater
than zero, however, it is not necessary.

</details>

**C implementation:** [tinyspline.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1036)

Source: [tinyspline.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1651) · [LMX adapter: math.lm2:39024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39024) · [tinyspline.h:1702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1702) · [LMX adapter: math.lm2:39024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39024)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_22bf8697fa005b0a"></a>
## `ts_bspline_interpolate_cubic_natural`

Interpolates a cubic spline with natural end conditions. For more details see:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `points` | `const: @tsReal` | [in] The points to be interpolated. |
| `num_points` | `size_t` | [in] The number of points in `points.` If `1`, a cubic point (i.e., a spline with four times the same control point) is created. |
| `dimension` | `size_t` | [in] The dimensionality of the points. |
| `spline` | `@tsBSpline` | [out] The interpolated spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_interpolate_cubic_natural ( const tsReal * points , size_t num_points , size_t dimension , tsBSpline * spline , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_DIM_ZERO
If `dimension` is 0.
TS_NUM_POINTS
If `num_points` is 0.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_interpolate_cubic_natural`](../math.lm2#L39019):**

```lm2
math\spline\tinyspline\ts_bspline_interpolate_cubic_natural(input_points input_num_points input_dimension input_spline input_status)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [tinyspline.c:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-946)

Source: [tinyspline.h:1604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1604) · [LMX adapter: math.lm2:39003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39003) · [tinyspline.h:1645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1645) · [LMX adapter: math.lm2:39003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39003)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_a4d026b7b3872551"></a>
## `ts_bspline_is_closed`

Checks whether the distance of the endpoints of `spline` is less than or equal to `epsilon` for the first 'ts_bspline_degree - 1' derivatives (starting with the zeroth derivative).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to query. |
| `epsilon` | `tsReal` | [in] The maximum distance. |
| `closed` | `@int` | [out] The output parameter. 1 if true, 0 otherwise. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_is_closed ( const tsBSpline * spline , tsReal epsilon , int * closed , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_is_closed`](../math.lm2#L38628):**

```lm2
math\spline\tinyspline\ts_bspline_is_closed(input_spline input_epsilon input_closed input_status)
```

**C implementation:** [tinyspline.c:1493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1493)

Source: [tinyspline.h:1898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1898) · [LMX adapter: math.lm2:38614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38614) · [tinyspline.h:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1917) · [LMX adapter: math.lm2:38614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38614)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5170e724aa0e6df2"></a>
## `ts_bspline_knot_at`

Returns the knot of `spline` at `index.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose knot is read at `index.` |
| `index` | `size_t` | [in] Zero-based index of the knot to be read. |
| `knot` | `@tsReal` | [out] The output value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_knot_at ( const tsBSpline * spline , size_t index , tsReal * knot , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If `index` is out of range.

**Call shape [`ts_bspline_knot_at`](../math.lm2#L38539):**

```lm2
math\spline\tinyspline\ts_bspline_knot_at(input_spline input_index input_knot input_status)
```

**C implementation:** [tinyspline.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-294)

Source: [tinyspline.h:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-960) · [LMX adapter: math.lm2:38526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38526) · [tinyspline.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-977) · [LMX adapter: math.lm2:38526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38526)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_522631c370b9ea3e"></a>
## `ts_bspline_knots`

Returns a deep copy of the knots of `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose knots are read. |
| `knots` | `@@tsReal` | [out] The output array. `Note`: It is the responsibility of the client to release the allocated memory after use. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_knots ( const tsBSpline * spline , tsReal * * knots , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_knots`](../math.lm2#L38418):**

```lm2
math\spline\tinyspline\ts_bspline_knots(input_spline input_knots input_status)
```

**C implementation:** [tinyspline.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-282)

Source: [tinyspline.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-940) · [LMX adapter: math.lm2:38406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38406) · [tinyspline.h:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-956) · [LMX adapter: math.lm2:38406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38406)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d4dc7982c5ac9af7"></a>
## `ts_bspline_knots_ptr`

Returns the pointer to the knot vector of `spline.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `spline.` If the knot vector of a spline needs to be changed, use ::ts_bspline_knots to obtain a copy of the knot vector and ::ts_bspline_set_knots to copy the changed values back to the spline.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose pointer to the knot vector is returned. |

**LMX result type:** `const: @tsReal`.

```c
const tsReal TINYSPLINE_API * ts_bspline_knots_ptr ( const tsBSpline * spline )
```

**Result:** Pointer to the knot vector of `spline.`

**Call shape [`ts_bspline_knots_ptr`](../math.lm2#L39299):**

```lm2
math\spline\tinyspline\ts_bspline_knots_ptr(input_spline)
```

**C implementation:** [tinyspline.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-276)

Source: [tinyspline.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-922) · [LMX adapter: math.lm2:39280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39280) · [tinyspline.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-938) · [LMX adapter: math.lm2:39280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39280)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_e52f4f9af1a708ed"></a>
## `ts_bspline_len_control_points`

Returns the length of the control point array of `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose length of the control point array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_len_control_points ( const tsBSpline * spline )
```

**Result:** The length of the control point array of `spline.`

**Call shape [`ts_bspline_len_control_points`](../math.lm2#L39325):**

```lm2
math\spline\tinyspline\ts_bspline_len_control_points(input_spline)
```

**C implementation:** [tinyspline.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-183)

Source: [tinyspline.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-755) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303) · [tinyspline.h:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-764) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d30a210085c3ff5b"></a>
## `ts_bspline_load`

Loads `spline` from a JSON ASCII file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | [in] Path of the JSON file to be loaded. |
| `spline` | `@tsBSpline` | [out] The output spline. |
| `status` | `@tsStatus` | [ou] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_load ( const char * path , tsBSpline * spline , tsStatus * status )
```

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

**Call shape [`ts_bspline_load`](../math.lm2#L38226):**

```lm2
math\spline\tinyspline\ts_bspline_load(input_path input_spline input_status)
```

**C implementation:** [tinyspline.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3112)

Source: [tinyspline.h:2597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2597) · [LMX adapter: math.lm2:38210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38210) · [tinyspline.h:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2629) · [LMX adapter: math.lm2:38210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38210)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_1c956098b7f6f2cd"></a>
## `ts_bspline_morph`

Interpolates between `origin` and `target` with respect to the time parameter `t` (domain: [0, 1]; clamped if necessary). The resulting spline is stored in `out.` Because it is to be expected that this function is called several times in a row (e.g., to have a smooth transition from one spline to another), memory for `out` is allocated only if it points to NULL or if it has to be enlarged to store the result of the interpolation (which can only happen if `origin` or `target`---or both---have been changed since the last call). This way, this function can be used as follows:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `const: @tsBSpline` | [in] Origin spline. |
| `target` | `const: @tsBSpline` | [in] Target spline. |
| `t` | `tsReal` | [in] The time parameter. If 0, `out` becomes `origin.` If 1, `out` becomes |
| `epsilon` | `tsReal` | [in] If `origin` and `target` must be aligned, this parameter is passed ::ts_bspline_elevate_degree to check whether two control points, `p1` and `p2`, are "equal", that is, the distance between `p1` and `p2` is less than or equal to `epsilon.` A viable default value is ::TS_POINT_EPSILON. |
| `out` | `@tsBSpline` | [out] The resulting spline. |
| `status` | `@tsStatus` | Optional status record receiving an error code and explanatory message for the spline morph operation. † |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_morph ( const tsBSpline * origin , const tsBSpline * target , tsReal t , tsReal epsilon , tsBSpline * out , tsStatus * status )
```

**Result:** [out] TS_SUCCESS
On success.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_morph`](../math.lm2#L38295):**

```lm2
math\spline\tinyspline\ts_bspline_morph(input_origin input_target input_t input_epsilon input_out input_status)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [tinyspline.c:2730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2730)

Source: [tinyspline.h:2461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2461) · [LMX adapter: math.lm2:38274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38274) · [tinyspline.h:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2504) · [LMX adapter: math.lm2:38274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38274)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_503dc6452e631239"></a>
## `ts_bspline_move`

Moves the ownership of the data of `src` to `dest.` After calling this function, the data of `src` points to NULL. Does not release the data of \p dest. `src` and `dest` can be the same instance (in this case, the data of src remains).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@tsBSpline` | [in, out] The spline whose data is moved to `dest.` |
| `dest` | `@tsBSpline` | [out] The spline that receives the data of `src.` |

```c
void TINYSPLINE_API ts_bspline_move ( tsBSpline * src , tsBSpline * dest )
```

**Native result:** `void`.

**Call shape [`ts_bspline_move`](../math.lm2#L39497):**

```lm2
math\spline\tinyspline\ts_bspline_move(input_src input_dest)
```

**C implementation:** [tinyspline.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-559)

Source: [tinyspline.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1202) · [LMX adapter: math.lm2:39489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39489) · [tinyspline.h:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1214) · [LMX adapter: math.lm2:39489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39489)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_9764fc9f72f28155"></a>
## `ts_bspline_new`

Creates a new spline and stores the result in `spline.`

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

**Call shape [`ts_bspline_new`](../math.lm2#L39254):**

```lm2
math\spline\tinyspline\ts_bspline_new(input_num_control_points input_dimension input_degree input_type input_spline input_status)
```

**C implementation:** [tinyspline.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-459)

Source: [tinyspline.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1098) · [LMX adapter: math.lm2:39237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39237) · [tinyspline.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1126) · [LMX adapter: math.lm2:39237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39237)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_24c2519de7526684"></a>
## `ts_bspline_new_with_control_points`

Creates a new spline with given control points (varargs) and stores the result in `spline.` As all splines have at least one control point (with minimum dimensionality one), the first component of the first control point has a named parameter. Note that, by design of varargs in C, the last named parameter must not be float. Thus, `first` is of type double instead of ::tsReal.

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

<details>
<summary>Details from the library documentation</summary>

[in] ...
The remaining components (control points).

</details>

**C implementation:** [tinyspline.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-511)

Source: [tinyspline.h:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1133) · [LMX description: base_tinyspline.lmx:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_tinyspline.lmx&lang=en#line-95) · [tinyspline.h:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1170) · [LMX description: base_tinyspline.lmx:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_tinyspline.lmx&lang=en#line-95)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7b197ea5261c1951"></a>
## `ts_bspline_num_control_points`

Returns the number of control points of `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose number of control points is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_num_control_points ( const tsBSpline * spline )
```

**Result:** The number of control points of `spline.`

**Call shape [`ts_bspline_num_control_points`](../math.lm2#L39332):**

```lm2
math\spline\tinyspline\ts_bspline_num_control_points(input_spline)
```

**C implementation:** [tinyspline.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-190)

Source: [tinyspline.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-766) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303) · [tinyspline.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-775) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0e7bd610b395c7f5"></a>
## `ts_bspline_num_knots`

Returns the number of knots of `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose number of knots is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_num_knots ( const tsBSpline * spline )
```

**Result:** The number of knots of `spline.`

**Call shape [`ts_bspline_num_knots`](../math.lm2#L39339):**

```lm2
math\spline\tinyspline\ts_bspline_num_knots(input_spline)
```

<a id="worked-capi_0e7bd610b395c7f5"></a>
**LMX example · `ts_bspline_num_knots`**

Compare the result of `ts_bspline_num_knots` with a threshold of 16, including the boundary.

```lm2
size_t: measured := math\spline\tinyspline\ts_bspline_num_knots(spline)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [tinyspline.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-264)

Source: [tinyspline.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-899) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303) · [tinyspline.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-908) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_69578d70d1f9f4d1"></a>
## `ts_bspline_order`

Returns the order (degree + 1) of `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose order is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_order ( const tsBSpline * spline )
```

**Result:** The order of `spline.`

**Call shape [`ts_bspline_order`](../math.lm2#L39346):**

```lm2
math\spline\tinyspline\ts_bspline_order(input_spline)
```

<a id="worked-capi_69578d70d1f9f4d1"></a>
**LMX example · `ts_bspline_order`**

Compare the result of `ts_bspline_order` with a reference value `expected` of the same type.

```lm2
size_t: observed := math\spline\tinyspline\ts_bspline_order(spline)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tinyspline.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-171)

Source: [tinyspline.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-731) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303) · [tinyspline.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-740) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c87a34de1164300d"></a>
## `ts_bspline_parse_json`

Parses `json` and stores the result in `spline.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @char` | [in] The JSON string to be parsed. |
| `spline` | `@tsBSpline` | [out] The output spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_parse_json ( const char * json , tsBSpline * spline , tsStatus * status )
```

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

**Call shape [`ts_bspline_parse_json`](../math.lm2#L38206):**

```lm2
math\spline\tinyspline\ts_bspline_parse_json(input_json input_spline input_status)
```

**C implementation:** [tinyspline.c:3074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3074)

Source: [tinyspline.h:2542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2542) · [LMX adapter: math.lm2:38190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38190) · [tinyspline.h:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2572) · [LMX adapter: math.lm2:38190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38190)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_fac91a60d66a3c93"></a>
## `ts_bspline_sample`

Generates a sequence of `num` different knots, passes this sequence to ::ts_bspline_eval_all, and stores the resultant points in `points.` The sequence of knots is generated using ::ts_bspline_uniform_knot_seq. If \p num is 0, the default value `100` is used as fallback.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to be evaluate. |
| `num` | `size_t` | [in] The number of knots to be generate. |
| `points` | `@@tsReal` | [out] The output parameter. |
| `actual_num` | `@size_t` | [out] The actual number of generated knots. Differs from `num` only if |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_sample ( const tsBSpline * spline , size_t num , tsReal * * points , size_t * actual_num , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_sample`](../math.lm2#L38506):**

```lm2
math\spline\tinyspline\ts_bspline_sample(input_spline input_num input_points input_actual_num input_status)
```

<details>
<summary>Details from the library documentation</summary>

For the sake of stability regarding future changes, the actual number of
generated knots (which only differs from `num` if `num` is 0) is stored in
actual_num. If `num` is 1, the point located at the minimum of the
domain of `spline` is evaluated.

num is 0. Must not be NULL.

</details>

**C implementation:** [tinyspline.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1393)

Source: [tinyspline.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1783) · [LMX adapter: math.lm2:38489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38489) · [tinyspline.h:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1811) · [LMX adapter: math.lm2:38489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38489)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_204054b3e0e0b02f"></a>
## `ts_bspline_save`

Saves `spline` as JSON ASCII file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to be saved. |
| `path` | `const: @char` | [in] Path of the JSON file. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_save ( const tsBSpline * spline , const char * path , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_IO_ERROR
If an error occurred while saving `spline.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_save`](../math.lm2#L38243):**

```lm2
math\spline\tinyspline\ts_bspline_save(input_spline input_path input_status)
```

**C implementation:** [tinyspline.c:3096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3096)

Source: [tinyspline.h:2576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2576) · [LMX adapter: math.lm2:38231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38231) · [tinyspline.h:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2593) · [LMX adapter: math.lm2:38231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38231)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_82a94117953eb0b9"></a>
## `ts_bspline_set_control_point_at`

Sets the control point of `spline` at `index.` Creates a deep copy of ctrlp.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline whose control point is set at `index.` |
| `index` | `size_t` | [in] Zero-based index of the control point to be set. |
| `ctrlp` | `const: @tsReal` | [in] The value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_control_point_at ( tsBSpline * spline , size_t index , const tsReal * ctrlp , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If `index` is out of range.

**Call shape [`ts_bspline_set_control_point_at`](../math.lm2#L39120):**

```lm2
math\spline\tinyspline\ts_bspline_set_control_point_at(input_spline input_index input_ctrlp input_status)
```

<details>
<summary>Details from the library documentation</summary>

ctrlp has length ::ts_bspline_dimension.

pre:

</details>

**C implementation:** [tinyspline.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-247)

Source: [tinyspline.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-874) · [LMX adapter: math.lm2:39107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39107) · [tinyspline.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-894) · [LMX adapter: math.lm2:39107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39107)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_6940683127885d1b"></a>
## `ts_bspline_set_control_points`

Sets the control points of `spline.` Creates a deep copy of `ctrlp.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline whose control points are set. |
| `ctrlp` | `const: @tsReal` | [in] The value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_control_points ( tsBSpline * spline , const tsReal * ctrlp , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.

**Call shape [`ts_bspline_set_control_points`](../math.lm2#L39086):**

```lm2
math\spline\tinyspline\ts_bspline_set_control_points(input_spline input_ctrlp input_status)
```

<details>
<summary>Details from the library documentation</summary>

ctrlp has length ::ts_bspline_len_control_points.

pre:

</details>

**C implementation:** [tinyspline.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-237)

Source: [tinyspline.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-855) · [LMX adapter: math.lm2:39075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39075) · [tinyspline.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-870) · [LMX adapter: math.lm2:39075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39075)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_af9820033ee8c061"></a>
## `ts_bspline_set_knot_at`

Sets the knot of `spline` at `index.`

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

**Result:** TS_SUCCESS
On success.
TS_INDEX_ERROR
If `index` is out of range.
TS_KNOTS_DECR
If setting the knot at `index` results in a decreasing knot vector.
TS_MULTIPLICITY
If setting the knot at `index` results in a knot vector containing

**Call shape [`ts_bspline_set_knot_at`](../math.lm2#L39140):**

```lm2
math\spline\tinyspline\ts_bspline_set_knot_at(input_spline input_index input_knot input_status)
```

<details>
<summary>Details from the library documentation</summary>

knot with multiplicity greater than the order of `spline.`

</details>

**C implementation:** [tinyspline.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-368)

Source: [tinyspline.h:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1039) · [LMX adapter: math.lm2:39125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39125) · [tinyspline.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1061) · [LMX adapter: math.lm2:39125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39125)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8c03d25cc10c2567"></a>
## `ts_bspline_set_knots`

Sets the knots of `spline.` Creates a deep copy of `knots.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `@tsBSpline` | [out] The spline whose knots are set. |
| `knots` | `const: @tsReal` | [in] The value. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_knots ( tsBSpline * spline , const tsReal * knots , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_KNOTS_DECR
If the knot vector is decreasing.
TS_MULTIPLICITY
If there is a knot with multiplicity > order

**Call shape [`ts_bspline_set_knots`](../math.lm2#L39102):**

```lm2
math\spline\tinyspline\ts_bspline_set_knots(input_spline input_knots input_status)
```

<details>
<summary>Details from the library documentation</summary>

knots has length ::ts_bspline_num_knots.

pre:

</details>

**C implementation:** [tinyspline.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-303)

Source: [tinyspline.h:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-982) · [LMX adapter: math.lm2:39090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39090) · [tinyspline.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1001) · [LMX adapter: math.lm2:39090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39090)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d76819be90614b1f"></a>
## `ts_bspline_set_knots_varargs`

Sets the knots of `spline` supplied as varargs. As all splines have at least two knots, the first two knots have a named parameter. Note that, by design of varargs in C, the last named parameter must not be float. Thus, knot1 is of type double instead of ::tsReal.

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

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.
TS_KNOTS_DECR
If the knot vector is decreasing.
TS_MULTIPLICITY
If there is a knot with multiplicity > order

**Call form `ts_bspline_set_knots_varargs`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

[in] ...
The remaining knots.

pre:
::ts_bspline_num_knots knots are supplied as varargs.

</details>

**C implementation:** [tinyspline.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-338)

Source: [tinyspline.h:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1005) · [LMX description: base_tinyspline.lmx:106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_tinyspline.lmx&lang=en#line-106) · [tinyspline.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1033) · [LMX description: base_tinyspline.lmx:106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_tinyspline.lmx&lang=en#line-106)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7a6f044689f7e607"></a>
## `ts_bspline_sof_control_points`

Returns the size of the control point array of `spline.` This function may be useful when copying control points using `memcpy` or `memmove.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose size of the control point array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_sof_control_points ( const tsBSpline * spline )
```

**Result:** The size of the control point array of `spline.`

**Call shape [`ts_bspline_sof_control_points`](../math.lm2#L39354):**

```lm2
math\spline\tinyspline\ts_bspline_sof_control_points(input_spline)
```

**C implementation:** [tinyspline.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-196)

Source: [tinyspline.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-777) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303) · [tinyspline.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-787) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0c096a11049bf1f0"></a>
## `ts_bspline_sof_knots`

Returns the size of the knot array of `spline.` This function may be useful when copying knots using `memcpy` or `memmove.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline whose size of the knot array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_sof_knots ( const tsBSpline * spline )
```

**Result:** TS_SUCCESS
The size of the knot array of `spline.`

**Call shape [`ts_bspline_sof_knots`](../math.lm2#L39362):**

```lm2
math\spline\tinyspline\ts_bspline_sof_knots(input_spline)
```

**C implementation:** [tinyspline.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-270)

Source: [tinyspline.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-910) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303) · [tinyspline.h:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-920) · [LMX adapter: math.lm2:39303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39303)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_01f096ef287d5061"></a>
## `ts_bspline_split`

Splits `spline` at `knot.` That is, `knot` is inserted into `spline` \c n times such that the multiplicity of `knot` is equal the spline's order. If `spline` != `split`, the internal state of `spline` is not modified, that is, `split` is a new, independent ::tsBSpline instance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to be split. |
| `knot` | `tsReal` | [in] The split point (knot). |
| `split` | `@tsBSpline` | [out] The split spline. |
| `k` | `@size_t` | [out] Stores the last index of `knot` in `split.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_split ( const tsBSpline * spline , tsReal knot , tsBSpline * split , size_t * k , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at `knot.`
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_split`](../math.lm2#L38651):**

```lm2
math\spline\tinyspline\ts_bspline_split(input_spline input_knot input_split input_k input_status)
```

**C implementation:** [tinyspline.c:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2239)

Source: [tinyspline.h:2270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2270) · [LMX adapter: math.lm2:38633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38633) · [tinyspline.h:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2294) · [LMX adapter: math.lm2:38633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38633)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_cba29c1ba89ed05a"></a>
## `ts_bspline_sub_spline`

Extracts a sub-spline from `spline` with respect to the given domain <tt>[knot0, knot1]</tt>. The knots `knot0` and `knot1` must lie within the domain of `spline` and must not be equal according to ::ts_knots_equal. However, `knot0` can be greater than `knot1.` In this case, the control points of the sub-spline are reversed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to query. |
| `knot0` | `tsReal` | [in] Lower bound of the domain of the queried sub-spline if `knot0` is less than `knot1.` Upper bound otherwise. |
| `knot1` | `tsReal` | [in] Upper bound of the domain of the queried sub-spline if `knot1` is greater than `knot0.` Lower bound otherwise. |
| `sub` | `@tsBSpline` | [out] The queried sub-spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_sub_spline ( const tsBSpline * spline , tsReal knot0 , tsReal knot1 , tsBSpline * sub , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_U_UNDEFINED
If `spline` is not defined at `knot0` or `knot1.`
TS_NO_RESULT
If `knot0` and `knot1` are equal according to ::ts_knots_equal.
TS_MALLOC
If memory allocation failed.

**Call shape [`ts_bspline_sub_spline`](../math.lm2#L38771):**

```lm2
math\spline\tinyspline\ts_bspline_sub_spline(input_spline input_knot0 input_knot1 input_sub input_status)
```

**C implementation:** [tinyspline.c:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1743)

Source: [tinyspline.h:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2043) · [LMX adapter: math.lm2:38752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38752) · [tinyspline.h:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2072) · [LMX adapter: math.lm2:38752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38752)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7f3c3fef0d0b83dd"></a>
## `ts_bspline_tension`

Straightens the control points of `spline` according to `beta` (0 yields a line connecting the first and the last control point; 1 keeps the original shape). The value of `beta` is clamped to [0, 1]. If `spline` != `out`, the internal state of `spline` is not modified, that is, `out` is a new, independent ::tsBSpline instance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to be straightened. |
| `beta` | `tsReal` | [in] The straightening factor. The value is clamped to the domain [0, 1]. |
| `out` | `@tsBSpline` | [out] The straightened spline. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_tension ( const tsBSpline * spline , tsReal beta , tsBSpline * out , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_tension`](../math.lm2#L38671):**

```lm2
math\spline\tinyspline\ts_bspline_tension(input_spline input_beta input_out input_status)
```

<details>
<summary>Details from the library documentation</summary>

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
graphs.

Our approach is based on visually bundling
the adjacency edges, i.e., non-hierarchical edges,
together. We realize this as follows. We assume that
the hierarchy is shown via a standard tree
visualization method.

Next, we bend each adjacency
edge, modeled as a B-spline curve, toward the
polyline defined by the path via the inclusion edges
from one node to another. This hierarchical bundling
reduces visual clutter and also visualizes implicit
adjacency edges between parent nodes that are the
result of explicit adjacency edges between their
respective child nodes. Furthermore, hierarchical
edge bundling is a generic method which can be used
in conjunction with existing tree visualization
techniques.

We illustrate our technique by providing
example visualizations and discuss the results based
on an informal evaluation provided by potential
users of such visualizations.},
keywords =     {},
doi =          {10.1109/TVCG.2006.147},
ISSN =         {1941-0506},
month =        {Sep.},
}

Holten calls it "straightening" (page 744, equation 1).

</details>

**C implementation:** [tinyspline.c:2273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2273)

Source: [tinyspline.h:2300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2300) · [LMX adapter: math.lm2:38656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38656) · [tinyspline.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2363) · [LMX adapter: math.lm2:38656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_916c92613fb4dca3"></a>
## `ts_bspline_to_beziers`

Decomposes `spline` into a sequence of Bezier curves by splitting it at each internal knot. If `spline` != `beziers`, the internal state of \p spline is not modified, that is, `beziers` is a new, independent ::tsBSpline instance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to be decomposed. |
| `beziers` | `@tsBSpline` | [out] The bezier decomposition of `spline.` |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_to_beziers ( const tsBSpline * spline , tsBSpline * beziers , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_to_beziers`](../math.lm2#L38436):**

```lm2
math\spline\tinyspline\ts_bspline_to_beziers(input_spline input_beziers input_status)
```

**C implementation:** [tinyspline.c:2306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2306)

Source: [tinyspline.h:2368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2368) · [LMX adapter: math.lm2:38423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38423) · [tinyspline.h:2386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2386) · [LMX adapter: math.lm2:38423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38423)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b989097404b3469d"></a>
## `ts_bspline_to_json`

Serializes `spline` to a null-terminated JSON string and stores the result in `json.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to be serialized. |
| `json` | `@@char` | [out] The serialized JSON string. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_to_json ( const tsBSpline * spline , char * * json , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_bspline_to_json`](../math.lm2#L38385):**

```lm2
math\spline\tinyspline\ts_bspline_to_json(input_spline input_json input_status)
```

**C implementation:** [tinyspline.c:3058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3058)

Source: [tinyspline.h:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2522) · [LMX adapter: math.lm2:38374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38374) · [tinyspline.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2538) · [LMX adapter: math.lm2:38374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38374)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7da49a458f204949"></a>
## `ts_bspline_uniform_knot_seq`

Generates a sequence of `num` knots with uniform distribution. `Uniform` means that consecutive knots in `knots` have the same distance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spline` | `const: @tsBSpline` | [in] The spline to query. |
| `num` | `size_t` | [in] Number of knots in `knots.` |
| `knots` | `@tsReal` | [out] Stores the generated knot sequence. |

```c
void TINYSPLINE_API ts_bspline_uniform_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots )
```

**Native result:** `void`.

**Call shape [`ts_bspline_uniform_knot_seq`](../math.lm2#L38521):**

```lm2
math\spline\tinyspline\ts_bspline_uniform_knot_seq(input_spline input_num input_knots)
```

**C implementation:** [tinyspline.c:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1876)

Source: [tinyspline.h:2078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2078) · [LMX adapter: math.lm2:38511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38511) · [tinyspline.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2090) · [LMX adapter: math.lm2:38511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ff2f536d6bf71f54"></a>
## `ts_chord_lengths_equidistant_knot_seq`

Generates a sequence of `num_knot_seq` knots with equidistant distribution. Equidistant means that the points evaluated from consecutive knots in \p knot_seq have the same distance along the spline. This is also known as 'reparametrization by arc length'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `knots` | `const: @tsReal` | [in] Knots that were passed to ::ts_bspline_chord_lengths. |
| `lengths` | `const: @tsReal` | [in] Cumulative chord lengths as computed by ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Number of values in `knots` and `lengths.` |
| `num_knot_seq` | `size_t` | [in] Number of knots in `knot_seq.` |
| `knot_seq` | `@tsReal` | [out] Stores the generated knot sequence. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_chord_lengths_equidistant_knot_seq ( const tsReal * knots , const tsReal * lengths , size_t num , size_t num_knot_seq , tsReal * knot_seq , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_NO_RESULT
If `num` is `0.`

**Call shape [`ts_chord_lengths_equidistant_knot_seq`](../math.lm2#L38923):**

```lm2
math\spline\tinyspline\ts_chord_lengths_equidistant_knot_seq(input_knots input_lengths input_num input_num_knot_seq input_knot_seq input_status)
```

<details>
<summary>Details from the library documentation</summary>

lengths is monotonically increasing and contains only non-negative
values (distances cannot be negative).

pre:

</details>

**C implementation:** [tinyspline.c:3418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3418)

Source: [tinyspline.h:3016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3016) · [LMX adapter: math.lm2:38906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38906) · [tinyspline.h:3043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3043) · [LMX adapter: math.lm2:38906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38906)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_41cfd8d301e8c6d3"></a>
## `ts_chord_lengths_length_to_knot`

Maps `len` to a knot, `k`, such that <tt>ts_bspline_eval(..., k ...)</tt> yields a point whose length, with respect to <tt>knots[0]</tt>, is close to len. Note that `len` is clamped to the domain of `lengths.` The domain of the result, `knot`, is <tt>[knots[0], knots[num-1]]</tt>.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `knots` | `const: @tsReal` | [in] Knots that were passed to ::ts_bspline_chord_lengths. |
| `lengths` | `const: @tsReal` | [in] Cumulative chord lengths as computed by ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Number of values in `knots` and `lengths.` |
| `len` | `tsReal` | [in] Length to be mapped. Clamped to the domain of `lengths.` |
| `knot` | `@tsReal` | [out] A knot, such that <tt>ts_bspline_eval(..., knot ...)</tt> yields a point whose length, with respect to <tt>knots[0]</tt>, is close to \p len. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError ts_chord_lengths_length_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal len , tsReal * knot , tsStatus * status )
```

**Result:** :TS_NO_RESULT if `num` is `0.`

TS_SUCCESS
On success.
TS_NO_RESULT
If `num` is `0.`

**Call shape [`ts_chord_lengths_length_to_knot`](../math.lm2#L38947):**

```lm2
math\spline\tinyspline\ts_chord_lengths_length_to_knot(input_knots input_lengths input_num input_len input_knot input_status)
```

<details>
<summary>Details from the library documentation</summary>

The precision of the mapping depends on the resolution of `knots` and \p
lengths. That is, the more chord lengths were computed, the more precise the
length-to-knot-mapping becomes. Generally, `200` chord lengths yields a
quite precise mapping (subpixel accuracy). For very, very high precision
requirements, `500` chord lengths should be sufficient.

lengths is monotonically increasing and contains only non-negative
values (distances cannot be negative).

pre:

</details>

**C implementation:** [tinyspline.c:3336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3336)

Source: [tinyspline.h:2935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2935) · [LMX adapter: math.lm2:38928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38928) · [tinyspline.h:2972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2972) · [LMX adapter: math.lm2:38928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38928)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_afc6e9ad862f41c0"></a>
## `ts_chord_lengths_t_to_knot`

Same as ::ts_chord_lengths_length_to_knot, except that this function takes a chord length parameter, `t`, with domain [0, 1] (clamped), which indicates the to be evaluated relative proportion of the total length (<tt>lengths[num-1]</tt>).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `knots` | `const: @tsReal` | [in] Knots that were passed to ::ts_bspline_chord_lengths. |
| `lengths` | `const: @tsReal` | [in] Cumulative chord lengths as computed by ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Number of values in `knots` and `lengths.` |
| `t` | `tsReal` | [in] Chord length parameter (relative proportion of the total length). Clamped to the domain [0, 1]. |
| `knot` | `@tsReal` | [out] A knot, such that <tt>ts_bspline_eval(..., knot ...)</tt> yields a point whose length, with respect to <tt>knots[0]</tt>, is close to <tt>t * lengths[num-1]<tt> |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_chord_lengths_t_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal t , tsReal * knot , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_NO_RESULT
If `num` is `0.`

**Call shape [`ts_chord_lengths_t_to_knot`](../math.lm2#L38971):**

```lm2
math\spline\tinyspline\ts_chord_lengths_t_to_knot(input_knots input_lengths input_num input_t input_knot input_status)
```

<details>
<summary>Details from the library documentation</summary>

lengths is monotonically increasing and contains only non-negative
values (distances cannot be negative).

pre:

</details>

**C implementation:** [tinyspline.c:3399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3399)

Source: [tinyspline.h:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2979) · [LMX adapter: math.lm2:38951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38951) · [tinyspline.h:3009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3009) · [LMX adapter: math.lm2:38951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38951)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0226c6eb97a130a3"></a>
## `ts_deboornet_copy`

Creates a deep copy of `src` and stores the copied data in `dest.` `src` and `dest` can be the same instance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @tsDeBoorNet` | [in] The net to be deep copied. |
| `dest` | `@tsDeBoorNet` | [out] The output net. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_copy ( const tsDeBoorNet * src , tsDeBoorNet * dest , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_deboornet_copy`](../math.lm2#L38820):**

```lm2
math\spline\tinyspline\ts_deboornet_copy(input_src input_dest input_status)
```

<details>
<summary>Details from the library documentation</summary>

Note: Unlike `memcpy` and `memmove`, the first parameter is the source
and the second parameter is the destination.

</details>

**C implementation:** [tinyspline.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-737)

Source: [tinyspline.h:1543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1543) · [LMX adapter: math.lm2:38809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38809) · [tinyspline.h:1562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1562) · [LMX adapter: math.lm2:38809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38809)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4c3418ee73e68b5b"></a>
## `ts_deboornet_dimension`

Returns the dimensionality of `net`, that is, the number of components of its points (::ts_deboornet_points) and result (::ts_deboornet_result). One-dimensional nets are possible, albeit their benefit might be questionable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose dimension is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_dimension ( const tsDeBoorNet * net )
```

**Result:** The dimensionality of `net` (>= 1).

**Call shape [`ts_deboornet_dimension`](../math.lm2#L39399):**

```lm2
math\spline\tinyspline\ts_deboornet_dimension(input_net)
```

**C implementation:** [tinyspline.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-606)

Source: [tinyspline.h:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1356) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1368) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c122e749cb3877d8"></a>
## `ts_deboornet_free`

Releases the data of `net.` After calling this function, the data of `net` points to NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `@tsDeBoorNet` | [out] The net to be released. |

```c
void TINYSPLINE_API ts_deboornet_free ( tsDeBoorNet * net )
```

**Native result:** `void`.

**Call shape [`ts_deboornet_free`](../math.lm2#L39507):**

```lm2
math\spline\tinyspline\ts_deboornet_free(input_net)
```

**C implementation:** [tinyspline.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-730)

Source: [tinyspline.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1581) · [LMX adapter: math.lm2:39502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39502) · [tinyspline.h:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1589) · [LMX adapter: math.lm2:39502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39502)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_89c6be87f7acbfb0"></a>
## `ts_deboornet_index`

Returns the index of the knot of `net.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose index is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_index ( const tsDeBoorNet * net )
```

**Result:** The index [u_k, u_k+1) with `u` being the knot of `net.`

**Call shape [`ts_deboornet_index`](../math.lm2#L39406):**

```lm2
math\spline\tinyspline\ts_deboornet_index(input_net)
```

**C implementation:** [tinyspline.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-588)

Source: [tinyspline.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1321) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1330) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b573617556259361"></a>
## `ts_deboornet_init`

Creates a new net whose data points to NULL.

### Arguments

No arguments.

**LMX result type:** `tsDeBoorNet`.

```c
tsDeBoorNet TINYSPLINE_API ts_deboornet_init ( void )
```

**Result:** A new net whose data points to NULL.

**Call shape [`ts_deboornet_init`](../math.lm2#L39275):**

```lm2
math\spline\tinyspline\ts_deboornet_init()
```

**C implementation:** [tinyspline.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-693)

Source: [tinyspline.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1534) · [LMX adapter: math.lm2:39268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39268) · [tinyspline.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1541) · [LMX adapter: math.lm2:39268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39268)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c8ff36c353804dc7"></a>
## `ts_deboornet_knot`

Returns the knot (sometimes also referred to as `u` or `t`) of `net.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose knot is read. |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_deboornet_knot ( const tsDeBoorNet * net )
```

**Result:** The knot of `net.`

**Call shape [`ts_deboornet_knot`](../math.lm2#L39475):**

```lm2
math\spline\tinyspline\ts_deboornet_knot(input_net)
```

**C implementation:** [tinyspline.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-582)

Source: [tinyspline.h:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1310) · [LMX adapter: math.lm2:39468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39468) · [tinyspline.h:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1319) · [LMX adapter: math.lm2:39468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_bd316808e8f29b56"></a>
## `ts_deboornet_len_points`

Returns the length of the point array of `net.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose length of the point array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_len_points ( const tsDeBoorNet * net )
```

**Result:** The length of the point array of `net.`

**Call shape [`ts_deboornet_len_points`](../math.lm2#L39413):**

```lm2
math\spline\tinyspline\ts_deboornet_len_points(input_net)
```

<a id="worked-capi_bd316808e8f29b56"></a>
**LMX example · `ts_deboornet_len_points`**

Compare the result of `ts_deboornet_len_points` with a threshold of 16, including the boundary.

```lm2
size_t: measured := math\spline\tinyspline\ts_deboornet_len_points(net)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [tinyspline.c:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-612)

Source: [tinyspline.h:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1370) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1379) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_82f91564951781e9"></a>
## `ts_deboornet_len_result`

Returns the length of the result array of `net.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose length of the result array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_len_result ( const tsDeBoorNet * net )
```

**Result:** The length of the result array of `net.`

**Call shape [`ts_deboornet_len_result`](../math.lm2#L39420):**

```lm2
math\spline\tinyspline\ts_deboornet_len_result(input_net)
```

<a id="worked-capi_82f91564951781e9"></a>
**LMX example · `ts_deboornet_len_result`**

Compare the result of `ts_deboornet_len_result` with a threshold of 16, including the boundary.

```lm2
size_t: measured := math\spline\tinyspline\ts_deboornet_len_result(net)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [tinyspline.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-649)

Source: [tinyspline.h:1440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1440) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1449) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b9943cd4b522823b"></a>
## `ts_deboornet_move`

Moves the ownership of the data of `src` to `dest.` After calling this function, the data of `src` points to NULL. Does not release the data of \p dest. `src` and `dest` can be the same instance (in this case, the data of src remains).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@tsDeBoorNet` | [out] The net whose data is moved to `dest.` |
| `dest` | `@tsDeBoorNet` | [out] The net that receives the data of `src.` |

```c
void TINYSPLINE_API ts_deboornet_move ( tsDeBoorNet * src , tsDeBoorNet * dest )
```

**Native result:** `void`.

**Call shape [`ts_deboornet_move`](../math.lm2#L39519):**

```lm2
math\spline\tinyspline\ts_deboornet_move(input_src input_dest)
```

**C implementation:** [tinyspline.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-752)

Source: [tinyspline.h:1566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1566) · [LMX adapter: math.lm2:39511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39511) · [tinyspline.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1578) · [LMX adapter: math.lm2:39511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_327a15fa40419f0a"></a>
## `ts_deboornet_multiplicity`

Returns the multiplicity of the knot of `net.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose multiplicity is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_multiplicity ( const tsDeBoorNet * net )
```

**Result:** The multiplicity of the knot of `net.`

**Call shape [`ts_deboornet_multiplicity`](../math.lm2#L39427):**

```lm2
math\spline\tinyspline\ts_deboornet_multiplicity(input_net)
```

**C implementation:** [tinyspline.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-594)

Source: [tinyspline.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1332) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1341) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_9dea3e64d3857fc3"></a>
## `ts_deboornet_num_insertions`

Returns the number of insertion that were necessary to evaluate the knot of net.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose number of insertions of its knot is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_insertions ( const tsDeBoorNet * net )
```

**Result:** The number of insertions that were necessary to evaluate the knot of \p
net.

**Call shape [`ts_deboornet_num_insertions`](../math.lm2#L39434):**

```lm2
math\spline\tinyspline\ts_deboornet_num_insertions(input_net)
```

**C implementation:** [tinyspline.c:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-600)

Source: [tinyspline.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1343) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1354) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_af70ee10e6bb6d9a"></a>
## `ts_deboornet_num_points`

Returns the number of points of `net.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose number of points is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_points ( const tsDeBoorNet * net )
```

**Result:** The number of points of `net.`

**Call shape [`ts_deboornet_num_points`](../math.lm2#L39441):**

```lm2
math\spline\tinyspline\ts_deboornet_num_points(input_net)
```

**C implementation:** [tinyspline.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-619)

Source: [tinyspline.h:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1381) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1390) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ae9eb1c9b5d8f34f"></a>
## `ts_deboornet_num_result`

Returns the number of points in the result array of `net` (1 <= num_result <= 2).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose number of points in the result array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_result ( const tsDeBoorNet * net )
```

**Result:** The number of points in the result array of `net.`

**Call shape [`ts_deboornet_num_result`](../math.lm2#L39448):**

```lm2
math\spline\tinyspline\ts_deboornet_num_result(input_net)
```

**C implementation:** [tinyspline.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-656)

Source: [tinyspline.h:1451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1451) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1461) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_21321713ff2d87ff"></a>
## `ts_deboornet_points`

Returns a deep copy of the points of `net.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose points are read. |
| `points` | `@@tsReal` | [out] The output array. `Note`: It is the responsibility of the client to release the allocated memory after use. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_points ( const tsDeBoorNet * net , tsReal * * points , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_deboornet_points`](../math.lm2#L38788):**

```lm2
math\spline\tinyspline\ts_deboornet_points(input_net input_points input_status)
```

**C implementation:** [tinyspline.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-637)

Source: [tinyspline.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1420) · [LMX adapter: math.lm2:38776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38776) · [tinyspline.h:1436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1436) · [LMX adapter: math.lm2:38776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38776)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4ca3b621019c8fb2"></a>
## `ts_deboornet_points_ptr`

Returns the pointer to the point array of `net.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `net.` To obtain a copy of the points of `net`, use ::ts_deboornet_points.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose pointer to the point array is returned. |

**LMX result type:** `const: @tsReal`.

```c
const tsReal TINYSPLINE_API * ts_deboornet_points_ptr ( const tsDeBoorNet * net )
```

**Result:** Pointer to the point array of `net.`

**Call shape [`ts_deboornet_points_ptr`](../math.lm2#L39377):**

```lm2
math\spline\tinyspline\ts_deboornet_points_ptr(input_net)
```

**C implementation:** [tinyspline.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-631)

Source: [tinyspline.h:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1404) · [LMX adapter: math.lm2:39367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39367) · [tinyspline.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1418) · [LMX adapter: math.lm2:39367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_12a3d0efd1a73671"></a>
## `ts_deboornet_result`

Returns a deep copy of the result of `net.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose result is read. |
| `result` | `@@tsReal` | [out] The output array. `Note`: It is the responsibility of the client to release the allocated memory after use. |
| `status` | `@tsStatus` | [out] The status of this function. May be NULL. |

**LMX result type:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_result ( const tsDeBoorNet * net , tsReal * * result , tsStatus * status )
```

**Result:** TS_SUCCESS
On success.
TS_MALLOC
If allocating memory failed.

**Call shape [`ts_deboornet_result`](../math.lm2#L38804):**

```lm2
math\spline\tinyspline\ts_deboornet_result(input_net input_result input_status)
```

**C implementation:** [tinyspline.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-674)

Source: [tinyspline.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1491) · [LMX adapter: math.lm2:38792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38792) · [tinyspline.h:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1507) · [LMX adapter: math.lm2:38792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38792)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ee9a252266b30df6"></a>
## `ts_deboornet_result_ptr`

Returns the pointer to the result array of `net.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `net.` To obtain a copy of the result of `net`, use ::ts_deboornet_result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose pointer to the result array is returned. |

**LMX result type:** `const: @tsReal`.

```c
const tsReal TINYSPLINE_API * ts_deboornet_result_ptr ( const tsDeBoorNet * net )
```

**Result:** Pointer to the result array of `net.`

**Call shape [`ts_deboornet_result_ptr`](../math.lm2#L39387):**

```lm2
math\spline\tinyspline\ts_deboornet_result_ptr(input_net)
```

**C implementation:** [tinyspline.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-668)

Source: [tinyspline.h:1475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1475) · [LMX adapter: math.lm2:39367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39367) · [tinyspline.h:1489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1489) · [LMX adapter: math.lm2:39367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_1fd79a9387494c7a"></a>
## `ts_deboornet_sof_points`

Returns the size of the point array of `net.` This function may be useful when copying points using `memcpy` or `memmove.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose size of the point array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_sof_points ( const tsDeBoorNet * net )
```

**Result:** The size of the point array of `net.`

**Call shape [`ts_deboornet_sof_points`](../math.lm2#L39456):**

```lm2
math\spline\tinyspline\ts_deboornet_sof_points(input_net)
```

**C implementation:** [tinyspline.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-625)

Source: [tinyspline.h:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1392) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1402) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5b523ea906c4d164"></a>
## `ts_deboornet_sof_result`

Returns the size of the result array of `net.` This function may be useful when copying results using `memcpy` or `memmove.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `net` | `const: @tsDeBoorNet` | [in] The net whose size of the result array is read. |

**LMX result type:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_sof_result ( const tsDeBoorNet * net )
```

**Result:** TS_SUCCESS
The size of the result array of `net.`

**Call shape [`ts_deboornet_sof_result`](../math.lm2#L39464):**

```lm2
math\spline\tinyspline\ts_deboornet_sof_result(input_net)
```

**C implementation:** [tinyspline.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-662)

Source: [tinyspline.h:1463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1463) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391) · [tinyspline.h:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-1473) · [LMX adapter: math.lm2:39391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_11cf973f7a63348a"></a>
## `ts_distance`

Returns the euclidean distance of the points `x` and `y.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] First point. |
| `y` | `const: @tsReal` | [in] Second point. |
| `dim` | `size_t` | [in] Dimensionality of `x` and `y.` |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_distance ( const tsReal * x , const tsReal * y , size_t dim )
```

**Result:** The euclidean distance of the points `x` and `y.`

**Call shape [`ts_distance`](../math.lm2#L38868):**

```lm2
math\spline\tinyspline\ts_distance(input_x input_y input_dim)
```

**C implementation:** [tinyspline.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3466)

Source: [tinyspline.h:3090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3090) · [LMX adapter: math.lm2:38858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38858) · [tinyspline.h:3103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3103) · [LMX adapter: math.lm2:38858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38858)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_469ec2746db6e862"></a>
## `ts_knots_equal`

Returns whether the knots `x` and `y` are equal with respect to the epsilon environment ::TS_KNOT_EPSILON (i.e., their distance is <u>less</u> than ::TS_KNOT_EPSILON).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `tsReal` | [in] First knot. |
| `y` | `tsReal` | [in] Second knot. |

**LMX result type:** `int`.

```c
int TINYSPLINE_API ts_knots_equal ( tsReal x , tsReal y )
```

**Result:** 1
If `x` and `y` are equal.
0
If `x` and `y` are not equal.

**Call shape [`ts_knots_equal`](../math.lm2#L39605):**

```lm2
math\spline\tinyspline\ts_knots_equal(input_x input_y)
```

<a id="worked-capi_469ec2746db6e862"></a>
**LMX example · `ts_knots_equal`**

Compare the result of `ts_knots_equal` with a reference value `expected` of the same type.

```lm2
int:
    observed := math\spline\tinyspline\ts_knots_equal(x y)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tinyspline.c:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3451)

Source: [tinyspline.h:3057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3057) · [LMX adapter: math.lm2:39596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39596) · [tinyspline.h:3072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-3072) · [LMX adapter: math.lm2:39596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39596)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_923e11b4323d2be7"></a>
## `ts_vec2_init`

Initializes vector `out` with `x` and `y.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `tsReal` | [in] The x value. |
| `y` | `tsReal` | [in] The y value. |

```c
void TINYSPLINE_API ts_vec2_init ( tsReal * out , tsReal x , tsReal y )
```

**Native result:** `void`.

**Call shape [`ts_vec2_init`](../math.lm2#L39203):**

```lm2
math\spline\tinyspline\ts_vec2_init(input_out input_x input_y)
```

<details>
<summary>Details from the library documentation</summary>

out has dimensionality `2.`

pre:

</details>

**C implementation:** [tinyspline.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3148)

Source: [tinyspline.h:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2646) · [LMX adapter: math.lm2:39195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39195) · [tinyspline.h:2659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2659) · [LMX adapter: math.lm2:39195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39195)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_71da2152710458bf"></a>
## `ts_vec2_set`

Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `2`). If `dim` is less than \c 2, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `2`) are ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `const: @tsReal` | [in] Vector to read the values from. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |

```c
void TINYSPLINE_API ts_vec2_set ( tsReal * out , const tsReal * x , size_t dim )
```

**Native result:** `void`.

**Call shape [`ts_vec2_set`](../math.lm2#L39156):**

```lm2
math\spline\tinyspline\ts_vec2_set(input_out input_x input_dim)
```

<details>
<summary>Details from the library documentation</summary>

out has dimensionality `2.`

pre:

</details>

**C implementation:** [tinyspline.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3181)

Source: [tinyspline.h:2706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2706) · [LMX adapter: math.lm2:39145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39145) · [tinyspline.h:2722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2722) · [LMX adapter: math.lm2:39145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39145)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8519118d6296158d"></a>
## `ts_vec3_cross`

Computes the cross product (also known as vector product or directed area product) of the vectors `x` and `y.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] First vector. |
| `y` | `const: @tsReal` | [in] Second vector. |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x` or `y`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec3_cross ( const tsReal * x , const tsReal * y , tsReal * out )
```

**Native result:** `void`.

**Call shape [`ts_vec3_cross`](../math.lm2#L38833):**

```lm2
math\spline\tinyspline\ts_vec3_cross(input_x input_y input_out)
```

<details>
<summary>Details from the library documentation</summary>

pre: `x` and `y` have dimensionality `3.`

</details>

**C implementation:** [tinyspline.c:3278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3278)

Source: [tinyspline.h:2854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2854) · [LMX adapter: math.lm2:38825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38825) · [tinyspline.h:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2868) · [LMX adapter: math.lm2:38825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38825)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f378123879926c64"></a>
## `ts_vec3_init`

Initializes vector `out` with `x`, `y`, and `z.`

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

**Native result:** `void`.

**Call shape [`ts_vec3_init`](../math.lm2#L39217):**

```lm2
math\spline\tinyspline\ts_vec3_init(input_out input_x input_y input_z)
```

<details>
<summary>Details from the library documentation</summary>

out has dimensionality `3.`

pre:

</details>

**C implementation:** [tinyspline.c:3157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3157)

Source: [tinyspline.h:2663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2663) · [LMX adapter: math.lm2:39208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39208) · [tinyspline.h:2678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2678) · [LMX adapter: math.lm2:39208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39208)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8a20ae5ad8133ebe"></a>
## `ts_vec3_set`

Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `3`). If `dim` is less than \c 3, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `3`) are ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `const: @tsReal` | [in] Vector to read the values from. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |

```c
void TINYSPLINE_API ts_vec3_set ( tsReal * out , const tsReal * x , size_t dim )
```

**Native result:** `void`.

**Call shape [`ts_vec3_set`](../math.lm2#L39166):**

```lm2
math\spline\tinyspline\ts_vec3_set(input_out input_x input_dim)
```

<details>
<summary>Details from the library documentation</summary>

out has dimensionality `3.`

pre:

</details>

**C implementation:** [tinyspline.c:3192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3192)

Source: [tinyspline.h:2726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2726) · [LMX adapter: math.lm2:39145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39145) · [tinyspline.h:2742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2742) · [LMX adapter: math.lm2:39145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39145)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_dbe6ab8567f68cdb"></a>
## `ts_vec4_init`

Initializes vector `out` with `x`, `y`, `z`, and `w.`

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

**Native result:** `void`.

**Call shape [`ts_vec4_init`](../math.lm2#L39232):**

```lm2
math\spline\tinyspline\ts_vec4_init(input_out input_x input_y input_z input_w)
```

<details>
<summary>Details from the library documentation</summary>

out has dimensionality `4.`

pre:

</details>

**C implementation:** [tinyspline.c:3168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3168)

Source: [tinyspline.h:2683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2683) · [LMX adapter: math.lm2:39222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39222) · [tinyspline.h:2700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2700) · [LMX adapter: math.lm2:39222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39222)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5b2487291c05da22"></a>
## `ts_vec4_set`

Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `4`). If `dim` is less than \c 4, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `4`) are ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@tsReal` | [out] Target vector. |
| `x` | `const: @tsReal` | [in] Vector to read the values from. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |

```c
void TINYSPLINE_API ts_vec4_set ( tsReal * out , const tsReal * x , size_t dim )
```

**Native result:** `void`.

**Call shape [`ts_vec4_set`](../math.lm2#L39176):**

```lm2
math\spline\tinyspline\ts_vec4_set(input_out input_x input_dim)
```

<details>
<summary>Details from the library documentation</summary>

out has dimensionality `4.`

pre:

</details>

**C implementation:** [tinyspline.c:3203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3203)

Source: [tinyspline.h:2746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2746) · [LMX adapter: math.lm2:39145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39145) · [tinyspline.h:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2762) · [LMX adapter: math.lm2:39145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39145)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b3777778aa982c37"></a>
## `ts_vec_add`

Adds vector `y` to vector `x` and stores the result in vector `out.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] First vector. |
| `y` | `const: @tsReal` | [in] Second vector. |
| `dim` | `size_t` | [in] Dimensionality of `x`, `y`, and `out.` |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x` or `y`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec_add ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )
```

**Native result:** `void`.

**Call shape [`ts_vec_add`](../math.lm2#L38892):**

```lm2
math\spline\tinyspline\ts_vec_add(input_x input_y input_dim input_out)
```

**C implementation:** [tinyspline.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3214)

Source: [tinyspline.h:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2766) · [LMX adapter: math.lm2:38882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38882) · [tinyspline.h:2780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2780) · [LMX adapter: math.lm2:38882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38882)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_2cf94013f85c7b9c"></a>
## `ts_vec_angle`

Computes the angle in degrees between the vectors `x` and `y.` The angle returned is unsigned, that is, the smaller of the two possible angles is computed. The nullable parameter `buf` servers as a buffer in case `x` or y (or both) are not normalized. If `buf` is `NULL`, it is expected that x and `y` are already normalized. If `buf` is not `NULL`, a storage twice the size of `dim` is expected in which the normalized vectors of `x` and `y` are stored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] First vector. |
| `y` | `const: @tsReal` | [in] Second vector. |
| `buf` | `@tsReal` | [out] A buffer in which the normalized vectors of `x` and \y are stored. If |
| `dim` | `size_t` | [in] Dimensionality of `x` and `y.` |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_angle ( const tsReal * x , const tsReal * y , tsReal * buf , size_t dim )
```

**Result:** The angle between `x` and \y with <tt>0.0 <= angle <= 180.0</tt>.

**Call shape [`ts_vec_angle`](../math.lm2#L38853):**

```lm2
math\spline\tinyspline\ts_vec_angle(input_x input_y input_buf input_dim)
```

<details>
<summary>Details from the library documentation</summary>

buf is either `NULL` or has length <tt>2 * dim</tt>.
NULL, it is expected that `x` and `y` are already normalized.

pre:

</details>

**C implementation:** [tinyspline.c:3253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3253)

Source: [tinyspline.h:2825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2825) · [LMX adapter: math.lm2:38838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38838) · [tinyspline.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2849) · [LMX adapter: math.lm2:38838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38838)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ad6807bb3254aaed"></a>
## `ts_vec_dot`

Computes the dot product (also known as scalar product) of the vectors `x` and `y.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] First vector. |
| `y` | `const: @tsReal` | [in] Second vector. |
| `dim` | `size_t` | [in] Dimensionality of `x` and `y.` |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_dot ( const tsReal * x , const tsReal * y , size_t dim )
```

**Result:** The dot product of `x` and \y.

**Call shape [`ts_vec_dot`](../math.lm2#L38877):**

```lm2
math\spline\tinyspline\ts_vec_dot(input_x input_y input_dim)
```

<a id="worked-capi_ad6807bb3254aaed"></a>
**LMX example · `ts_vec_dot`**

Collect the inputs of `ts_vec_dot` in one method description.

```lm2
ReadTsVecDot:
    const: @math\spline\tinyspline\tsReal: x
    const: @math\spline\tinyspline\tsReal: y
    size_t: dim
    return: math\spline\tinyspline\tsReal
    run:
        return: math\spline\tinyspline\ts_vec_dot(x y dim)
```

Calling `run` yields a `tsReal` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

0 if `dim` is `0.`

post:

</details>

**C implementation:** [tinyspline.c:3241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3241)

Source: [tinyspline.h:2805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2805) · [LMX adapter: math.lm2:38858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38858) · [tinyspline.h:2821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2821) · [LMX adapter: math.lm2:38858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38858)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f9d257dbf8abb87c"></a>
## `ts_vec_mag`

Determines the length of vector `x.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] A vector. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |

**LMX result type:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_mag ( const tsReal * x , size_t dim )
```

**Native result:** `tsReal`.

**Call shape [`ts_vec_mag`](../math.lm2#L38984):**

```lm2
math\spline\tinyspline\ts_vec_mag(input_x input_dim)
```

<details>
<summary>Details from the library documentation</summary>

0 if `dim` is `0.`

post:

</details>

**C implementation:** [tinyspline.c:3307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3307)

Source: [tinyspline.h:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2891) · [LMX adapter: math.lm2:38976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38976) · [tinyspline.h:2902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2902) · [LMX adapter: math.lm2:38976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38976)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4cf8935b54fa8dfb"></a>
## `ts_vec_mul`

Multiplies vector `x` with scalar `val` and stores the result in vector \p out.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] A vector. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |
| `val` | `tsReal` | [in] Scalar value. |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec_mul ( const tsReal * x , size_t dim , tsReal val , tsReal * out )
```

**Native result:** `void`.

**Call shape [`ts_vec_mul`](../math.lm2#L39070):**

```lm2
math\spline\tinyspline\ts_vec_mul(input_x input_dim input_val input_out)
```

**C implementation:** [tinyspline.c:3318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3318)

Source: [tinyspline.h:2905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2905) · [LMX adapter: math.lm2:39059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39059) · [tinyspline.h:2920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2920) · [LMX adapter: math.lm2:39059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39059)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_36c6b931971c960a"></a>
## `ts_vec_norm`

Normalizes vector `x.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] A vector. |
| `dim` | `size_t` | [in] Dimensionality of `x.` |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec_norm ( const tsReal * x , size_t dim , tsReal * out )
```

**Native result:** `void`.

**Call shape [`ts_vec_norm`](../math.lm2#L38998):**

```lm2
math\spline\tinyspline\ts_vec_norm(input_x input_dim input_out)
```

<details>
<summary>Details from the library documentation</summary>

0 if the length of `x` (see ::ts_vec_mag) is less than
::TS_LENGTH_ZERO.

post:

</details>

**C implementation:** [tinyspline.c:3292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3292)

Source: [tinyspline.h:2872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2872) · [LMX adapter: math.lm2:38989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38989) · [tinyspline.h:2887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2887) · [LMX adapter: math.lm2:38989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38989)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_17a52aac4cc7c273"></a>
## `ts_vec_sub`

Subtracts vector `y` from vector `x` and stores the result in vector \p out.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @tsReal` | [in] First vector. |
| `y` | `const: @tsReal` | [in] Second vector. |
| `dim` | `size_t` | [in] Dimensionality of `x`, `y`, and `out.` |
| `out` | `@tsReal` | [out] Result vector. Can be same as `x` or `y`, i.e., the result can be stored in-place. |

```c
void TINYSPLINE_API ts_vec_sub ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )
```

**Native result:** `void`.

**Call shape [`ts_vec_sub`](../math.lm2#L38901):**

```lm2
math\spline\tinyspline\ts_vec_sub(input_x input_y input_dim input_out)
```

**C implementation:** [tinyspline.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3225)

Source: [tinyspline.h:2785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2785) · [LMX adapter: math.lm2:38882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38882) · [tinyspline.h:2800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=en#line-2800) · [LMX adapter: math.lm2:38882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-38882)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)
