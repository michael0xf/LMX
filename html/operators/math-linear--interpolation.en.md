# Curves and interpolation

Curves and interpolation — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Interpolation computes a value between specified points or states. Linear variants use the segment endpoints; cubic curves additionally use control points or tangents. Easing changes how the interpolation parameter progresses.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L9029) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-interpolation"></a>
## Curves and interpolation


<a id="family-bezier"></a>
### Bézier and Hermite curves

| Arguments | Meaning and use |
| --- | --- |
| `p0`, `p1` | Curve endpoint values. |
| `c0`, `c1`, `t0`, `t1` | Bézier control values or Hermite endpoint tangents. |
| `s`, `prm` | Curve parameter; 0 and 1 correspond to its endpoints. |

- [`math\linear\bezier`](../../docs/core_catalog/bindings/math.lm2#L47804)
- [`math\linear\decasteljau`](../../docs/core_catalog/bindings/math.lm2#L47808) — iterative way to solve cubic equation
- [`math\linear\hermite`](../../docs/core_catalog/bindings/math.lm2#L49378)
- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L47917)
- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L47918)
- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L47978)


<a id="family-easing"></a>
### Easing the parameter

**Arguments:** `t` — Normalized interpolation progress from 0 to 1; the function returns progress adjusted by the chosen easing curve.

- [`math\linear\ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L47814)
- [`math\linear\ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L47815)
- [`math\linear\ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L47816)
- [`math\linear\ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L47817)
- [`math\linear\ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L47818)
- [`math\linear\ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L47819)
- [`math\linear\ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L47820)
- [`math\linear\ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L47821)
- [`math\linear\ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L47822)
- [`math\linear\ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L47823)
- [`math\linear\ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L47824)
- [`math\linear\ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L47825)
- [`math\linear\ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L47826)
- [`math\linear\ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L47827)
- [`math\linear\ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L47828)
- [`math\linear\ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L47829)
- [`math\linear\ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L47830)
- [`math\linear\ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L47831)
- [`math\linear\ease_linear`](../../docs/core_catalog/bindings/math.lm2#L47832)
- [`math\linear\ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L47833)
- [`math\linear\ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L47834)
- [`math\linear\ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L47835)
- [`math\linear\ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L47836)
- [`math\linear\ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L47837)
- [`math\linear\ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L47838)
- [`math\linear\ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L47839)
- [`math\linear\ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L47840)
- [`math\linear\ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L47841)
- [`math\linear\ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L47842)
- [`math\linear\ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L47843)
- [`math\linear\ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L47844)
- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L47922)
- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L47923)
- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L47924)
- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L47925)
- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L47926)
- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L47927)
- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L47928)
- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L47929)
- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L47930)
- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L47931)
- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L47932)
- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L47933)
- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L47934)
- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L47935)
- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L47936)
- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L47937)
- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L47938)
- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L47939)
- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L47940)
- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L47941)
- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L47942)
- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L47943)
- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L47944)
- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L47945)
- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L47946)
- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L47947)
- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L47948)
- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L47949)
- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L47950)
- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L47951)
- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L47952)

<a id="example-capi_849d06d403a165fa"></a>
#### Example: `math\linear\glmc_ease_quad_in`

Evaluate quadratic ease-in at 0, 0.5 and 1.

```lmx
Examples:
    usage:
        float: t 0.5
        return: float
        run:
            return: math\linear\glmc_ease_quad_in(t := t)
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

[LMX example](../../docs/core_catalog/bindings/extras_cglm.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/extras_cglm.help.lmx#L58)


<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `t` | Interpolation endpoints and parameter; 0 selects `from`, 1 selects `to`. |
| `edge0`, `edge1`, `x` | Transition bounds and the `smoothstep` input. |
| `s`, `m`, `c` | Cubic polynomial parameter, 4 × 4 basis matrix and four-component coefficient vector. |

- [`math\linear\lerp`](../../docs/core_catalog/bindings/math.lm2#L49498) — linear interpolation between two numbers
- [`math\linear\lerpc`](../../docs/core_catalog/bindings/math.lm2#L49499) — clamped linear interpolation between two numbers
- [`math\linear\smc`](../../docs/core_catalog/bindings/math.lm2#L49897) — helper function to calculate S*M*C multiplication for curves
- [`math\linear\smooth`](../../docs/core_catalog/bindings/math.lm2#L49898)
- [`math\linear\smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L49899) — smoothstep interpolation between two numbers
- [`math\linear\smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L49900) — clamped smoothstep interpolation between two numbers
- [`math\linear\smoothstep`](../../docs/core_catalog/bindings/math.lm2#L49901) — threshold function with a smooth transition (according to OpenCL specs)
- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L48390)
- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/math.lm2#L49120) — helper function to calculate S*M*C multiplication for curves


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
