# Curves and interpolation

Curves and interpolation — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Interpolation computes a value between specified points or states. Linear variants use the segment endpoints; cubic curves additionally use control points or tangents. Easing changes how the interpolation parameter progresses.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8117) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-interpolation"></a>
## Curves and interpolation


<a id="family-bezier"></a>
### Bézier and Hermite curves

| Arguments | Meaning and use |
| --- | --- |
| `p0`, `p1` | Curve endpoint values. |
| `c0`, `c1`, `t0`, `t1` | Bézier control values or Hermite endpoint tangents. |
| `s`, `prm` | Curve parameter; 0 and 1 correspond to its endpoints. |

- [`math\linear\bezier`](../../docs/core_catalog/bindings/math.lm2#L8461)
- [`math\linear\decasteljau`](../../docs/core_catalog/bindings/math.lm2#L8427) — iterative way to solve cubic equation
- [`math\linear\hermite`](../../docs/core_catalog/bindings/math.lm2#L8475)
- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L21200)
- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L21190)
- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L21210)


<a id="family-easing"></a>
### Easing the parameter

**Arguments:** `t` — Normalized interpolation progress from 0 to 1; the function returns progress adjusted by the chosen easing curve.

- [`math\linear\ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L8504)
- [`math\linear\ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L8509)
- [`math\linear\ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L8514)
- [`math\linear\ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L8519)
- [`math\linear\ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L8524)
- [`math\linear\ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L8529)
- [`math\linear\ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L8534)
- [`math\linear\ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L8539)
- [`math\linear\ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L8544)
- [`math\linear\ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L8549)
- [`math\linear\ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L8554)
- [`math\linear\ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L8559)
- [`math\linear\ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L8564)
- [`math\linear\ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L8569)
- [`math\linear\ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L8574)
- [`math\linear\ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L8579)
- [`math\linear\ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L8584)
- [`math\linear\ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L8589)
- [`math\linear\ease_linear`](../../docs/core_catalog/bindings/math.lm2#L8594)
- [`math\linear\ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L8599)
- [`math\linear\ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L8604)
- [`math\linear\ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L8609)
- [`math\linear\ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L8614)
- [`math\linear\ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L8619)
- [`math\linear\ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L8624)
- [`math\linear\ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L8629)
- [`math\linear\ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L8634)
- [`math\linear\ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L8639)
- [`math\linear\ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L8644)
- [`math\linear\ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L8649)
- [`math\linear\ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L8654)
- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L21216)
- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L21218)
- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L21220)
- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L21222)
- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L21224)
- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L21226)
- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L21228)
- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L21230)
- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L21232)
- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L21234)
- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L21236)
- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L21238)
- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L21240)
- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L21242)
- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L21244)
- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L21246)
- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L21248)
- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L21250)
- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L21252)
- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L21254)
- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L21256)
- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L21258)
- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L21260)
- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L21262)
- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L21264)
- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L21266)
- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L21268)
- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L21270)
- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L21272)
- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L21274)
- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L21276)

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

- [`math\linear\lerp`](../../docs/core_catalog/bindings/math.lm2#L8338) — linear interpolation between two numbers
- [`math\linear\lerpc`](../../docs/core_catalog/bindings/math.lm2#L8343) — clamped linear interpolation between two numbers
- [`math\linear\smc`](../../docs/core_catalog/bindings/math.lm2#L9438) — helper function to calculate S*M*C multiplication for curves
- [`math\linear\smooth`](../../docs/core_catalog/bindings/math.lm2#L8659)
- [`math\linear\smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L8348) — smoothstep interpolation between two numbers
- [`math\linear\smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L8353) — clamped smoothstep interpolation between two numbers
- [`math\linear\smoothstep`](../../docs/core_catalog/bindings/math.lm2#L8265) — threshold function with a smooth transition (according to OpenCL specs)
- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L9428)
- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/math.lm2#L9433) — helper function to calculate S*M*C multiplication for curves


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
