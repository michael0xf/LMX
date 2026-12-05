# Curves and interpolation

Curves and interpolation — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Interpolation computes a value between specified points or states. Linear variants use the segment endpoints; cubic curves additionally use control points or tangents. Easing changes how the interpolation parameter progresses.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-interpolation"></a>
## Curves and interpolation


<a id="family-bezier"></a>
### Bézier and Hermite curves

| Arguments | Meaning and use |
| --- | --- |
| `p0`, `p1` | Curve endpoint values. |
| `c0`, `c1`, `t0`, `t1` | Bézier control values or Hermite endpoint tangents. |
| `s`, `prm` | Curve parameter; 0 and 1 correspond to its endpoints. |

- [`math\linear\glm_bezier`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21417)
- [`math\linear\glm_decasteljau`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21473) — iterative way to solve cubic equation
- [`math\linear\glm_hermite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22463)
- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20702)
- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20714)
- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20974)


<a id="family-easing"></a>
### Easing the parameter

**Arguments:** `t` — Normalized interpolation progress from 0 to 1; the function returns progress adjusted by the chosen easing curve.

- [`math\linear\glm_ease_back_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21556)
- [`math\linear\glm_ease_back_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21568)
- [`math\linear\glm_ease_back_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21580)
- [`math\linear\glm_ease_bounce_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21592)
- [`math\linear\glm_ease_bounce_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21604)
- [`math\linear\glm_ease_bounce_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21616)
- [`math\linear\glm_ease_circ_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21628)
- [`math\linear\glm_ease_circ_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21640)
- [`math\linear\glm_ease_circ_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21652)
- [`math\linear\glm_ease_cubic_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21664)
- [`math\linear\glm_ease_cubic_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21676)
- [`math\linear\glm_ease_cubic_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21688)
- [`math\linear\glm_ease_elast_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21700)
- [`math\linear\glm_ease_elast_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21712)
- [`math\linear\glm_ease_elast_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21724)
- [`math\linear\glm_ease_exp_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21736)
- [`math\linear\glm_ease_exp_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21748)
- [`math\linear\glm_ease_exp_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21760)
- [`math\linear\glm_ease_linear`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21772)
- [`math\linear\glm_ease_quad_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21784)
- [`math\linear\glm_ease_quad_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21796)
- [`math\linear\glm_ease_quad_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21808)
- [`math\linear\glm_ease_quart_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21820)
- [`math\linear\glm_ease_quart_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21832)
- [`math\linear\glm_ease_quart_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21844)
- [`math\linear\glm_ease_quint_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21856)
- [`math\linear\glm_ease_quint_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21868)
- [`math\linear\glm_ease_quint_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21880)
- [`math\linear\glm_ease_sine_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21892)
- [`math\linear\glm_ease_sine_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21904)
- [`math\linear\glm_ease_sine_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21916)
- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20726)
- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20734)
- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20742)
- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20750)
- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20758)
- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20766)
- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20774)
- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20782)
- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20790)
- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20798)
- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20806)
- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20814)
- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20822)
- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20830)
- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20838)
- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20846)
- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20854)
- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20862)
- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20870)
- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20878)
- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20886)
- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20894)
- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20902)
- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20910)
- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20918)
- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20926)
- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20934)
- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20942)
- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20950)
- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20958)
- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20966)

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

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `t` | Interpolation endpoints and parameter; 0 selects `from`, 1 selects `to`. |
| `edge0`, `edge1`, `x` | Transition bounds and the `smoothstep` input. |
| `s`, `m`, `c` | Cubic polynomial parameter, 4 × 4 basis matrix and four-component coefficient vector. |

- [`math\linear\glm_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24099) — linear interpolation between two numbers
- [`math\linear\glm_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24113) — clamped linear interpolation between two numbers
- [`math\linear\glm_smc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28655) — helper function to calculate S*M*C multiplication for curves
- [`math\linear\glm_smooth`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28669)
- [`math\linear\glm_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28681) — smoothstep interpolation between two numbers
- [`math\linear\glm_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28695) — clamped smoothstep interpolation between two numbers
- [`math\linear\glm_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28709) — threshold function with a smooth transition (according to OpenCL specs)
- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38725)
- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48375) — helper function to calculate S*M*C multiplication for curves


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
