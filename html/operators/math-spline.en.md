# Splines

Splines — the TinySpline library.

[All operator groups](../operators.en.md)

Group: `math\spline`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| TinySpline | [Help](../../docs/core_catalog/bindings/base_tinyspline.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_tinyspline.lm3) | [Catalog](../../docs/core_catalog/catalog/base_tinyspline.lmx) |

## Contents

- [Spline evaluation](#purpose-evaluation)
- [Derivatives and integrals](#purpose-derivatives)
- [Knots and control points](#purpose-knots)
- [Spline construction and properties](#purpose-construction)

<a id="purpose-evaluation"></a>
## Spline evaluation

- [`math\spline\ts_bspline_bisect`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L66) — Tries to find a point P on spline such that:
- [`math\spline\ts_bspline_control_point_at_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L69)
- [`math\spline\ts_bspline_elevate_degree`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L77) — Elevates the degree of spline by amount and stores the result in elevated.
- [`math\spline\ts_bspline_eval`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L79) — Evaluates spline at knot and stores the result (see ::tsDeBoorNet) in net.
- [`math\spline\ts_bspline_eval_all`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L80)
- [`math\spline\ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L84) — Interpolates a piecewise cubic spline by translating the given catmull-rom control points into a sequence of bezier curves.
- [`math\spline\ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L85) — Interpolates a cubic spline with natural end conditions.
- [`math\spline\ts_bspline_knot_at`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L87)
- [`math\spline\ts_bspline_sample`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L100) — Generates a sequence of num different knots, passes this sequence to ::ts_bspline_eval_all, and stores the resultant points in points.
- [`math\spline\ts_bspline_set_control_point_at`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L102) — Sets the control point of spline at index.
- [`math\spline\ts_bspline_set_knot_at`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L104) — Sets the knot of spline at index.

<a id="purpose-derivatives"></a>
## Derivatives and integrals

- [`math\spline\ts_bspline_derive`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L74)

<a id="purpose-knots"></a>
## Knots and control points

- [`math\spline\ts_bspline_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L70)
- [`math\spline\ts_bspline_control_points_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L71)
- [`math\spline\ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L78) — Short-cut function for ::ts_chord_lengths_equidistant_knot_seq.
- [`math\spline\ts_bspline_insert_knot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L83) — Inserts knot num times into the knot vector of spline.
- [`math\spline\ts_bspline_knots`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L88)
- [`math\spline\ts_bspline_knots_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L89)
- [`math\spline\ts_bspline_len_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L90)
- [`math\spline\ts_bspline_new_with_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L95) — Creates a new spline with given control points (varargs) and stores the result in spline.
- [`math\spline\ts_bspline_num_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L96)
- [`math\spline\ts_bspline_num_knots`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L97)
- [`math\spline\ts_bspline_set_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L103) — Sets the control points of spline.
- [`math\spline\ts_bspline_set_knots`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L105) — Sets the knots of spline.
- [`math\spline\ts_bspline_set_knots_varargs`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L106) — Sets the knots of spline supplied as varargs.
- [`math\spline\ts_bspline_sof_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L107)
- [`math\spline\ts_bspline_sof_knots`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L108)
- [`math\spline\ts_bspline_split`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L109) — Splits spline at knot.
- [`math\spline\ts_bspline_to_beziers`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L112) — Decomposes spline into a sequence of Bezier curves by splitting it at each internal knot.
- [`math\spline\ts_bspline_uniform_knot_seq`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L114) — Generates a sequence of num knots with uniform distribution.
- [`math\spline\ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L115) — Generates a sequence of num_knot_seq knots with equidistant distribution.
- [`math\spline\ts_chord_lengths_length_to_knot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L116) — Maps len to a knot, k, such that ts_bspline_eval(..., k ...) yields a point whose length, with respect to knots[0], is close to len.
- [`math\spline\ts_chord_lengths_t_to_knot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L117) — Same as ::ts_chord_lengths_length_to_knot, except that this function takes a chord length parameter, t, with domain [0, 1] (clamped), which indicates the to be evaluated relative proportion of the total length (lengths[num-1]).
- [`math\spline\ts_deboornet_knot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L123)
- [`math\spline\ts_deboornet_len_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L124)
- [`math\spline\ts_deboornet_num_insertions`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L128)
- [`math\spline\ts_deboornet_num_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L129)
- [`math\spline\ts_deboornet_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L131)
- [`math\spline\ts_deboornet_points_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L132)
- [`math\spline\ts_deboornet_sof_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L135)
- [`math\spline\ts_knots_equal`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L138)

<a id="purpose-construction"></a>
## Spline construction and properties

- [`math\spline\ts_arr_fill`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L64) — Fills the given array arr with val.
- [`math\spline\ts_bspline_align`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L65) — Modifies the splines s1 and s2 such that they have same degree and number of control points/knots (without modifying the shape of s1 and s2).
- [`math\spline\ts_bspline_chord_lengths`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L67)
- [`math\spline\ts_bspline_compute_rmf`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L68) — Computes a sequence of three-dimensional frames (see ::tsFrame) for the spline spline.
- [`math\spline\ts_bspline_copy`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L72) — Creates a deep copy of src and stores the copied data in dest. src and dest can be the same instance.
- [`math\spline\ts_bspline_degree`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L73)
- [`math\spline\ts_bspline_dimension`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L75)
- [`math\spline\ts_bspline_domain`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L76)
- [`math\spline\ts_bspline_free`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L81) — Releases the data of spline.
- [`math\spline\ts_bspline_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L82) — Creates a new spline whose data points to NULL.
- [`math\spline\ts_bspline_is_closed`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L86) — Checks whether the distance of the endpoints of spline is less than or equal to epsilon for the first 'ts_bspline_degree - 1' derivatives (starting with the zeroth derivative).
- [`math\spline\ts_bspline_load`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L91) — Loads spline from a JSON ASCII file.
- [`math\spline\ts_bspline_morph`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L92)
- [`math\spline\ts_bspline_move`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L93) — Moves the ownership of the data of src to dest.
- [`math\spline\ts_bspline_new`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L94) — Creates a new spline and stores the result in spline.
- [`math\spline\ts_bspline_order`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L98)
- [`math\spline\ts_bspline_parse_json`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L99) — Parses json and stores the result in spline.
- [`math\spline\ts_bspline_save`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L101) — Saves spline as JSON ASCII file.
- [`math\spline\ts_bspline_sub_spline`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L110) — Extracts a sub-spline from spline with respect to the given domain [knot0, knot1].
- [`math\spline\ts_bspline_tension`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L111) — Straightens the control points of spline according to beta (0 yields a line connecting the first and the last control point; 1 keeps the original shape).
- [`math\spline\ts_bspline_to_json`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L113) — Serializes spline to a null-terminated JSON string and stores the result in json.
- [`math\spline\ts_deboornet_copy`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L118) — Creates a deep copy of src and stores the copied data in dest. src and dest can be the same instance.
- [`math\spline\ts_deboornet_dimension`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L119)
- [`math\spline\ts_deboornet_free`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L120) — Releases the data of net.
- [`math\spline\ts_deboornet_index`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L121)
- [`math\spline\ts_deboornet_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L122) — Creates a new net whose data points to NULL.
- [`math\spline\ts_deboornet_len_result`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L125)
- [`math\spline\ts_deboornet_move`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L126) — Moves the ownership of the data of src to dest.
- [`math\spline\ts_deboornet_multiplicity`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L127)
- [`math\spline\ts_deboornet_num_result`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L130)
- [`math\spline\ts_deboornet_result`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L133)
- [`math\spline\ts_deboornet_result_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L134)
- [`math\spline\ts_deboornet_sof_result`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L136)
- [`math\spline\ts_distance`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L137)
- [`math\spline\ts_vec2_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L139) — Initializes vector out with x and y.
- [`math\spline\ts_vec2_set`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L140) — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 2).
- [`math\spline\ts_vec3_cross`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L141) — Computes the cross product (also known as vector product or directed area product) of the vectors x and y.
- [`math\spline\ts_vec3_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L142) — Initializes vector out with x, y, and z.
- [`math\spline\ts_vec3_set`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L143) — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 3).
- [`math\spline\ts_vec4_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L144) — Initializes vector out with x, y, z, and w.
- [`math\spline\ts_vec4_set`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L145) — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 4).
- [`math\spline\ts_vec_add`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L146) — Adds vector y to vector x and stores the result in vector out.
- [`math\spline\ts_vec_angle`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L147) — Computes the angle in degrees between the vectors x and y.
- [`math\spline\ts_vec_dot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L148) — Computes the dot product (also known as scalar product) of the vectors x and y.
- [`math\spline\ts_vec_mag`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L149) — Determines the length of vector x.
- [`math\spline\ts_vec_mul`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L150) — Multiplies vector x with scalar val and stores the result in vector out.
- [`math\spline\ts_vec_norm`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L151)
- [`math\spline\ts_vec_sub`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L152) — Subtracts vector y from vector x and stores the result in vector out.

<a id="example-capi_b9568333041150bd"></a>
### Example: `math\spline\ts_bspline_degree`

Read the degree of a prepared cubic spline.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_tinyspline\capi_b9568333041150bd(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `spline` | A successfully constructed tsBSpline with 4 control points, dimension 2, degree 3 and clamped knots. |

Conditions of this example:

- Construct the valid spline with ts_bspline_new and retain it through the query; free it with ts_bspline_free afterward.

The example check expects: `3`.

[Example and result check](../../docs/core_catalog/bindings/base_tinyspline.help.lmx)

[All operator groups](../operators.en.md)
