# Splines

Splines — the TinySpline library.

[All operator groups](../operators.en.md)

Group: `math\spline`.

A spline is defined by degree, dimension, knots and control points. Create or interpolate the spline before evaluating values and derivatives; an evaluation-result object is released separately from the spline itself.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| TinySpline | [Help](../../docs/core_catalog/bindings/base_tinyspline.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_tinyspline.lm3) | B-spline construction, evaluation and knot/control-point operations. |

## Contents

- [Spline evaluation](#purpose-evaluation)
- [Derivatives](#purpose-derivatives)
- [Knots and control points](#purpose-knots)
- [Spline construction and properties](#purpose-construction)

<a id="purpose-evaluation"></a>
## Spline evaluation

Evaluation uses a parameter within the spline's domain. A single point, a parameter set and arc-length sampling provide different ways to obtain results.

- `math\spline\ts_bspline_bisect` — Tries to find a point P on spline such that:
- `math\spline\ts_bspline_eval` — Evaluates spline at knot and stores the result (see ::tsDeBoorNet) in net.
- `math\spline\ts_bspline_eval_all`
- `math\spline\ts_bspline_knot_at`
- `math\spline\ts_bspline_sample` — Generates a sequence of num different knots, passes this sequence to ::ts_bspline_eval_all, and stores the resultant points in points.

<a id="purpose-derivatives"></a>
## Derivatives

- `math\spline\ts_bspline_derive`

<a id="purpose-knots"></a>
## Knots and control points

Knots divide the parameter domain into spans, while control points determine the curve's shape. Knot insertion and control-point modification are distinct operations on the spline representation.


<a id="family-spline"></a>
### Spline operations

- `math\spline\ts_bspline_set_knot_at` — Sets the knot of spline at index.
- `math\spline\ts_bspline_set_control_point_at` — Sets the control point of spline at index.
- `math\spline\ts_bspline_control_point_at_ptr`
- `math\spline\ts_bspline_control_points`
- `math\spline\ts_bspline_control_points_ptr`
- `math\spline\ts_bspline_equidistant_knot_seq` — Short-cut function for ::ts_chord_lengths_equidistant_knot_seq.
- `math\spline\ts_bspline_insert_knot` — Inserts knot num times into the knot vector of spline.
- `math\spline\ts_bspline_knots`
- `math\spline\ts_bspline_knots_ptr`
- `math\spline\ts_bspline_len_control_points`
- `math\spline\ts_bspline_new_with_control_points` — Creates a new spline with given control points (varargs) and stores the result in spline.
- `math\spline\ts_bspline_num_control_points`
- `math\spline\ts_bspline_num_knots`
- `math\spline\ts_bspline_set_control_points` — Sets the control points of spline.
- `math\spline\ts_bspline_set_knots` — Sets the knots of spline.
- `math\spline\ts_bspline_set_knots_varargs` — Sets the knots of spline supplied as varargs.
- `math\spline\ts_bspline_sof_control_points`
- `math\spline\ts_bspline_sof_knots`
- `math\spline\ts_bspline_split` — Splits spline at knot.
- `math\spline\ts_bspline_to_beziers` — Decomposes spline into a sequence of Bezier curves by splitting it at each internal knot.
- `math\spline\ts_bspline_uniform_knot_seq` — Generates a sequence of num knots with uniform distribution.


<a id="family-numeric-helper"></a>
### Numeric supporting operations

- `math\spline\ts_chord_lengths_equidistant_knot_seq` — Generates a sequence of num_knot_seq knots with equidistant distribution.
- `math\spline\ts_chord_lengths_length_to_knot` — Maps len to a knot, k, such that ts_bspline_eval(..., k ...) yields a point whose length, with respect to knots[0], is close to len.
- `math\spline\ts_chord_lengths_t_to_knot` — Same as ::ts_chord_lengths_length_to_knot, except that this function takes a chord length parameter, t, with domain [0, 1] (clamped), which indicates the to be evaluated relative proportion of the total length (lengths[num-1]).
- `math\spline\ts_knots_equal`


<a id="family-evaluation"></a>
### Spline evaluation result

- `math\spline\ts_deboornet_knot`
- `math\spline\ts_deboornet_len_points`
- `math\spline\ts_deboornet_num_insertions`
- `math\spline\ts_deboornet_num_points`
- `math\spline\ts_deboornet_points`
- `math\spline\ts_deboornet_points_ptr`
- `math\spline\ts_deboornet_sof_points`


<a id="purpose-construction"></a>
## Spline construction and properties


<a id="family-spline-2"></a>
### Spline operations

- `math\spline\ts_bspline_interpolate_cubic_natural` — Interpolates a cubic spline with natural end conditions.
- `math\spline\ts_bspline_interpolate_catmull_rom` — Interpolates a piecewise cubic spline by translating the given catmull-rom control points into a sequence of bezier curves.
- `math\spline\ts_bspline_elevate_degree` — Elevates the degree of spline by amount and stores the result in elevated.
- `math\spline\ts_bspline_align` — Modifies the splines s1 and s2 such that they have same degree and number of control points/knots (without modifying the shape of s1 and s2).
- `math\spline\ts_bspline_chord_lengths`
- `math\spline\ts_bspline_compute_rmf` — Computes a sequence of three-dimensional frames (see ::tsFrame) for the spline spline.
- `math\spline\ts_bspline_copy` — Creates a deep copy of src and stores the copied data in dest. src and dest can be the same instance.
- `math\spline\ts_bspline_degree`
- `math\spline\ts_bspline_dimension`
- `math\spline\ts_bspline_domain`
- `math\spline\ts_bspline_free` — Releases the data of spline.
- `math\spline\ts_bspline_init` — Creates a new spline whose data points to NULL.
- `math\spline\ts_bspline_is_closed` — Checks whether the distance of the endpoints of spline is less than or equal to epsilon for the first 'ts_bspline_degree - 1' derivatives (starting with the zeroth derivative).
- `math\spline\ts_bspline_load` — Loads spline from a JSON ASCII file.
- `math\spline\ts_bspline_morph`
- `math\spline\ts_bspline_move` — Moves the ownership of the data of src to dest.
- `math\spline\ts_bspline_new` — Creates a new spline and stores the result in spline.
- `math\spline\ts_bspline_order`
- `math\spline\ts_bspline_parse_json` — Parses json and stores the result in spline.
- `math\spline\ts_bspline_save` — Saves spline as JSON ASCII file.
- `math\spline\ts_bspline_sub_spline` — Extracts a sub-spline from spline with respect to the given domain [knot0, knot1].
- `math\spline\ts_bspline_tension` — Straightens the control points of spline according to beta (0 yields a line connecting the first and the last control point; 1 keeps the original shape).
- `math\spline\ts_bspline_to_json` — Serializes spline to a null-terminated JSON string and stores the result in json.

<a id="example-capi_b9568333041150bd"></a>
#### Example: `math\spline\ts_bspline_degree`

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

[LMX example](../../docs/core_catalog/bindings/base_tinyspline.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/base_tinyspline.help.lmx#L61)


<a id="family-numeric-helper-2"></a>
### Numeric supporting operations

- `math\spline\ts_arr_fill` — Fills the given array arr with val.
- `math\spline\ts_distance`
- `math\spline\ts_vec2_init` — Initializes vector out with x and y.
- `math\spline\ts_vec2_set` — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 2).
- `math\spline\ts_vec3_cross` — Computes the cross product (also known as vector product or directed area product) of the vectors x and y.
- `math\spline\ts_vec3_init` — Initializes vector out with x, y, and z.
- `math\spline\ts_vec3_set` — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 3).
- `math\spline\ts_vec4_init` — Initializes vector out with x, y, z, and w.
- `math\spline\ts_vec4_set` — Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 4).
- `math\spline\ts_vec_add` — Adds vector y to vector x and stores the result in vector out.
- `math\spline\ts_vec_angle` — Computes the angle in degrees between the vectors x and y.
- `math\spline\ts_vec_dot` — Computes the dot product (also known as scalar product) of the vectors x and y.
- `math\spline\ts_vec_mag` — Determines the length of vector x.
- `math\spline\ts_vec_mul` — Multiplies vector x with scalar val and stores the result in vector out.
- `math\spline\ts_vec_norm`
- `math\spline\ts_vec_sub` — Subtracts vector y from vector x and stores the result in vector out.


<a id="family-evaluation-2"></a>
### Spline evaluation result

- `math\spline\ts_deboornet_copy` — Creates a deep copy of src and stores the copied data in dest. src and dest can be the same instance.
- `math\spline\ts_deboornet_dimension`
- `math\spline\ts_deboornet_free` — Releases the data of net.
- `math\spline\ts_deboornet_index`
- `math\spline\ts_deboornet_init` — Creates a new net whose data points to NULL.
- `math\spline\ts_deboornet_len_result`
- `math\spline\ts_deboornet_move` — Moves the ownership of the data of src to dest.
- `math\spline\ts_deboornet_multiplicity`
- `math\spline\ts_deboornet_num_result`
- `math\spline\ts_deboornet_result`
- `math\spline\ts_deboornet_result_ptr`
- `math\spline\ts_deboornet_sof_result`


[All operator groups](../operators.en.md)
