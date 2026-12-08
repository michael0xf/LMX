# Splines

Splines — the TinySpline library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\spline`.

A spline is defined by degree, dimension, knots and control points. Create or interpolate the spline before evaluating values and derivatives; an evaluation-result object is released separately from the spline itself.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| TinySpline | [Help](../../docs/core_catalog/bindings/base_tinyspline.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L38376) | B-spline construction, evaluation and knot/control-point operations. |

## Contents

- [Spline evaluation](#purpose-evaluation)
- [Derivatives](#purpose-derivatives)
- [Knots and control points](#purpose-knots)
- [Spline construction and properties](#purpose-construction)

<a id="purpose-evaluation"></a>
## Spline evaluation

Evaluation uses a parameter within the spline's domain. A single point, a parameter set and arc-length sampling provide different ways to obtain results.

| Arguments | Meaning and use |
| --- | --- |
| `spline` | Spline containing control points, knots, degree and dimension. |
| `knot`, `knots`, `num` | Evaluation parameter or array of num parameters in the knot domain. |
| `net`, `points`, `actual_num` | De Boor result or evaluated-point array and actual point count. |
| `index`, `value`, `epsilon`, `persnickety`, `ascending`, `max_iter` | Coordinate and search target, tolerance, monotonic direction and search stopping conditions. |
| `status` | Destination for error code and message. |

- [`math\spline\ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L38971)

  Tries to find a point P on `spline` such that:

  **Result:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If the dimension of the control points of `spline` <= `index.`
  TS_NO_RESULT
  If `persnickety` is enabled (!= 0) and there is no point P satisfying
  the distance condition.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L38971):**

  ```lm2
  math\spline\tinyspline\ts_bspline_bisect(input_spline input_value input_epsilon input_persnickety input_index input_ascending input_max_iter input_net input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1419)

  Source: [tinyspline.h:1817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1817) · [tinyspline.h:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1873)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_a837e2c0527b211c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L38913)

  Evaluates `spline` at `knot` and stores the result (see ::tsDeBoorNet) in net.

  **Result:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at `knot.`
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L38913):**

  ```lm2
  math\spline\tinyspline\ts_bspline_eval(input_spline input_knot input_net input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1338)

  Source: [tinyspline.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1721) · [tinyspline.h:1741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1741)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_37afc99e7f92c7fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L38566)

  Evaluates `spline` at each knot in `knots` and stores the evaluated points (see ::ts_deboornet_result) in `points.` If `knots` contains one or more knots where `spline` is discontinuous at, only the first point of the corresponding evaluation result is taken. After calling this function \p points contains exactly \code num * ts_bspline_dimension(spline) \endcode values.

  **Result:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at one of the knot values in `us.`
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L38566):**

  ```lm2
  math\spline\tinyspline\ts_bspline_eval_all(input_spline input_knots input_num input_points input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1356)

  Source: [tinyspline.h:1746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1746) · [tinyspline.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1777)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_a0ea985dde9d99b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L38762)

  Returns the knot of `spline` at `index.`

  **Result:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If `index` is out of range.

  **Call shape [`ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L38762):**

  ```lm2
  math\spline\tinyspline\ts_bspline_knot_at(input_spline input_index input_knot input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-294)

  Source: [tinyspline.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L960) · [tinyspline.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L977)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_5170e724aa0e6df2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L38729)

  Generates a sequence of `num` different knots, passes this sequence to ::ts_bspline_eval_all, and stores the resultant points in `points.` The sequence of knots is generated using ::ts_bspline_uniform_knot_seq. If \p num is 0, the default value `100` is used as fallback.

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L38729):**

  ```lm2
  math\spline\tinyspline\ts_bspline_sample(input_spline input_num input_points input_actual_num input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1393)

  Source: [tinyspline.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1783) · [tinyspline.h:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1811)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_fac91a60d66a3c93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="purpose-derivatives"></a>
## Derivatives

| Arguments | Meaning and use |
| --- | --- |
| `spline`, `n` | Input spline and derivative order. |
| `epsilon` | Tolerance for coincident point/knot checks. |
| `deriv`, `status` | Output derivative spline and detailed status. |

- [`math\spline\ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L38832)

  Returns the `n`'th derivative of `spline` as ::tsBSpline instance. The derivative of a spline `s` of degree `d` (`d` > 0) with `m` control points and `n` knots is another spline `s`' of degree `d`-1 with `m`-1 control points and `n`-2 knots, defined over `s` as:

  **Result:** TS_SUCCESS
  On success.
  TS_UNDERIVABLE
  If `spline` is discontinuous at an internal knot and the distance
  between the corresponding points is greater than `epsilon.`
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L38832):**

  ```lm2
  math\spline\tinyspline\ts_bspline_derive(input_spline input_n input_epsilon input_deriv input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1988)

  Source: [tinyspline.h:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2175) · [tinyspline.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2228)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_cc7b674cff9a5f6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="purpose-knots"></a>
## Knots and control points

Knots divide the parameter domain into spans, while control points determine the curve's shape. Knot insertion and control-point modification are distinct operations on the spline representation.


<a id="family-spline"></a>
### Spline operations

| Arguments | Meaning and use |
| --- | --- |
| `spline` | Spline to inspect/modify, copy source/destination or two splines to combine. |
| `ctrlp`, `num_control_points`, `dimension` | Control/interpolation points and their count; each point contains `dimension` coordinates. |
| `knots`, `knot`, `knot0`, `knot1`, `index`, `num`, `degree`, `type` | Knots and indices, insertion count, degree and knot arrangement type. |
| `result`, `split`, `beziers` | Destination for the new spline/result of the selected transformation. |
| `status` | File/JSON representation and detailed operation status. |

- [`math\spline\ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L39376)

  Sets the knot of `spline` at `index.`

  **Result:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If `index` is out of range.
  TS_KNOTS_DECR
  If setting the knot at `index` results in a decreasing knot vector.
  TS_MULTIPLICITY
  If setting the knot at `index` results in a knot vector containing

  **Call shape [`ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L39376):**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_knot_at(input_spline input_index input_knot input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-368)

  Source: [tinyspline.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1039) · [tinyspline.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1061)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_af9820033ee8c061).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L39356)

  Sets the control point of `spline` at `index.` Creates a deep copy of ctrlp.

  **Result:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If `index` is out of range.

  **Call shape [`ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L39356):**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_control_point_at(input_spline input_index input_ctrlp input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-247)

  Source: [tinyspline.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L874) · [tinyspline.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L894)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_82a94117953eb0b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L38707)

  Returns the pointer to the control point of `spline` at `index.` Note that the type of the out parameter `ctrlp` is `const` for a reason. Clients should only read the returned array. When suppressing the constness of \p ctrlp and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of \p spline. If one of the control points of a spline needs to be changed, use ::ts_bspline_set_control_points to copy the new control point to the spline.

  **Result:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If `index` is out of range.

  **Call shape [`ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L38707):**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_point_at_ptr(input_spline input_index input_ctrlp input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-220)

  Source: [tinyspline.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L827) · [tinyspline.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L850)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_e19fa71767afcd8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L38624)

  Returns a deep copy of the control points of `spline.`

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L38624):**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_points(input_spline input_ctrlp input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-208)

  Source: [tinyspline.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L807) · [tinyspline.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L823)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_6f87a8888e8bc9cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L39534)

  Returns the pointer to the control point array of `spline.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `spline.` If the control points of a spline need to be changed, use ::ts_bspline_control_points to obtain a copy of the control point array and ::ts_bspline_set_control_points to copy the changed values back to the spline.

  **Result:** Pointer to the control point array of `spline.`

  **Call shape [`ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L39534):**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_points_ptr(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-202)

  Source: [tinyspline.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L789) · [tinyspline.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L805)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_84de9b6415bcccab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38784)

  Short-cut function for ::ts_chord_lengths_equidistant_knot_seq. The ordering of the parameters (in particular, `num_samples` after `knots`) is aligned to ::ts_bspline_uniform_knot_seq so that it is easier for users to replace one call with the other.

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Call shape [`ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38784):**

  ```lm2
  math\spline\tinyspline\ts_bspline_equidistant_knot_seq(input_spline input_num input_knots input_num_samples input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1896)

  Source: [tinyspline.h:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2094) · [tinyspline.h:2119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_3187c083f3c9565d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L38939)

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

  **Call shape [`ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L38939):**

  ```lm2
  math\spline\tinyspline\ts_bspline_insert_knot(input_spline input_knot input_num input_result input_k input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2211)

  Source: [tinyspline.h:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2234) · [tinyspline.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2264)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0e97972d6b897f17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L38640)

  Returns a deep copy of the knots of `spline.`

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L38640):**

  ```lm2
  math\spline\tinyspline\ts_bspline_knots(input_spline input_knots input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-282)

  Source: [tinyspline.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L940) · [tinyspline.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L956)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_522631c370b9ea3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L39543)

  Returns the pointer to the knot vector of `spline.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `spline.` If the knot vector of a spline needs to be changed, use ::ts_bspline_knots to obtain a copy of the knot vector and ::ts_bspline_set_knots to copy the changed values back to the spline.

  **Result:** Pointer to the knot vector of `spline.`

  **Call shape [`ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L39543):**

  ```lm2
  math\spline\tinyspline\ts_bspline_knots_ptr(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-276)

  Source: [tinyspline.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L922) · [tinyspline.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L938)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d4dc7982c5ac9af7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L39569)

  Returns the length of the control point array of `spline.`

  **Result:** The length of the control point array of `spline.`

  **Call shape [`ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L39569):**

  ```lm2
  math\spline\tinyspline\ts_bspline_len_control_points(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-183)

  Source: [tinyspline.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L755) · [tinyspline.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L764)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_e52f4f9af1a708ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_new_with_control_points`](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_24c2519de7526684)

  Creates a new spline with given control points (varargs) and stores the result in `spline.` As all splines have at least one control point (with minimum dimensionality one), the first component of the first control point has a named parameter. Note that, by design of varargs in C, the last named parameter must not be float. Thus, `first` is of type double instead of ::tsReal.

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

  **C implementation:** [tinyspline.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-511)

  Source: [tinyspline.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1133) · [tinyspline.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1170)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_24c2519de7526684).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L39576)

  Returns the number of control points of `spline.`

  **Result:** The number of control points of `spline.`

  **Call shape [`ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L39576):**

  ```lm2
  math\spline\tinyspline\ts_bspline_num_control_points(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-190)

  Source: [tinyspline.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L766) · [tinyspline.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L775)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7b197ea5261c1951).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L39583)

  Returns the number of knots of `spline.`

  **Result:** The number of knots of `spline.`

  **Call shape [`ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L39583):**

  ```lm2
  math\spline\tinyspline\ts_bspline_num_knots(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-264)

  Source: [tinyspline.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L899) · [tinyspline.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L908)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0e7bd610b395c7f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L39322)

  Sets the control points of `spline.` Creates a deep copy of `ctrlp.`

  **Result:** TS_SUCCESS
  On success.

  **Call shape [`ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L39322):**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_control_points(input_spline input_ctrlp input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-237)

  Source: [tinyspline.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L855) · [tinyspline.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L870)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_6940683127885d1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L39338)

  Sets the knots of `spline.` Creates a deep copy of `knots.`

  **Result:** TS_SUCCESS
  On success.
  TS_KNOTS_DECR
  If the knot vector is decreasing.
  TS_MULTIPLICITY
  If there is a knot with multiplicity > order

  **Call shape [`ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L39338):**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_knots(input_spline input_knots input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-303)

  Source: [tinyspline.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L982) · [tinyspline.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1001)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8c03d25cc10c2567).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_set_knots_varargs`](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d76819be90614b1f)

  Sets the knots of `spline` supplied as varargs. As all splines have at least two knots, the first two knots have a named parameter. Note that, by design of varargs in C, the last named parameter must not be float. Thus, knot1 is of type double instead of ::tsReal.

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.
  TS_KNOTS_DECR
  If the knot vector is decreasing.
  TS_MULTIPLICITY
  If there is a knot with multiplicity > order

  **Call form `ts_bspline_set_knots_varargs`:** variadic arguments require a finite typed specialization

  **C implementation:** [tinyspline.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-338)

  Source: [tinyspline.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1005) · [tinyspline.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1033)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d76819be90614b1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L39598)

  Returns the size of the control point array of `spline.` This function may be useful when copying control points using `memcpy` or `memmove.`

  **Result:** The size of the control point array of `spline.`

  **Call shape [`ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L39598):**

  ```lm2
  math\spline\tinyspline\ts_bspline_sof_control_points(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-196)

  Source: [tinyspline.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L777) · [tinyspline.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L787)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7a6f044689f7e607).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L39606)

  Returns the size of the knot array of `spline.` This function may be useful when copying knots using `memcpy` or `memmove.`

  **Result:** TS_SUCCESS
  The size of the knot array of `spline.`

  **Call shape [`ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L39606):**

  ```lm2
  math\spline\tinyspline\ts_bspline_sof_knots(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-270)

  Source: [tinyspline.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L910) · [tinyspline.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L920)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0c096a11049bf1f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L38874)

  Splits `spline` at `knot.` That is, `knot` is inserted into `spline` \c n times such that the multiplicity of `knot` is equal the spline's order. If `spline` != `split`, the internal state of `spline` is not modified, that is, `split` is a new, independent ::tsBSpline instance.

  **Result:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at `knot.`
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L38874):**

  ```lm2
  math\spline\tinyspline\ts_bspline_split(input_spline input_knot input_split input_k input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2239)

  Source: [tinyspline.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2270) · [tinyspline.h:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_01f096ef287d5061).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L38658)

  Decomposes `spline` into a sequence of Bezier curves by splitting it at each internal knot. If `spline` != `beziers`, the internal state of \p spline is not modified, that is, `beziers` is a new, independent ::tsBSpline instance.

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L38658):**

  ```lm2
  math\spline\tinyspline\ts_bspline_to_beziers(input_spline input_beziers input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2306)

  Source: [tinyspline.h:2368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2368) · [tinyspline.h:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2386)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_916c92613fb4dca3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38744)

  Generates a sequence of `num` knots with uniform distribution. `Uniform` means that consecutive knots in `knots` have the same distance.

  **Call shape [`ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38744):**

  ```lm2
  math\spline\tinyspline\ts_bspline_uniform_knot_seq(input_spline input_num input_knots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1876)

  Source: [tinyspline.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2078) · [tinyspline.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2090)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7da49a458f204949).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="family-numeric-helper"></a>
### Numeric supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `knots`, `lengths`, `num` | Spline parameters, their accumulated lengths and table entry count. |
| `knot`, `len`, `t`, `knot_seq`, `num_knot_seq` | Sought parameter/length or normalized length fraction; output-parameter array and size. |
| `x`, `y`, `status` | Input values to compare and destination for detailed status. |

- [`math\spline\ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L39154)

  Generates a sequence of `num_knot_seq` knots with equidistant distribution. Equidistant means that the points evaluated from consecutive knots in \p knot_seq have the same distance along the spline. This is also known as 'reparametrization by arc length'.

  **Result:** TS_SUCCESS
  On success.
  TS_NO_RESULT
  If `num` is `0.`

  **Call shape [`ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L39154):**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_equidistant_knot_seq(input_knots input_lengths input_num input_num_knot_seq input_knot_seq input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3418)

  Source: [tinyspline.h:3016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3016) · [tinyspline.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3043)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_ff2f536d6bf71f54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L39179)

  Maps `len` to a knot, `k`, such that <tt>ts_bspline_eval(..., k ...)</tt> yields a point whose length, with respect to <tt>knots[0]</tt>, is close to len. Note that `len` is clamped to the domain of `lengths.` The domain of the result, `knot`, is <tt>[knots[0], knots[num-1]]</tt>.

  **Result:** :TS_NO_RESULT if `num` is `0.`

  TS_SUCCESS
  On success.
  TS_NO_RESULT
  If `num` is `0.`

  **Call shape [`ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L39179):**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_length_to_knot(input_knots input_lengths input_num input_len input_knot input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3336)

  Source: [tinyspline.h:2935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2935) · [tinyspline.h:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_41cfd8d301e8c6d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L39204)

  Same as ::ts_chord_lengths_length_to_knot, except that this function takes a chord length parameter, `t`, with domain [0, 1] (clamped), which indicates the to be evaluated relative proportion of the total length (<tt>lengths[num-1]</tt>).

  **Result:** TS_SUCCESS
  On success.
  TS_NO_RESULT
  If `num` is `0.`

  **Call shape [`ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L39204):**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_t_to_knot(input_knots input_lengths input_num input_t input_knot input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3399)

  Source: [tinyspline.h:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2979) · [tinyspline.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3009)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_afc6e9ad862f41c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L39840)

  Returns whether the knots `x` and `y` are equal with respect to the epsilon environment ::TS_KNOT_EPSILON (i.e., their distance is <u>less</u> than ::TS_KNOT_EPSILON).

  **Result:** 1
  If `x` and `y` are equal.
  0
  If `x` and `y` are not equal.

  **Call shape [`ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L39840):**

  ```lm2
  math\spline\tinyspline\ts_knots_equal(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3451)

  Source: [tinyspline.h:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3057) · [tinyspline.h:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3072)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_469ec2746db6e862).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="family-evaluation"></a>
### Spline evaluation result

| Arguments | Meaning and use |
| --- | --- |
| `net` | De Boor result whose dimension, knot, points and evaluated value are read. |
| `points` | Copy destination or result array. `_ptr` forms return internal storage; copying getters allocate a separate array. |
| `status` | Destination for error code and message. |

- [`math\spline\ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L39719)

  Returns the knot (sometimes also referred to as `u` or `t`) of `net.`

  **Result:** The knot of `net.`

  **Call shape [`ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L39719):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_knot(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-582)

  Source: [tinyspline.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1310) · [tinyspline.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1319)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_c8ff36c353804dc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L39657)

  Returns the length of the point array of `net.`

  **Result:** The length of the point array of `net.`

  **Call shape [`ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L39657):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_len_points(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-612)

  Source: [tinyspline.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1370) · [tinyspline.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1379)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_bd316808e8f29b56).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L39678)

  Returns the number of insertion that were necessary to evaluate the knot of net.

  **Result:** The number of insertions that were necessary to evaluate the knot of \p
  net.

  **Call shape [`ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L39678):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_insertions(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-600)

  Source: [tinyspline.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1343) · [tinyspline.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1354)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_9dea3e64d3857fc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L39685)

  Returns the number of points of `net.`

  **Result:** The number of points of `net.`

  **Call shape [`ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L39685):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_points(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-619)

  Source: [tinyspline.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1381) · [tinyspline.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1390)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_af70ee10e6bb6d9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L39013)

  Returns a deep copy of the points of `net.`

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L39013):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_points(input_net input_points input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-637)

  Source: [tinyspline.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1420) · [tinyspline.h:1436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_21321713ff2d87ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L39621)

  Returns the pointer to the point array of `net.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `net.` To obtain a copy of the points of `net`, use ::ts_deboornet_points.

  **Result:** Pointer to the point array of `net.`

  **Call shape [`ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L39621):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_points_ptr(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-631)

  Source: [tinyspline.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1404) · [tinyspline.h:1418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_4ca3b621019c8fb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L39700)

  Returns the size of the point array of `net.` This function may be useful when copying points using `memcpy` or `memmove.`

  **Result:** The size of the point array of `net.`

  **Call shape [`ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L39700):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_sof_points(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-625)

  Source: [tinyspline.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1392) · [tinyspline.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1402)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_1fd79a9387494c7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="purpose-construction"></a>
## Spline construction and properties


<a id="family-spline-2"></a>
### Spline operations

| Arguments | Meaning and use |
| --- | --- |
| `spline`, `src`, `dest`, `s1`, `s2` | Spline to inspect/modify, copy source/destination or two splines to combine. |
| `points`, `num_control_points`, `num_points`, `dimension` | Control/interpolation points and their count; each point contains `dimension` coordinates. |
| `knots`, `knot0`, `knot1`, `num`, `degree`, `type` | Knots and indices, insertion count, degree and knot arrangement type. |
| `elevated`, `out` | Destination for the new spline/result of the selected transformation. |
| `epsilon`, `alpha`, `amount` | Tolerance, interpolation parameter or change amount, as used by the operation. |
| `path`, `json`, `status` | File/JSON representation and detailed operation status. |

- [`math\spline\ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L39253)

  Interpolates a cubic spline with natural end conditions. For more details see:

  **Result:** TS_SUCCESS
  On success.
  TS_DIM_ZERO
  If `dimension` is 0.
  TS_NUM_POINTS
  If `num_points` is 0.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L39253):**

  ```lm2
  math\spline\tinyspline\ts_bspline_interpolate_cubic_natural(input_points input_num_points input_dimension input_spline input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-946)

  Source: [tinyspline.h:1604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1604) · [tinyspline.h:1645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1645)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_22bf8697fa005b0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L39290)

  Interpolates a piecewise cubic spline by translating the given catmull-rom control points into a sequence of bezier curves. In order to avoid division by zero, successive control points with distance less than or equal to \p epsilon are filtered out. If the resultant sequence contains only a single point, a cubic point (i.e., a spline with four times the same control point) is created. Optionally, the first and last control point can be specified (see `first` and `last`).

  **Result:** TS_SUCCESS
  On success.
  TS_DIM_ZERO
  If `dimension` is 0.
  TS_NUM_POINTS
  If `num_points` is 0.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L39290):**

  ```lm2
  math\spline\tinyspline\ts_bspline_interpolate_catmull_rom(input_points input_num_points input_dimension input_alpha input_first input_last input_epsilon input_spline input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1036)

  Source: [tinyspline.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1651) · [tinyspline.h:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1702)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_894237e6d03e2d01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L38809)

  Elevates the degree of `spline` by `amount` and stores the result in elevated. If `spline` != `elevated`, the internal state of `spline` is not modified, that is, `elevated` is a new, independent ::tsBSpline instance.

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Call shape [`ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L38809):**

  ```lm2
  math\spline\tinyspline\ts_bspline_elevate_degree(input_spline input_amount input_epsilon input_elevated input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2377)

  Source: [tinyspline.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2390) · [tinyspline.h:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d523bff22a06794d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L38490)

  Modifies the splines `s1` and `s2` such that they have same degree and number of control points/knots (without modifying the shape of `s1` and s2). The resulting splines are stored in `s1_out` and `s2_out.` If s1 != `s1_out`, the internal state of `s1` is not modified, that is, s1_out is a new, independent ::tsBSpline instance. The same is true for s2 and `s2_out.`

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Call shape [`ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L38490):**

  ```lm2
  math\spline\tinyspline\ts_bspline_align(input_s1 input_s2 input_epsilon input_s1_out input_s2_out input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2630)

  Source: [tinyspline.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2424) · [tinyspline.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7b6db2ab32a288d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L38591)

  Computes the cumulative chord lengths of the points of the given knots. Note that the first length (i.e., <tt>lengths[0]</tt>) is always `0`, even if the minimum of the domain of `spline` is less than the first knot (i.e., <tt>knots[0]</tt>). Also, the returned lengths may be inaccurate if `spline` is discontinuous (i.e., the multiplicity of one of the interior knots is equal to the order of spline) with unequal evaluation points---in such case only the first result of the evaluation is included in the calculation.

  **Result:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at one of the knots in `knots.`
  TS_KNOTS_DECR
  If `knots` is not monotonically increasing.
  TS_MALLOC
  If memory allocation failed.

  **Call shape [`ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L38591):**

  ```lm2
  math\spline\tinyspline\ts_bspline_chord_lengths(input_spline input_knots input_num input_lengths input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1691)

  Source: [tinyspline.h:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2005) · [tinyspline.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_c5e2a8abe1aefce7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L38543)

  Computes a sequence of three-dimensional frames (see ::tsFrame) for the spline `spline.` The position of the frames corresponds to the knots in \p knots. The implementation is based on:

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Call shape [`ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L38543):**

  ```lm2
  math\spline\tinyspline\ts_bspline_compute_rmf(input_spline input_knots input_num input_has_first_normal input_frames input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1537)

  Source: [tinyspline.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1922) · [tinyspline.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1998)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b32bba86cf117101).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L38673)

  Creates a deep copy of `src` and stores the copied data in `dest.` `src` and `dest` can be the same instance.

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L38673):**

  ```lm2
  math\spline\tinyspline\ts_bspline_copy(input_src input_dest input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-544)

  Source: [tinyspline.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1179) · [tinyspline.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0eae1124a01e6d90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L39554)

  Returns the degree of `spline.`

  **Result:** The degree of `spline.`

  **Call shape [`ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L39554):**

  ```lm2
  math\spline\tinyspline\ts_bspline_degree(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-165)

  Source: [tinyspline.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L720) · [tinyspline.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L729)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b9568333041150bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L39562)

  Returns the dimensionality of `spline`, that is, the number of components of its control points (::ts_bspline_control_points). One-dimensional splines are possible, albeit their benefit might be questionable.

  **Result:** The dimension of `spline` (>= 1).

  **Call shape [`ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L39562):**

  ```lm2
  math\spline\tinyspline\ts_bspline_dimension(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-177)

  Source: [tinyspline.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L742) · [tinyspline.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8404a984ba4244d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L38687)

  Returns the domain of `spline.`

  **Call shape [`ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L38687):**

  ```lm2
  math\spline\tinyspline\ts_bspline_domain(input_spline input_min input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1482)

  Source: [tinyspline.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1883) · [tinyspline.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1894)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_72e6f7af0c67fd49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L39729)

  Releases the data of `spline.` After calling this function, the data of \p spline points to NULL.

  **Call shape [`ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L39729):**

  ```lm2
  math\spline\tinyspline\ts_bspline_free(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-568)

  Source: [tinyspline.h:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1217) · [tinyspline.h:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8657027055ba7ff5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L39509)

  Creates a new spline whose data points to NULL.

  **Result:** A new spline whose data points to NULL.

  **Call shape [`ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L39509):**

  ```lm2
  math\spline\tinyspline\ts_bspline_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tinyspline.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-401)

  Source: [tinyspline.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1089) · [tinyspline.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1096)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_f4652f5971a4ed11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L38851)

  Checks whether the distance of the endpoints of `spline` is less than or equal to `epsilon` for the first 'ts_bspline_degree - 1' derivatives (starting with the zeroth derivative).

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L38851):**

  ```lm2
  math\spline\tinyspline\ts_bspline_is_closed(input_spline input_epsilon input_closed input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1493)

  Source: [tinyspline.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1898) · [tinyspline.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_a4d026b7b3872551).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L38445)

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

  **Call shape [`ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L38445):**

  ```lm2
  math\spline\tinyspline\ts_bspline_load(input_path input_spline input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3112)

  Source: [tinyspline.h:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2597) · [tinyspline.h:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d30a210085c3ff5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L38517)

  Interpolates between `origin` and `target` with respect to the time parameter `t` (domain: [0, 1]; clamped if necessary). The resulting spline is stored in `out.` Because it is to be expected that this function is called several times in a row (e.g., to have a smooth transition from one spline to another), memory for `out` is allocated only if it points to NULL or if it has to be enlarged to store the result of the interpolation (which can only happen if `origin` or `target`---or both---have been changed since the last call). This way, this function can be used as follows:

  **Result:** [out] TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Call shape [`ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L38517):**

  ```lm2
  math\spline\tinyspline\ts_bspline_morph(input_origin input_target input_t input_epsilon input_out input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:2730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2730)

  Source: [tinyspline.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2461) · [tinyspline.h:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2504)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_1c956098b7f6f2cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L39742)

  Moves the ownership of the data of `src` to `dest.` After calling this function, the data of `src` points to NULL. Does not release the data of \p dest. `src` and `dest` can be the same instance (in this case, the data of src remains).

  **Call shape [`ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L39742):**

  ```lm2
  math\spline\tinyspline\ts_bspline_move(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-559)

  Source: [tinyspline.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1202) · [tinyspline.h:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1214)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_503dc6452e631239).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L39498)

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

  **Call shape [`ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L39498):**

  ```lm2
  math\spline\tinyspline\ts_bspline_new(input_num_control_points input_dimension input_degree input_type input_spline input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-459)

  Source: [tinyspline.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1098) · [tinyspline.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_9764fc9f72f28155).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L39590)

  Returns the order (degree + 1) of `spline.`

  **Result:** The order of `spline.`

  **Call shape [`ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L39590):**

  ```lm2
  math\spline\tinyspline\ts_bspline_order(input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-171)

  Source: [tinyspline.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L731) · [tinyspline.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_69578d70d1f9f4d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L38425)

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

  **Call shape [`ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L38425):**

  ```lm2
  math\spline\tinyspline\ts_bspline_parse_json(input_json input_spline input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3074)

  Source: [tinyspline.h:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2542) · [tinyspline.h:2572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2572)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_c87a34de1164300d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L38462)

  Saves `spline` as JSON ASCII file.

  **Result:** TS_SUCCESS
  On success.
  TS_IO_ERROR
  If an error occurred while saving `spline.`
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L38462):**

  ```lm2
  math\spline\tinyspline\ts_bspline_save(input_spline input_path input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3096)

  Source: [tinyspline.h:2576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2576) · [tinyspline.h:2593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2593)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_204054b3e0e0b02f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L38996)

  Extracts a sub-spline from `spline` with respect to the given domain <tt>[knot0, knot1]</tt>. The knots `knot0` and `knot1` must lie within the domain of `spline` and must not be equal according to ::ts_knots_equal. However, `knot0` can be greater than `knot1.` In this case, the control points of the sub-spline are reversed.

  **Result:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at `knot0` or `knot1.`
  TS_NO_RESULT
  If `knot0` and `knot1` are equal according to ::ts_knots_equal.
  TS_MALLOC
  If memory allocation failed.

  **Call shape [`ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L38996):**

  ```lm2
  math\spline\tinyspline\ts_bspline_sub_spline(input_spline input_knot0 input_knot1 input_sub input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-1743)

  Source: [tinyspline.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2043) · [tinyspline.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2072)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_cba29c1ba89ed05a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L38894)

  Straightens the control points of `spline` according to `beta` (0 yields a line connecting the first and the last control point; 1 keeps the original shape). The value of `beta` is clamped to [0, 1]. If `spline` != `out`, the internal state of `spline` is not modified, that is, `out` is a new, independent ::tsBSpline instance.

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L38894):**

  ```lm2
  math\spline\tinyspline\ts_bspline_tension(input_spline input_beta input_out input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-2273)

  Source: [tinyspline.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2300) · [tinyspline.h:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7f3c3fef0d0b83dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L38607)

  Serializes `spline` to a null-terminated JSON string and stores the result in `json.`

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L38607):**

  ```lm2
  math\spline\tinyspline\ts_bspline_to_json(input_spline input_json input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3058)

  Source: [tinyspline.h:2522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2522) · [tinyspline.h:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b989097404b3469d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="example-capi_b9568333041150bd"></a>
#### Call template: `math\spline\ts_bspline_degree`

Read the degree of a prepared cubic spline.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @math\spline\tinyspline\const_tsBSpline: spline
        return: size_t
        run:
            return: math\spline\ts_bspline_degree(spline)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `spline` | A successfully constructed tsBSpline with 4 control points, dimension 2, degree 3 and clamped knots. |

Conditions of this example:

- Construct the valid spline with ts_bspline_new and retain it through the query; free it with ts_bspline_free afterward.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/base_tinyspline.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/base_tinyspline.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="family-numeric-helper-2"></a>
### Numeric supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `dim` | Vectors of dim coordinates for distances, normalization and interpolation. |
| `out` | Result array of dim coordinates. |
| `val`, `w` | Scalar multiplier or weight for the selected vector operation. |
| `arr`, `num`, `buf` | Numeric array, its length and the auxiliary operation’s output buffer. |

- [`math\spline\ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L39426)

  Fills the given array `arr` with `val.`

  **Call shape [`ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L39426):**

  ```lm2
  math\spline\tinyspline\ts_arr_fill(input_arr input_num input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3457)

  Source: [tinyspline.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3075) · [tinyspline.h:3086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_aefed93ad97c6831).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_distance`](../../docs/core_catalog/bindings/math.lm2#L39096)

  Returns the euclidean distance of the points `x` and `y.`

  **Result:** The euclidean distance of the points `x` and `y.`

  **Call shape [`ts_distance`](../../docs/core_catalog/bindings/math.lm2#L39096):**

  ```lm2
  math\spline\tinyspline\ts_distance(input_x input_y input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3466)

  Source: [tinyspline.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3090) · [tinyspline.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_11cf973f7a63348a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L39440)

  Initializes vector `out` with `x` and `y.`

  **Call shape [`ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L39440):**

  ```lm2
  math\spline\tinyspline\ts_vec2_init(input_out input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3148)

  Source: [tinyspline.h:2646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2646) · [tinyspline.h:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2659)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_923e11b4323d2be7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L39392)

  Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `2`). If `dim` is less than \c 2, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `2`) are ignored.

  **Call shape [`ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L39392):**

  ```lm2
  math\spline\tinyspline\ts_vec2_set(input_out input_x input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3181)

  Source: [tinyspline.h:2706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2706) · [tinyspline.h:2722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_71da2152710458bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L39059)

  Computes the cross product (also known as vector product or directed area product) of the vectors `x` and `y.`

  **Call shape [`ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L39059):**

  ```lm2
  math\spline\tinyspline\ts_vec3_cross(input_x input_y input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3278)

  Source: [tinyspline.h:2854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2854) · [tinyspline.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8519118d6296158d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L39456)

  Initializes vector `out` with `x`, `y`, and `z.`

  **Call shape [`ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L39456):**

  ```lm2
  math\spline\tinyspline\ts_vec3_init(input_out input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3157)

  Source: [tinyspline.h:2663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2663) · [tinyspline.h:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2678)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_f378123879926c64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L39402)

  Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `3`). If `dim` is less than \c 3, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `3`) are ignored.

  **Call shape [`ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L39402):**

  ```lm2
  math\spline\tinyspline\ts_vec3_set(input_out input_x input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3192)

  Source: [tinyspline.h:2726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2726) · [tinyspline.h:2742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2742)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8a20ae5ad8133ebe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L39474)

  Initializes vector `out` with `x`, `y`, `z`, and `w.`

  **Call shape [`ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L39474):**

  ```lm2
  math\spline\tinyspline\ts_vec4_init(input_out input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3168)

  Source: [tinyspline.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2683) · [tinyspline.h:2700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2700)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_dbe6ab8567f68cdb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L39412)

  Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `4`). If `dim` is less than \c 4, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `4`) are ignored.

  **Call shape [`ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L39412):**

  ```lm2
  math\spline\tinyspline\ts_vec4_set(input_out input_x input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3203)

  Source: [tinyspline.h:2746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2746) · [tinyspline.h:2762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2762)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_5b2487291c05da22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L39121)

  Adds vector `y` to vector `x` and stores the result in vector `out.`

  **Call shape [`ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L39121):**

  ```lm2
  math\spline\tinyspline\ts_vec_add(input_x input_y input_dim input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3214)

  Source: [tinyspline.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2766) · [tinyspline.h:2780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b3777778aa982c37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L39080)

  Computes the angle in degrees between the vectors `x` and `y.` The angle returned is unsigned, that is, the smaller of the two possible angles is computed. The nullable parameter `buf` servers as a buffer in case `x` or y (or both) are not normalized. If `buf` is `NULL`, it is expected that x and `y` are already normalized. If `buf` is not `NULL`, a storage twice the size of `dim` is expected in which the normalized vectors of `x` and `y` are stored.

  **Result:** The angle between `x` and \y with <tt>0.0 <= angle <= 180.0</tt>.

  **Call shape [`ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L39080):**

  ```lm2
  math\spline\tinyspline\ts_vec_angle(input_x input_y input_buf input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3253)

  Source: [tinyspline.h:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2825) · [tinyspline.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2849)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_2cf94013f85c7b9c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L39105)

  Computes the dot product (also known as scalar product) of the vectors `x` and `y.`

  **Result:** The dot product of `x` and \y.

  **Call shape [`ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L39105):**

  ```lm2
  math\spline\tinyspline\ts_vec_dot(input_x input_y input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3241)

  Source: [tinyspline.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2805) · [tinyspline.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2821)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_ad6807bb3254aaed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L39217)

  Determines the length of vector `x.`

  **Call shape [`ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L39217):**

  ```lm2
  math\spline\tinyspline\ts_vec_mag(input_x input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3307)

  Source: [tinyspline.h:2891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2891) · [tinyspline.h:2902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_f9d257dbf8abb87c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L39306)

  Multiplies vector `x` with scalar `val` and stores the result in vector \p out.

  **Call shape [`ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L39306):**

  ```lm2
  math\spline\tinyspline\ts_vec_mul(input_x input_dim input_val input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3318)

  Source: [tinyspline.h:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2905) · [tinyspline.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2920)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_4cf8935b54fa8dfb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L39231)

  Normalizes vector `x.`

  **Call shape [`ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L39231):**

  ```lm2
  math\spline\tinyspline\ts_vec_norm(input_x input_dim input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3292)

  Source: [tinyspline.h:2872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2872) · [tinyspline.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2887)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_36c6b931971c960a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L39130)

  Subtracts vector `y` from vector `x` and stores the result in vector \p out.

  **Call shape [`ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L39130):**

  ```lm2
  math\spline\tinyspline\ts_vec_sub(input_x input_y input_dim input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-3225)

  Source: [tinyspline.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2785) · [tinyspline.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2800)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_17a52aac4cc7c273).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="family-evaluation-2"></a>
### Spline evaluation result

| Arguments | Meaning and use |
| --- | --- |
| `net`, `src` | De Boor result whose dimension, knot, points and evaluated value are read. |
| `dest`, `result` | Copy destination or result array. `_ptr` forms return internal storage; copying getters allocate a separate array. |
| `status` | Destination for error code and message. |

- [`math\spline\ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L39045)

  Creates a deep copy of `src` and stores the copied data in `dest.` `src` and `dest` can be the same instance.

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L39045):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_copy(input_src input_dest input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-737)

  Source: [tinyspline.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1543) · [tinyspline.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1562)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0226c6eb97a130a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L39643)

  Returns the dimensionality of `net`, that is, the number of components of its points (::ts_deboornet_points) and result (::ts_deboornet_result). One-dimensional nets are possible, albeit their benefit might be questionable.

  **Result:** The dimensionality of `net` (>= 1).

  **Call shape [`ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L39643):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_dimension(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-606)

  Source: [tinyspline.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1356) · [tinyspline.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1368)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_4c3418ee73e68b5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L39752)

  Releases the data of `net.` After calling this function, the data of `net` points to NULL.

  **Call shape [`ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L39752):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_free(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-730)

  Source: [tinyspline.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1581) · [tinyspline.h:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1589)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_c122e749cb3877d8).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L39650)

  Returns the index of the knot of `net.`

  **Result:** The index [u_k, u_k+1) with `u` being the knot of `net.`

  **Call shape [`ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L39650):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_index(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-588)

  Source: [tinyspline.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1321) · [tinyspline.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_89c6be87f7acbfb0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L39519)

  Creates a new net whose data points to NULL.

  **Result:** A new net whose data points to NULL.

  **Call shape [`ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L39519):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tinyspline.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-693)

  Source: [tinyspline.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1534) · [tinyspline.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b573617556259361).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L39664)

  Returns the length of the result array of `net.`

  **Result:** The length of the result array of `net.`

  **Call shape [`ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L39664):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_len_result(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-649)

  Source: [tinyspline.h:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1440) · [tinyspline.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1449)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_82f91564951781e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L39765)

  Moves the ownership of the data of `src` to `dest.` After calling this function, the data of `src` points to NULL. Does not release the data of \p dest. `src` and `dest` can be the same instance (in this case, the data of src remains).

  **Call shape [`ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L39765):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_move(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-752)

  Source: [tinyspline.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1566) · [tinyspline.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b9943cd4b522823b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L39671)

  Returns the multiplicity of the knot of `net.`

  **Result:** The multiplicity of the knot of `net.`

  **Call shape [`ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L39671):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_multiplicity(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-594)

  Source: [tinyspline.h:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1332) · [tinyspline.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1341)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_327a15fa40419f0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L39692)

  Returns the number of points in the result array of `net` (1 <= num_result <= 2).

  **Result:** The number of points in the result array of `net.`

  **Call shape [`ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L39692):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_result(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-656)

  Source: [tinyspline.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1451) · [tinyspline.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1461)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_ae9eb1c9b5d8f34f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L39029)

  Returns a deep copy of the result of `net.`

  **Result:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Call shape [`ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L39029):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_result(input_net input_result input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-674)

  Source: [tinyspline.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1491) · [tinyspline.h:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1507)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_12a3d0efd1a73671).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L39631)

  Returns the pointer to the result array of `net.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `net.` To obtain a copy of the result of `net`, use ::ts_deboornet_result.

  **Result:** Pointer to the result array of `net.`

  **Call shape [`ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L39631):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_result_ptr(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-668)

  Source: [tinyspline.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1475) · [tinyspline.h:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1489)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_ee9a252266b30df6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math\spline\ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L39708)

  Returns the size of the result array of `net.` This function may be useful when copying results using `memcpy` or `memmove.`

  **Result:** TS_SUCCESS
  The size of the result array of `net.`

  **Call shape [`ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L39708):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_sof_result(input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinyspline.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=en#line-662)

  Source: [tinyspline.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1463) · [tinyspline.h:1473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1473)

  [Full method reference](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_5b523ea906c4d164).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline) · [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

[All operator groups](../operators.en.md)
