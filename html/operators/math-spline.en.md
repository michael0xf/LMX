# Splines

Splines — the TinySpline library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\spline`.

A spline is defined by degree, dimension, knots and control points. Create or interpolate the spline before evaluating values and derivatives; an evaluation-result object is released separately from the spline itself.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| TinySpline | [Help](../../docs/core_catalog/bindings/base_tinyspline.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L45058) | B-spline construction, evaluation and knot/control-point operations. |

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

- [`math\spline\ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L45127) — Tries to find a point P on spline such that:
- [`math\spline\ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L45093) — Evaluates spline at knot and stores the result (see ::tsDeBoorNet) in net.
- [`math\spline\ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L45346)
- [`math\spline\ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L45565)
- [`math\spline\ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L45533) — Generates a sequence of num different knots, passes this sequence to ::ts_bspline_eval_all, and stores the resultant points in points.

<a id="purpose-derivatives"></a>
## Derivatives

| Arguments | Meaning and use |
| --- | --- |
| `spline`, `n` | Input spline and derivative order. |
| `epsilon` | Tolerance for coincident point/knot checks. |
| `deriv`, `status` | Output derivative spline and detailed status. |

- [`math\spline\ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L45466)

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

- [`math\spline\ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L45480) — Sets the knot of spline at index.
- [`math\spline\ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L45552) — Sets the control point of spline at index.
- [`math\spline\ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L45547)
- [`math\spline\ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L45883)
- [`math\spline\ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L45809)
- [`math\spline\ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L45580) — Short-cut function for ::ts_chord_lengths_equidistant_knot_seq.
- [`math\spline\ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L45200) — Inserts knot num times into the knot vector of spline.
- [`math\spline\ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L45912)
- [`math\spline\ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L45829)
- [`math\spline\ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L45834)
- [`math\spline\ts_bspline_new_with_control_points`](../../docs/core_catalog/bindings/math.lm2#L45632) — Creates a new spline with given control points (varargs) and stores the result in spline.
- [`math\spline\ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L45839)
- [`math\spline\ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L45844)
- [`math\spline\ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L45888) — Sets the control points of spline.
- [`math\spline\ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L45917) — Sets the knots of spline.
- [`math\spline\ts_bspline_set_knots_varargs`](../../docs/core_catalog/bindings/math.lm2#L45229) — Sets the knots of spline supplied as varargs.
- [`math\spline\ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L45854)
- [`math\spline\ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L45859)
- [`math\spline\ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L45171) — Splits spline at knot.
- [`math\spline\ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L45871) — Decomposes spline into a sequence of Bezier curves by splitting it at each internal knot.
- [`math\spline\ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L45506) — Generates a sequence of num knots with uniform distribution.


<a id="family-numeric-helper"></a>
### Numeric supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `knots`, `lengths`, `num` | Spline parameters, their accumulated lengths and table entry count. |
| `knot`, `len`, `t`, `knot_seq`, `num_knot_seq` | Sought parameter/length or normalized length fraction; output-parameter array and size. |
| `x`, `y`, `status` | Input values to compare and destination for detailed status. |

- [`math\spline\ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L45412) — Generates a sequence of num_knot_seq knots with equidistant distribution.
- [`math\spline\ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L45381) — Maps len to a knot, k, such that ts_bspline_eval(..., k ...) yields a point whose length, with respect to knots[0], is close to len.
- [`math\spline\ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L45396) — Same as ::ts_chord_lengths_length_to_knot, except that this function takes a chord length parameter, t, with domain [0, 1] (clamped), which indicates the to be evaluated relative proportion of the total length (lengths[num-1]).
- [`math\spline\ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L45675)


<a id="family-evaluation"></a>
### Spline evaluation result

| Arguments | Meaning and use |
| --- | --- |
| `net` | De Boor result whose dimension, knot, points and evaluated value are read. |
| `points` | Copy destination or result array. `_ptr` forms return internal storage; copying getters allocate a separate array. |
| `status` | Destination for error code and message. |

- [`math\spline\ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L45713)
- [`math\spline\ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L45718)
- [`math\spline\ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L45733)
- [`math\spline\ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L45738)
- [`math\spline\ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L45775)
- [`math\spline\ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L45748)
- [`math\spline\ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L45758)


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

- [`math\spline\ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L45614) — Interpolates a cubic spline with natural end conditions.
- [`math\spline\ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L45599) — Interpolates a piecewise cubic spline by translating the given catmull-rom control points into a sequence of bezier curves.
- [`math\spline\ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L45452) — Elevates the degree of spline by amount and stores the result in elevated.
- [`math\spline\ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L45245) — Modifies the splines s1 and s2 such that they have same degree and number of control points/knots (without modifying the shape of s1 and s2).
- [`math\spline\ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L45332)
- [`math\spline\ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L45317) — Computes a sequence of three-dimensional frames (see ::tsFrame) for the spline spline.
- [`math\spline\ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L45969) — Creates a deep copy of src and stores the copied data in dest. src and dest can be the same instance.
- [`math\spline\ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L45814)
- [`math\spline\ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L45819)
- [`math\spline\ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L45929)
- [`math\spline\ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L45824) — Releases the data of spline.
- [`math\spline\ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L45658) — Creates a new spline whose data points to NULL.
- [`math\spline\ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L45080) — Checks whether the distance of the endpoints of spline is less than or equal to epsilon for the first 'ts_bspline_degree - 1' derivatives (starting with the zeroth derivative).
- [`math\spline\ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L45799) — Loads spline from a JSON ASCII file.
- [`math\spline\ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L45261)
- [`math\spline\ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L45952) — Moves the ownership of the data of src to dest.
- [`math\spline\ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L45648) — Creates a new spline and stores the result in spline.
- [`math\spline\ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L45849)
- [`math\spline\ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L45688) — Parses json and stores the result in spline.
- [`math\spline\ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L45941) — Saves spline as JSON ASCII file.
- [`math\spline\ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L45108) — Extracts a sub-spline from spline with respect to the given domain [knot0, knot1].
- [`math\spline\ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L45067) — Straightens the control points of spline according to beta (0 yields a line connecting the first and the last control point; 1 keeps the original shape).
- [`math\spline\ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L45900) — Serializes spline to a null-terminated JSON string and stores the result in json.

<a id="example-capi_b9568333041150bd"></a>
#### Example: `math\spline\ts_bspline_degree`

Read the degree of a prepared cubic spline.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: math\spline\tinyspline\prepared\ts_bspline_degree(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `spline` | A successfully constructed tsBSpline with 4 control points, dimension 2, degree 3 and clamped knots. |

Conditions of this example:

- Construct the valid spline with ts_bspline_new and retain it through the query; free it with ts_bspline_free afterward.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/base_tinyspline.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/base_tinyspline.help.lmx#L62)


<a id="family-numeric-helper-2"></a>
### Numeric supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `dim` | Vectors of dim coordinates for distances, normalization and interpolation. |
| `out` | Result array of dim coordinates. |
| `val`, `w` | Scalar multiplier or weight for the selected vector operation. |
| `arr`, `num`, `buf` | Numeric array, its length and the auxiliary operation’s output buffer. |

- [`math\spline\ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L45437) — Fills the given array arr with val.
- [`math\spline\ts_distance`](../../docs/core_catalog/bindings/math.lm2#L45296)
- [`math\spline\ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L45184) — Initializes vector out with x and y.
- [`math\spline\ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L45274) — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 2).
- [`math\spline\ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L45986) — Computes the cross product (also known as vector product or directed area product) of the vectors x and y.
- [`math\spline\ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L45156) — Initializes vector out with x, y, and z.
- [`math\spline\ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L45279) — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 3).
- [`math\spline\ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L45142) — Initializes vector out with x, y, z, and w.
- [`math\spline\ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L45284) — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 4).
- [`math\spline\ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L45360) — Adds vector y to vector x and stores the result in vector out.
- [`math\spline\ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L45214) — Computes the angle in degrees between the vectors x and y.
- [`math\spline\ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L45301) — Computes the dot product (also known as scalar product) of the vectors x and y.
- [`math\spline\ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L45424) — Determines the length of vector x.
- [`math\spline\ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L45493) — Multiplies vector x with scalar val and stores the result in vector out.
- [`math\spline\ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L45518)
- [`math\spline\ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L45365) — Subtracts vector y from vector x and stores the result in vector out.


<a id="family-evaluation-2"></a>
### Spline evaluation result

| Arguments | Meaning and use |
| --- | --- |
| `net`, `src` | De Boor result whose dimension, knot, points and evaluated value are read. |
| `dest`, `result` | Copy destination or result array. `_ptr` forms return internal storage; copying getters allocate a separate array. |
| `status` | Destination for error code and message. |

- [`math\spline\ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L45974) — Creates a deep copy of src and stores the copied data in dest. src and dest can be the same instance.
- [`math\spline\ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L45698)
- [`math\spline\ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L45703) — Releases the data of net.
- [`math\spline\ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L45708)
- [`math\spline\ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L45663) — Creates a new net whose data points to NULL.
- [`math\spline\ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L45723)
- [`math\spline\ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L45957) — Moves the ownership of the data of src to dest.
- [`math\spline\ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L45728)
- [`math\spline\ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L45743)
- [`math\spline\ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L45787)
- [`math\spline\ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L45753)
- [`math\spline\ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L45763)


[All operator groups](../operators.en.md)
