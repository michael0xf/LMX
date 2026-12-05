# Curves and interpolation

Curves and interpolation — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_cglm.lmx) |

<a id="purpose-interpolation"></a>
## Curves and interpolation

- [`math\linear\glm_bezier`](../../docs/core_catalog/catalog/extras_cglm.lmx#L341)
- [`math\linear\glm_decasteljau`](../../docs/core_catalog/catalog/extras_cglm.lmx#L345) — iterative way to solve cubic equation
- [`math\linear\glm_ease_back_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L351)
- [`math\linear\glm_ease_back_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L352)
- [`math\linear\glm_ease_back_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L353)
- [`math\linear\glm_ease_bounce_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L354)
- [`math\linear\glm_ease_bounce_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L355)
- [`math\linear\glm_ease_bounce_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L356)
- [`math\linear\glm_ease_circ_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L357)
- [`math\linear\glm_ease_circ_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L358)
- [`math\linear\glm_ease_circ_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L359)
- [`math\linear\glm_ease_cubic_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L360)
- [`math\linear\glm_ease_cubic_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L361)
- [`math\linear\glm_ease_cubic_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L362)
- [`math\linear\glm_ease_elast_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L363)
- [`math\linear\glm_ease_elast_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L364)
- [`math\linear\glm_ease_elast_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L365)
- [`math\linear\glm_ease_exp_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L366)
- [`math\linear\glm_ease_exp_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L367)
- [`math\linear\glm_ease_exp_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L368)
- [`math\linear\glm_ease_linear`](../../docs/core_catalog/catalog/extras_cglm.lmx#L369)
- [`math\linear\glm_ease_quad_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L370)
- [`math\linear\glm_ease_quad_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L371)
- [`math\linear\glm_ease_quad_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L372)
- [`math\linear\glm_ease_quart_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L373)
- [`math\linear\glm_ease_quart_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L374)
- [`math\linear\glm_ease_quart_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L375)
- [`math\linear\glm_ease_quint_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L376)
- [`math\linear\glm_ease_quint_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L377)
- [`math\linear\glm_ease_quint_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L378)
- [`math\linear\glm_ease_sine_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L379)
- [`math\linear\glm_ease_sine_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L380)
- [`math\linear\glm_ease_sine_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L381)
- [`math\linear\glm_hermite`](../../docs/core_catalog/catalog/extras_cglm.lmx#L421)
- [`math\linear\glm_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L547) — linear interpolation between two numbers
- [`math\linear\glm_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L548) — clamped linear interpolation between two numbers
- [`math\linear\glm_smc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L931) — helper function to calculate S*M*C multiplication for curves
- [`math\linear\glm_smooth`](../../docs/core_catalog/catalog/extras_cglm.lmx#L932)
- [`math\linear\glm_smoothinterp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L933) — smoothstep interpolation between two numbers
- [`math\linear\glm_smoothinterpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L934) — clamped smoothstep interpolation between two numbers
- [`math\linear\glm_smoothstep`](../../docs/core_catalog/catalog/extras_cglm.lmx#L935) — threshold function with a smooth transition (according to OpenCL specs)
- [`math\linear\glmc_bezier`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1255)
- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1256)
- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1260)
- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1261)
- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1262)
- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1263)
- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1264)
- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1265)
- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1266)
- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1267)
- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1268)
- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1269)
- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1270)
- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1271)
- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1272)
- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1273)
- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1274)
- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1275)
- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1276)
- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1277)
- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1278)
- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1279)
- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1280)
- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1281)
- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1282)
- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1283)
- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1284)
- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1285)
- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1286)
- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1287)
- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1288)
- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1289)
- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1290)
- [`math\linear\glmc_hermite`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1316)
- [`math\linear\glmc_smc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1731)
- [`math\linear\glms_smc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2541) — helper function to calculate S*M*C multiplication for curves

<a id="example-capi_849d06d403a165fa"></a>
### Example: `math\linear\glmc_ease_quad_in`

Evaluate quadratic ease-in at 0, 0.5 and 1.

```lmx
Examples:
    usage:
        float: t 0.5
        return: float
        run:
            return: C99Direct_capi_849d06d403a165fa\invoke(t := t)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `t` | `0.5` — Interpolation input. |

The example check expects: `0.25`.

[Example and result check](../../docs/core_catalog/bindings/extras_cglm.help.lmx)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
