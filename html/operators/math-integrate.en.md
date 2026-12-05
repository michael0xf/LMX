# Numerical integration

Numerical integration — the CQUADPACK, Sparse Grid HW and Stroud Rule libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\integrate`.

Choose the integration region and weight before selecting a quadrature rule or adaptive algorithm. Nodes and weights define a weighted sum of function values; an adaptive method also refines the partition using an error estimate.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CQUADPACK | [Help](../../docs/core_catalog/bindings/base_cquadpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_cquadpack.lm3) | Numerical integration with adaptive subdivision and weight functions. |
| Sparse Grid HW | [Help](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3) | Clenshaw-Curtis and other sparse-grid rules for multivariate quadrature. |
| Stroud Rule | [Help](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stroud_rule.lm3) | Multidimensional numerical integration and region volumes. |

## Contents

- [Regions with weight functions](#purpose-weighted-regions)
- [Polygons and polyhedra](#purpose-polygons)
- [One-dimensional and composite quadratures](#purpose-quadrature)
- [Spheres, balls and ellipsoids](#purpose-sphere-ball)
- [Simplexes, triangles and tetrahedra](#purpose-simplex)
- [Rectangular regions](#purpose-box)
- [Disks, annuli, cones and tori](#purpose-round-regions)
- [Quadrature rules, nodes and weights](#purpose-gauss)
- [Sparse grids](#purpose-sparse)
- [Adaptive integration](#purpose-adaptive)
- [Moments, monomials and exact integrals](#purpose-moments)
- [Numeric support operations](#purpose-utilities)

<a id="purpose-weighted-regions"></a>
## Regions with weight functions

The weight is part of the integral's definition. Use a rule and region designed for the selected exponential or other specified weight.

| Arguments | Meaning and use |
| --- | --- |
| `n`, `o` | Domain dimension and quadrature node count. |
| `x`, `w` | Output nodes (n coordinates per node) and o weights. |
| `alpha`, `beta`, `option` | Weight-function parameters and quadrature-rule variant. |
| `expon` | Monomial exponent array for the n coordinates. |

- [`math\integrate\lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2671)
- [`math\integrate\lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1600)
- [`math\integrate\lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2687)
- [`math\integrate\lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1609)
- [`math\integrate\lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2703)
- [`math\integrate\lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1618)
- [`math\integrate\lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2719)
- [`math\integrate\lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1627)
- [`math\integrate\lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2735)
- [`math\integrate\lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2749)
- [`math\integrate\lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1636)
- [`math\integrate\lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2766)
- [`math\integrate\lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1646)
- [`math\integrate\lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2783)
- [`math\integrate\lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1656)
- [`math\integrate\lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2800)
- [`math\integrate\lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2815)
- [`math\integrate\lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1666)
- [`math\integrate\lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2830)
- [`math\integrate\lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1674)
- [`math\integrate\lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2845)
- [`math\integrate\lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1682)
- [`math\integrate\lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2860)
- [`math\integrate\lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1690)
- [`math\integrate\lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2875)
- [`math\integrate\lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1698)
- [`math\integrate\lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2891)
- [`math\integrate\lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1706)
- [`math\integrate\lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2906)
- [`math\integrate\lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2974)
- [`math\integrate\lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1778)
- [`math\integrate\lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2989)
- [`math\integrate\lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1786)
- [`math\integrate\lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3004)
- [`math\integrate\lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1794)
- [`math\integrate\lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3019)
- [`math\integrate\lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1802)
- [`math\integrate\lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3034)
- [`math\integrate\lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1810)
- [`math\integrate\lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3049)
- [`math\integrate\lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1818)
- [`math\integrate\lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3065)
- [`math\integrate\lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1826)
- [`math\integrate\lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3080)
- [`math\integrate\lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1834)
- [`math\integrate\lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3095)
- [`math\integrate\lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1842)
- [`math\integrate\lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3110)
- [`math\integrate\lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1850)
- [`math\integrate\lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3125)
- [`math\integrate\lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1858)
- [`math\integrate\lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3140)
- [`math\integrate\lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1866)
- [`math\integrate\lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3156)
- [`math\integrate\lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1874)
- [`math\integrate\lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3171)
- [`math\integrate\lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1882)
- [`math\integrate\lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3187)
- [`math\integrate\lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1890)
- [`math\integrate\lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3203)
- [`math\integrate\lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1898)
- [`math\integrate\lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3219)
- [`math\integrate\lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3232)
- [`math\integrate\lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1923)
- [`math\integrate\lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3248)
- [`math\integrate\lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1932)
- [`math\integrate\lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3264)
- [`math\integrate\lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1941)
- [`math\integrate\lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3280)
- [`math\integrate\lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3294)
- [`math\integrate\lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1950)
- [`math\integrate\lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3309)
- [`math\integrate\lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1958)
- [`math\integrate\lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3324)
- [`math\integrate\lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1966)
- [`math\integrate\lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3339)
- [`math\integrate\lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3352)
- [`math\integrate\lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1974)

<a id="purpose-polygons"></a>
## Polygons and polyhedra

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `rule` | Node count, rule number or subdivision count for composite quadrature. |
| `x`, `y`, `center` | Domain vertex or center coordinates. |
| `r`, `h` | Radii, height or domain bounds in the coordinate system’s units. |
| `xtab`, `ytab`, `weight` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1982)
- [`math\integrate\lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3371)
- [`math\integrate\lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1990)
- [`math\integrate\lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3389)
- [`math\integrate\lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1996)
- [`math\integrate\lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3561)
- [`math\integrate\lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3575)
- [`math\integrate\lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3589)
- [`math\integrate\lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3603)
- [`math\integrate\lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3617)
- [`math\integrate\lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3631)
- [`math\integrate\lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2083)
- [`math\integrate\lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3645)
- [`math\integrate\lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3657)
- [`math\integrate\lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3669)
- [`math\integrate\lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3681)
- [`math\integrate\lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3693)
- [`math\integrate\lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3705)
- [`math\integrate\lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3717)
- [`math\integrate\lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3729)
- [`math\integrate\lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3741)
- [`math\integrate\lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3753)
- [`math\integrate\lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2093)
- [`math\integrate\lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2099)

<a id="purpose-quadrature"></a>
## One-dimensional and composite quadratures

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `nt` | Node count, rule number or subdivision count for composite quadrature. |
| `r`, `a`, `b` | Radii, height or domain bounds in the coordinate system’s units. |
| `theta1`, `theta2` | Sector start/end angles in radians. |
| `xtab`, `weight` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3447)
- [`math\integrate\lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3461)
- [`math\integrate\lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3475)
- [`math\integrate\lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3779)
- [`math\integrate\lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3793)
- [`math\integrate\lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3809)
- [`math\integrate\lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2179)
- [`math\integrate\lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4120)
- [`math\integrate\lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4701)
- [`math\integrate\lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4713)
- [`math\integrate\lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4725)
- [`math\integrate\lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4737)
- [`math\integrate\lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4751)
- [`math\integrate\lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4765)

<a id="purpose-sphere-ball"></a>
## Spheres, balls and ellipsoids

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n`, `dim_num` | Integration-domain dimension. |
| `center` | Domain vertex or center coordinates. |
| `r`, `r1`, `r2`, `r3`, `h` | Radii, height or domain bounds in the coordinate system’s units. |

- [`math\integrate\lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2409)
- [`math\integrate\lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2424)
- [`math\integrate\lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2439)
- [`math\integrate\lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2453)
- [`math\integrate\lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2465)
- [`math\integrate\lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2477)
- [`math\integrate\lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2489)
- [`math\integrate\lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2502)
- [`math\integrate\lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1477)
- [`math\integrate\lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1483)
- [`math\integrate\lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1491)
- [`math\integrate\lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1499)
- [`math\integrate\lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2931)
- [`math\integrate\lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1723)
- [`math\integrate\lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1768)
- [`math\integrate\lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4090)
- [`math\integrate\lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4105)
- [`math\integrate\lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2189)
- [`math\integrate\lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2197)
- [`math\integrate\lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2206)
- [`math\integrate\lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2215)
- [`math\integrate\lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2224)
- [`math\integrate\lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2234)
- [`math\integrate\lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2243)
- [`math\integrate\lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2252)
- [`math\integrate\lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2262)
- [`math\integrate\lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4134)
- [`math\integrate\lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2270)
- [`math\integrate\lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4150)
- [`math\integrate\lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4163)
- [`math\integrate\lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4176)
- [`math\integrate\lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4189)
- [`math\integrate\lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4202)
- [`math\integrate\lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4215)
- [`math\integrate\lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4227)
- [`math\integrate\lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4239)
- [`math\integrate\lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4252)
- [`math\integrate\lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4264)
- [`math\integrate\lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2280)
- [`math\integrate\lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2286)
- [`math\integrate\lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4276)
- [`math\integrate\lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4290)
- [`math\integrate\lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2294)
- [`math\integrate\lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4303)
- [`math\integrate\lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2302)
- [`math\integrate\lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2310)
- [`math\integrate\lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2318)

<a id="example-capi_2b4c9c5c84be171a"></a>
### Example: `math\integrate\lmx_stroud_ball_unit_volume_3d`

Compute the volume of the three-dimensional unit ball.

```lmx
Examples:
    usage:
        return: double
        run:
            return: C99Direct_capi_2b4c9c5c84be171a\invoke()
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_stroud_rule\Examples\usage\run()
```

Results in order: `4.1887902047863905`. Tolerance: `0.000000000001`.


The example check expects: `4.1887902047863905`.

[LMX example](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx#L52)


<a id="purpose-simplex"></a>
## Simplexes, triangles and tetrahedra

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `rule`, `nsub` | Node count, rule number or subdivision count for composite quadrature. |
| `x`, `y`, `z`, `v`, `xval`, `yval` | Domain vertex or center coordinates. |
| `r` | Radii, height or domain bounds in the coordinate system’s units. |
| `theta1`, `theta2` | Sector start/end angles in radians. |
| `xtab`, `ytab`, `ztab`, `weight` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1582)
- [`math\integrate\lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4011)
- [`math\integrate\lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4025)
- [`math\integrate\lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4038)
- [`math\integrate\lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4051)
- [`math\integrate\lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4064)
- [`math\integrate\lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2171)
- [`math\integrate\lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4077)
- [`math\integrate\lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4383)
- [`math\integrate\lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4398)
- [`math\integrate\lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4418)
- [`math\integrate\lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4434)
- [`math\integrate\lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2335)
- [`math\integrate\lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4451)
- [`math\integrate\lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2343)
- [`math\integrate\lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4468)
- [`math\integrate\lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4567)
- [`math\integrate\lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4587)
- [`math\integrate\lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4606)
- [`math\integrate\lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4624)
- [`math\integrate\lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4640)
- [`math\integrate\lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2385)
- [`math\integrate\lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4656)
- [`math\integrate\lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2393)
- [`math\integrate\lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4672)
- [`math\integrate\lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2401)
- [`math\integrate\lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4688)

<a id="purpose-box"></a>
## Rectangular regions

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `rule`, `nsub` | Node count, rule number or subdivision count for composite quadrature. |
| `xval`, `yval`, `center` | Domain vertex or center coordinates. |
| `r`, `r1`, `r2`, `a`, `b` | Radii, height or domain bounds in the coordinate system’s units. |
| `xtab`, `ytab`, `weight` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2946)
- [`math\integrate\lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2958)
- [`math\integrate\lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1733)
- [`math\integrate\lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3948)
- [`math\integrate\lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3962)
- [`math\integrate\lmx_stroud_square_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4317)
- [`math\integrate\lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4335)
- [`math\integrate\lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2327)
- [`math\integrate\lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4351)
- [`math\integrate\lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4539)
- [`math\integrate\lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4553)
- [`math\integrate\lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2358)
- [`math\integrate\lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2367)

<a id="purpose-round-regions"></a>
## Disks, annuli, cones and tori

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n` | Integration-domain dimension. |
| `order`, `rule`, `nt`, `nr` | Node count, rule number or subdivision count for composite quadrature. |
| `center` | Domain vertex or center coordinates. |
| `r`, `r1`, `r2`, `radius`, `radius1`, `radius2`, `h` | Radii, height or domain bounds in the coordinate system’s units. |
| `theta1`, `theta2` | Sector start/end angles in radians. |
| `xtab`, `ytab`, `weight`, `ra`, `rw`, `ta`, `tw` | Node-coordinate and weight arrays; setup fills them and sum applies them to the function. |

- [`math\integrate\lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2515)
- [`math\integrate\lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1535)
- [`math\integrate\lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2531)
- [`math\integrate\lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1544)
- [`math\integrate\lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1555)
- [`math\integrate\lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1563)
- [`math\integrate\lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2549)
- [`math\integrate\lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2564)
- [`math\integrate\lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2584)
- [`math\integrate\lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2599)
- [`math\integrate\lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2620)
- [`math\integrate\lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1572)
- [`math\integrate\lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2637)
- [`math\integrate\lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1592)
- [`math\integrate\lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2653)
- [`math\integrate\lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2919)
- [`math\integrate\lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1714)
- [`math\integrate\lmx_stroud_torus_1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4482)
- [`math\integrate\lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4497)
- [`math\integrate\lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4511)
- [`math\integrate\lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4525)
- [`math\integrate\lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2349)
- [`math\integrate\lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2376)

<a id="purpose-gauss"></a>
## Quadrature rules, nodes and weights

Gauss–Kronrod rules calculate an integral and error estimate on an interval. Other methods in this section generate or sort nodes and weights for subsequent summation.

| Arguments | Meaning and use |
| --- | --- |
| `f`, `user_data` | Integrand and its user data. |
| `a`, `b` | Integration-interval bounds. |
| `abserr`, `resabs`, `resasc` | Outputs: error estimate, integral of absolute value and deviation-from-mean estimate. |
| `x`, `w`, `n`, `l` | For rule generators: nodes, weights, their count and rule level. |
| `boun`, `inf` | Finite bound and direction of an infinite interval. |

- [`math\integrate\lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L418)
- [`math\integrate\lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L436)
- [`math\integrate\lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L456)
- [`math\integrate\lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L480)
- [`math\integrate\lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L498)
- [`math\integrate\lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L516)
- [`math\integrate\lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L534)
- [`math\integrate\lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L552)
- [`math\integrate\lmx_sparse_cc`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L531)
- [`math\integrate\lmx_sparse_cce_order`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L388)
- [`math\integrate\lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L396)
- [`math\integrate\lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L404)
- [`math\integrate\lmx_sparse_gqn`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L587)
- [`math\integrate\lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L428)
- [`math\integrate\lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L436)
- [`math\integrate\lmx_sparse_gqu`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L601)
- [`math\integrate\lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L444)
- [`math\integrate\lmx_sparse_kpn`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L716)
- [`math\integrate\lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L504)
- [`math\integrate\lmx_sparse_kpu`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L730)
- [`math\integrate\lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L512)
- [`math\integrate\lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L777)
- [`math\integrate\lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1058)
- [`math\integrate\lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1076)
- [`math\integrate\lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3981)

<a id="example-capi_3f328afa80aba66f"></a>
### Example: `math\integrate\lmx_sparse_cce_order`

Compute the Clenshaw-Curtis exponential rule order at level 3.

```lmx
Examples:
    usage:
        int: l 3
        return: int
        run:
            return: C99Direct_capi_3f328afa80aba66f\invoke(l := l)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_sparse_grid_hw\Examples\usage\run(3)
C99Help_base_sparse_grid_hw\Examples\usage\run(1)
```

Results in order: `5`, `1`.


The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx#L53)


<a id="purpose-sparse"></a>
## Sparse grids

Dimension and level define a sparse grid. Determine the output size before obtaining its points and weights in prepared arrays.

| Arguments | Meaning and use |
| --- | --- |
| `dim`, `d`, `m` | Grid/matrix dimension as used by the function. |
| `k`, `n`, `nr`, `mn` | Sparse-grid level and point/element counts. |
| `x`, `a` | Node coordinates or the numeric array being processed. |
| `seed` | Mutable random-generator state in auxiliary operations. |
| `roff`, `i`, `j`, `i1`, `i2`, `ilo`, `jlo`, `ihi`, `jhi` | Offset/indices and bounds of the selected array region. |

- [`math\integrate\lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L412)
- [`math\integrate\lmx_sparse_fn_value`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L545)
- [`math\integrate\lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L420)
- [`math\integrate\lmx_sparse_fu_value`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L559)
- [`math\integrate\lmx_sparse_get_seq`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L573)
- [`math\integrate\lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L452)
- [`math\integrate\lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L461)
- [`math\integrate\lmx_sparse_i4_max`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L469)
- [`math\integrate\lmx_sparse_i4_min`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L478)
- [`math\integrate\lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L487)
- [`math\integrate\lmx_sparse_i4_power`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L495)
- [`math\integrate\lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L615)
- [`math\integrate\lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L630)
- [`math\integrate\lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L649)
- [`math\integrate\lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L662)
- [`math\integrate\lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L676)
- [`math\integrate\lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L689)
- [`math\integrate\lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L702)
- [`math\integrate\lmx_sparse_num_seq`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L520)
- [`math\integrate\lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L744)
- [`math\integrate\lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L763)
- [`math\integrate\lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L793)
- [`math\integrate\lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L805)
- [`math\integrate\lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L818)
- [`math\integrate\lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L834)
- [`math\integrate\lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L850)
- [`math\integrate\lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L867)
- [`math\integrate\lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L881)
- [`math\integrate\lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L896)
- [`math\integrate\lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L915)
- [`math\integrate\lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L929)
- [`math\integrate\lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L943)
- [`math\integrate\lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L960)
- [`math\integrate\lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L977)
- [`math\integrate\lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L991)
- [`math\integrate\lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1004)
- [`math\integrate\lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1018)
- [`math\integrate\lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1031)
- [`math\integrate\lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1045)
- [`math\integrate\lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1091)
- [`math\integrate\lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1107)
- [`math\integrate\lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1122)
- [`math\integrate\lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3#L1141)

<a id="purpose-adaptive"></a>
## Adaptive integration

The integrand method synchronously returns a value at the requested point. Bounds and absolute and relative tolerances define the problem; the returned error estimate helps assess the result.

| Arguments | Meaning and use |
| --- | --- |
| `f`, `func`, `user_data` | Synchronous integrand and its user data. |
| `a`, `b` | Integration bounds. |
| `epsabs`, `epsrel` | Requested absolute and relative error tolerances. |
| `abserr`, `neval`, `ier` | Estimated error, function-evaluation count and completion code. |
| `omega`, `integr`, `alfa`, `beta`, `c` | Weight/singularity parameters: oscillation frequency, weight type, endpoint powers or Cauchy-singularity position. |
| `chebmo`, `maxp1` | Work table of Chebyshev moments and its size. |

- [`math\integrate\c99_quad_dqagi`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L348)
- [`math\integrate\c99_quad_dqags`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L367)
- [`math\integrate\c99_quad_dqk21`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L386)
- [`math\integrate\c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L403)
- [`math\integrate\lmx_quadpack_dqag`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L570)
- [`math\integrate\lmx_quadpack_dqage`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L591)
- [`math\integrate\lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L613)
- [`math\integrate\lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L633)
- [`math\integrate\lmx_quadpack_dqags`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L655)
- [`math\integrate\lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L675)
- [`math\integrate\lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L696)
- [`math\integrate\lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L717)
- [`math\integrate\lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L737)
- [`math\integrate\lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L763)
- [`math\integrate\lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L785)
- [`math\integrate\lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L808)
- [`math\integrate\lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L831)
- [`math\integrate\lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L850)
- [`math\integrate\lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L876)
- [`math\integrate\lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L903)
- [`math\integrate\lmx_quadpack_dqext`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L918)
- [`math\integrate\lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L934)
- [`math\integrate\lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L960)
- [`math\integrate\lmx_quadpack_dqng`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L978)
- [`math\integrate\lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L998)
- [`math\integrate\lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L307)
- [`math\integrate\lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L320)
- [`math\integrate\lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/base_cquadpack.lm3#L333)

<a id="example-capi_1ac1cfcc2ebda39f"></a>
### Example: `math\integrate\lmx_quadpack_dqwgtc`

Evaluate the Cauchy weight 1/(x-c) at x=3 and c=1.

```lmx
Examples:
    usage:
        double: x 3.0
        double: c 1.0
        double: p2 0.0
        double: p3 0.0
        double: p4 0.0
        int: kp 0
        return: double
        run:
            return: C99Direct_capi_1ac1cfcc2ebda39f\invoke(x := x; c := c; p2 := p2; p3 := p3; p4 := p4; kp := kp)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_cquadpack\Examples\usage\run(3.0, 1.0, 0.0, 0.0, 0.0, 0)
```

Results in order: `0.5`.


The example check expects: `0.5`.

[LMX example](../../docs/core_catalog/bindings/base_cquadpack.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/base_cquadpack.help.lmx#L58)


<a id="purpose-moments"></a>
## Moments, monomials and exact integrals

Exact monomial integrals and region volumes allow numerical rules to be checked against functions with known results.

| Arguments | Meaning and use |
| --- | --- |
| `expon`, `dim_num`, `n` | Coordinate exponents of the monomial and domain dimension. |
| `x`, `y`, `z`, `v`, `point_num` | Evaluation points and their count, or domain vertices. |
| `alpha`, `beta`, `r`, `r1`, `r2`, `theta1`, `theta2`, `h` | Weight and geometry parameters; sector angles are in radians. |

- [`math\integrate\lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1508)
- [`math\integrate\lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1517)
- [`math\integrate\lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1527)
- [`math\integrate\lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1741)
- [`math\integrate\lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1906)
- [`math\integrate\lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1915)
- [`math\integrate\lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2047)
- [`math\integrate\lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2057)
- [`math\integrate\lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2066)
- [`math\integrate\lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3506)
- [`math\integrate\lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2075)
- [`math\integrate\lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3534)
- [`math\integrate\lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3548)

<a id="purpose-utilities"></a>
## Numeric support operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `n` | Numeric arrays/vectors and their size. |
| `i`, `j`, `i1`, `i2`, `k`, `in`, `iout` | Indices, bounds or indices of elements being permuted. |
| `pivot`, `more` | Pivot permutation and iteration-continuation state. |
| `func`, `center`, `r`, `theta1` | Function callback and geometric evaluation parameters. |

- [`math\integrate\lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1750)
- [`math\integrate\lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L1759)
- [`math\integrate\lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2004)
- [`math\integrate\lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2012)
- [`math\integrate\lmx_stroud_i4_max`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2020)
- [`math\integrate\lmx_stroud_i4_min`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2029)
- [`math\integrate\lmx_stroud_i4_power`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2038)
- [`math\integrate\lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3405)
- [`math\integrate\lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3418)
- [`math\integrate\lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3431)
- [`math\integrate\lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3489)
- [`math\integrate\lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3521)
- [`math\integrate\lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3765)
- [`math\integrate\lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2108)
- [`math\integrate\lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2116)
- [`math\integrate\lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2125)
- [`math\integrate\lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2133)
- [`math\integrate\lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2144)
- [`math\integrate\lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2152)
- [`math\integrate\lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3827)
- [`math\integrate\lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3840)
- [`math\integrate\lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3854)
- [`math\integrate\lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3866)
- [`math\integrate\lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3880)
- [`math\integrate\lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3894)
- [`math\integrate\lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L2160)
- [`math\integrate\lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3908)
- [`math\integrate\lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3921)
- [`math\integrate\lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3935)
- [`math\integrate\lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L3999)
- [`math\integrate\lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4367)
- [`math\integrate\lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/base_stroud_rule.lm3#L4779)

[All operator groups](../operators.en.md)
