# Curves and interpolation

Curves and interpolation — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

Interpolation computes a value between specified points or states. Linear variants use the segment endpoints; cubic curves additionally use control points or tangents. Easing changes how the interpolation parameter progresses.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-interpolation"></a>
## Curves and interpolation


<a id="family-bezier"></a>
### Bézier and Hermite curves

- `math\linear\glm_bezier`
- `math\linear\glm_decasteljau` — iterative way to solve cubic equation
- `math\linear\glm_hermite`
- `math\linear\glmc_bezier`
- `math\linear\glmc_decasteljau`
- `math\linear\glmc_hermite`


<a id="family-easing"></a>
### Easing the parameter

- `math\linear\glm_ease_back_in`
- `math\linear\glm_ease_back_inout`
- `math\linear\glm_ease_back_out`
- `math\linear\glm_ease_bounce_in`
- `math\linear\glm_ease_bounce_inout`
- `math\linear\glm_ease_bounce_out`
- `math\linear\glm_ease_circ_in`
- `math\linear\glm_ease_circ_inout`
- `math\linear\glm_ease_circ_out`
- `math\linear\glm_ease_cubic_in`
- `math\linear\glm_ease_cubic_inout`
- `math\linear\glm_ease_cubic_out`
- `math\linear\glm_ease_elast_in`
- `math\linear\glm_ease_elast_inout`
- `math\linear\glm_ease_elast_out`
- `math\linear\glm_ease_exp_in`
- `math\linear\glm_ease_exp_inout`
- `math\linear\glm_ease_exp_out`
- `math\linear\glm_ease_linear`
- `math\linear\glm_ease_quad_in`
- `math\linear\glm_ease_quad_inout`
- `math\linear\glm_ease_quad_out`
- `math\linear\glm_ease_quart_in`
- `math\linear\glm_ease_quart_inout`
- `math\linear\glm_ease_quart_out`
- `math\linear\glm_ease_quint_in`
- `math\linear\glm_ease_quint_inout`
- `math\linear\glm_ease_quint_out`
- `math\linear\glm_ease_sine_in`
- `math\linear\glm_ease_sine_inout`
- `math\linear\glm_ease_sine_out`
- `math\linear\glmc_ease_back_in`
- `math\linear\glmc_ease_back_inout`
- `math\linear\glmc_ease_back_out`
- `math\linear\glmc_ease_bounce_in`
- `math\linear\glmc_ease_bounce_inout`
- `math\linear\glmc_ease_bounce_out`
- `math\linear\glmc_ease_circ_in`
- `math\linear\glmc_ease_circ_inout`
- `math\linear\glmc_ease_circ_out`
- `math\linear\glmc_ease_cubic_in`
- `math\linear\glmc_ease_cubic_inout`
- `math\linear\glmc_ease_cubic_out`
- `math\linear\glmc_ease_elast_in`
- `math\linear\glmc_ease_elast_inout`
- `math\linear\glmc_ease_elast_out`
- `math\linear\glmc_ease_exp_in`
- `math\linear\glmc_ease_exp_inout`
- `math\linear\glmc_ease_exp_out`
- `math\linear\glmc_ease_linear`
- `math\linear\glmc_ease_quad_in`
- `math\linear\glmc_ease_quad_inout`
- `math\linear\glmc_ease_quad_out`
- `math\linear\glmc_ease_quart_in`
- `math\linear\glmc_ease_quart_inout`
- `math\linear\glmc_ease_quart_out`
- `math\linear\glmc_ease_quint_in`
- `math\linear\glmc_ease_quint_inout`
- `math\linear\glmc_ease_quint_out`
- `math\linear\glmc_ease_sine_in`
- `math\linear\glmc_ease_sine_inout`
- `math\linear\glmc_ease_sine_out`

<a id="example-capi_849d06d403a165fa"></a>
#### Example: `math\linear\glmc_ease_quad_in`

Evaluate quadratic ease-in at 0, 0.5 and 1.

```lmx
Examples:
    usage:
        float: t 0.5
        return: float
        run:
            return: C99Direct_capi_849d06d403a165fa\invoke(t := t)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_extras_cglm\Examples\usage\run(0.0)
C99Help_extras_cglm\Examples\usage\run(0.5)
C99Help_extras_cglm\Examples\usage\run(1.0)
```

Results in order: `0.0`, `0.25`, `1.0`.


The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `t` | `0.5` — Interpolation input. |

The example check expects: `0.25`.

[LMX example](../../docs/core_catalog/bindings/extras_cglm.help.lmx#L42) · [LMX test](../../docs/core_catalog/bindings/extras_cglm.help.lmx#L56)


<a id="family-interpolate"></a>
### Interpolation

- `math\linear\glm_lerp` — linear interpolation between two numbers
- `math\linear\glm_lerpc` — clamped linear interpolation between two numbers
- `math\linear\glm_smc` — helper function to calculate S*M*C multiplication for curves
- `math\linear\glm_smooth`
- `math\linear\glm_smoothinterp` — smoothstep interpolation between two numbers
- `math\linear\glm_smoothinterpc` — clamped smoothstep interpolation between two numbers
- `math\linear\glm_smoothstep` — threshold function with a smooth transition (according to OpenCL specs)
- `math\linear\glmc_smc`
- `math\linear\glms_smc` — helper function to calculate S*M*C multiplication for curves


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
