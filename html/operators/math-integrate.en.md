# Numerical integration

Numerical integration — the CQUADPACK, Sparse Grid HW and Stroud Rule libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\integrate`.

Choose the integration region and weight before selecting a quadrature rule or adaptive algorithm. Nodes and weights define a weighted sum of function values; an adaptive method also refines the partition using an error estimate.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CQUADPACK | [Help](../../docs/core_catalog/bindings/base_cquadpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L2921) | Numerical integration with adaptive subdivision and weight functions. |
| Sparse Grid HW | [Help](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L3852) | Clenshaw-Curtis and other sparse-grid rules for multivariate quadrature. |
| Stroud Rule | [Help](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L4865) | Multidimensional numerical integration and region volumes. |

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

- [`math\integrate\lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/math.lm2#L8787)
- [`math\integrate\lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L8788)
- [`math\integrate\lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/math.lm2#L8789)
- [`math\integrate\lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L8790)
- [`math\integrate\lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L8791)
- [`math\integrate\lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8792)
- [`math\integrate\lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L8793)
- [`math\integrate\lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8794)
- [`math\integrate\lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8795)
- [`math\integrate\lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/math.lm2#L8796)
- [`math\integrate\lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L8797)
- [`math\integrate\lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/math.lm2#L8798)
- [`math\integrate\lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L8799)
- [`math\integrate\lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L8800)
- [`math\integrate\lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8801)
- [`math\integrate\lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8802)
- [`math\integrate\lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/math.lm2#L8803)
- [`math\integrate\lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L8804)
- [`math\integrate\lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L8805)
- [`math\integrate\lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8806)
- [`math\integrate\lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/math.lm2#L8807)
- [`math\integrate\lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L8808)
- [`math\integrate\lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L8809)
- [`math\integrate\lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8810)
- [`math\integrate\lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/math.lm2#L8811)
- [`math\integrate\lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L8812)
- [`math\integrate\lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/math.lm2#L8813)
- [`math\integrate\lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L8814)
- [`math\integrate\lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8815)
- [`math\integrate\lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/math.lm2#L8827)
- [`math\integrate\lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L8828)
- [`math\integrate\lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L8829)
- [`math\integrate\lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8830)
- [`math\integrate\lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/math.lm2#L8831)
- [`math\integrate\lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L8832)
- [`math\integrate\lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/math.lm2#L8833)
- [`math\integrate\lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/math.lm2#L8834)
- [`math\integrate\lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L8835)
- [`math\integrate\lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8836)
- [`math\integrate\lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/math.lm2#L8837)
- [`math\integrate\lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L8838)
- [`math\integrate\lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/math.lm2#L8839)
- [`math\integrate\lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L8840)
- [`math\integrate\lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/math.lm2#L8841)
- [`math\integrate\lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/math.lm2#L8842)
- [`math\integrate\lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/math.lm2#L8843)
- [`math\integrate\lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/math.lm2#L8844)
- [`math\integrate\lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/math.lm2#L8845)
- [`math\integrate\lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/math.lm2#L8846)
- [`math\integrate\lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/math.lm2#L8847)
- [`math\integrate\lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/math.lm2#L8848)
- [`math\integrate\lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/math.lm2#L8849)
- [`math\integrate\lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/math.lm2#L8850)
- [`math\integrate\lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/math.lm2#L8851)
- [`math\integrate\lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/math.lm2#L8852)
- [`math\integrate\lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/math.lm2#L8853)
- [`math\integrate\lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/math.lm2#L8854)
- [`math\integrate\lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/math.lm2#L8855)
- [`math\integrate\lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/math.lm2#L8856)
- [`math\integrate\lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/math.lm2#L8857)
- [`math\integrate\lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/math.lm2#L8858)
- [`math\integrate\lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8859)
- [`math\integrate\lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/math.lm2#L8862)
- [`math\integrate\lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L8863)
- [`math\integrate\lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/math.lm2#L8864)
- [`math\integrate\lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L8865)
- [`math\integrate\lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L8866)
- [`math\integrate\lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8867)
- [`math\integrate\lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8868)
- [`math\integrate\lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/math.lm2#L8869)
- [`math\integrate\lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L8870)
- [`math\integrate\lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/math.lm2#L8871)
- [`math\integrate\lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L8872)
- [`math\integrate\lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L8873)
- [`math\integrate\lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8874)
- [`math\integrate\lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8875)
- [`math\integrate\lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L8876)
- [`math\integrate\lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L8877)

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

- [`math\integrate\lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8878)
- [`math\integrate\lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/math.lm2#L8879)
- [`math\integrate\lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8880)
- [`math\integrate\lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/math.lm2#L8881)
- [`math\integrate\lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/math.lm2#L8882)
- [`math\integrate\lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/math.lm2#L8903)
- [`math\integrate\lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/math.lm2#L8904)
- [`math\integrate\lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/math.lm2#L8905)
- [`math\integrate\lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/math.lm2#L8906)
- [`math\integrate\lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/math.lm2#L8907)
- [`math\integrate\lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/math.lm2#L8908)
- [`math\integrate\lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/math.lm2#L8909)
- [`math\integrate\lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/math.lm2#L8910)
- [`math\integrate\lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/math.lm2#L8911)
- [`math\integrate\lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/math.lm2#L8912)
- [`math\integrate\lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/math.lm2#L8913)
- [`math\integrate\lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/math.lm2#L8914)
- [`math\integrate\lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/math.lm2#L8915)
- [`math\integrate\lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/math.lm2#L8916)
- [`math\integrate\lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/math.lm2#L8917)
- [`math\integrate\lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/math.lm2#L8918)
- [`math\integrate\lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/math.lm2#L8919)
- [`math\integrate\lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8920)
- [`math\integrate\lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8921)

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

- [`math\integrate\lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/math.lm2#L8891)
- [`math\integrate\lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/math.lm2#L8892)
- [`math\integrate\lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/math.lm2#L8893)
- [`math\integrate\lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/math.lm2#L8923)
- [`math\integrate\lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/math.lm2#L8924)
- [`math\integrate\lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/math.lm2#L8925)
- [`math\integrate\lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/math.lm2#L8953)
- [`math\integrate\lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/math.lm2#L8965)
- [`math\integrate\lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/math.lm2#L9021)
- [`math\integrate\lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/math.lm2#L9022)
- [`math\integrate\lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/math.lm2#L9023)
- [`math\integrate\lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/math.lm2#L9024)
- [`math\integrate\lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/math.lm2#L9025)
- [`math\integrate\lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/math.lm2#L9026)

<a id="purpose-sphere-ball"></a>
## Spheres, balls and ellipsoids

| Arguments | Meaning and use |
| --- | --- |
| `func` | Synchronous integrand callback evaluating the supplied point. |
| `n`, `dim_num` | Integration-domain dimension. |
| `center` | Domain vertex or center coordinates. |
| `r`, `r1`, `r2`, `r3`, `h` | Radii, height or domain bounds in the coordinate system’s units. |

- [`math\integrate\lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L8756)
- [`math\integrate\lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L8757)
- [`math\integrate\lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L8758)
- [`math\integrate\lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L8759)
- [`math\integrate\lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L8760)
- [`math\integrate\lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L8761)
- [`math\integrate\lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L8762)
- [`math\integrate\lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L8763)
- [`math\integrate\lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8764)
- [`math\integrate\lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8765)
- [`math\integrate\lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8766)
- [`math\integrate\lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8767)
- [`math\integrate\lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/math.lm2#L8818)
- [`math\integrate\lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8819)
- [`math\integrate\lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8826)
- [`math\integrate\lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/math.lm2#L8954)
- [`math\integrate\lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L8955)
- [`math\integrate\lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/math.lm2#L8956)
- [`math\integrate\lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/math.lm2#L8957)
- [`math\integrate\lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8958)
- [`math\integrate\lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/math.lm2#L8959)
- [`math\integrate\lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/math.lm2#L8960)
- [`math\integrate\lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L8961)
- [`math\integrate\lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8962)
- [`math\integrate\lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8963)
- [`math\integrate\lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/math.lm2#L8964)
- [`math\integrate\lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/math.lm2#L8966)
- [`math\integrate\lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8967)
- [`math\integrate\lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L8968)
- [`math\integrate\lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/math.lm2#L8969)
- [`math\integrate\lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L8970)
- [`math\integrate\lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L8971)
- [`math\integrate\lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/math.lm2#L8972)
- [`math\integrate\lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L8973)
- [`math\integrate\lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/math.lm2#L8974)
- [`math\integrate\lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/math.lm2#L8975)
- [`math\integrate\lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L8976)
- [`math\integrate\lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L8977)
- [`math\integrate\lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/math.lm2#L8978)
- [`math\integrate\lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/math.lm2#L8979)
- [`math\integrate\lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/math.lm2#L8980)
- [`math\integrate\lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L8981)
- [`math\integrate\lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8982)
- [`math\integrate\lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/math.lm2#L8983)
- [`math\integrate\lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L8984)
- [`math\integrate\lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8985)
- [`math\integrate\lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8986)

<a id="example-capi_2b4c9c5c84be171a"></a>
### Example: `math\integrate\lmx_stroud_ball_unit_volume_3d`

Compute the volume of the three-dimensional unit ball.

```lmx
Examples:
    usage:
        return: double
        run:
            return: math\integrate\lmx_stroud_ball_unit_volume_3d()
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_stroud_rule\Examples\usage\run()
```

Results in order: `4.1887902047863905`. Tolerance: `0.000000000001`.


The example check expects: `4.1887902047863905`.

[LMX example](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx#L54)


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

- [`math\integrate\lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8783)
- [`math\integrate\lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/math.lm2#L8946)
- [`math\integrate\lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/math.lm2#L8947)
- [`math\integrate\lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L8948)
- [`math\integrate\lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/math.lm2#L8949)
- [`math\integrate\lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L8950)
- [`math\integrate\lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8951)
- [`math\integrate\lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8952)
- [`math\integrate\lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/math.lm2#L8992)
- [`math\integrate\lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/math.lm2#L8993)
- [`math\integrate\lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/math.lm2#L8994)
- [`math\integrate\lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/math.lm2#L8995)
- [`math\integrate\lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/math.lm2#L8996)
- [`math\integrate\lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L8997)
- [`math\integrate\lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8998)
- [`math\integrate\lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/math.lm2#L8999)
- [`math\integrate\lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L9010)
- [`math\integrate\lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/math.lm2#L9011)
- [`math\integrate\lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/math.lm2#L9012)
- [`math\integrate\lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/math.lm2#L9013)
- [`math\integrate\lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/math.lm2#L9014)
- [`math\integrate\lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/math.lm2#L9015)
- [`math\integrate\lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/math.lm2#L9016)
- [`math\integrate\lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/math.lm2#L9017)
- [`math\integrate\lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L9018)
- [`math\integrate\lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L9019)
- [`math\integrate\lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/math.lm2#L9020)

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

- [`math\integrate\lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L8820)
- [`math\integrate\lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L8821)
- [`math\integrate\lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8822)
- [`math\integrate\lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/math.lm2#L8942)
- [`math\integrate\lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/math.lm2#L8943)
- [`math\integrate\lmx_stroud_square_sum`](../../docs/core_catalog/bindings/math.lm2#L8987)
- [`math\integrate\lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/math.lm2#L8988)
- [`math\integrate\lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/math.lm2#L8989)
- [`math\integrate\lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L8990)
- [`math\integrate\lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/math.lm2#L9005)
- [`math\integrate\lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/math.lm2#L9006)
- [`math\integrate\lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/math.lm2#L9007)
- [`math\integrate\lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L9008)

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

- [`math\integrate\lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/math.lm2#L8771)
- [`math\integrate\lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8772)
- [`math\integrate\lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/math.lm2#L8773)
- [`math\integrate\lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8774)
- [`math\integrate\lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8775)
- [`math\integrate\lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8776)
- [`math\integrate\lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/math.lm2#L8777)
- [`math\integrate\lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/math.lm2#L8778)
- [`math\integrate\lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/math.lm2#L8779)
- [`math\integrate\lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/math.lm2#L8780)
- [`math\integrate\lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/math.lm2#L8781)
- [`math\integrate\lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8782)
- [`math\integrate\lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/math.lm2#L8784)
- [`math\integrate\lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/math.lm2#L8785)
- [`math\integrate\lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/math.lm2#L8786)
- [`math\integrate\lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L8816)
- [`math\integrate\lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8817)
- [`math\integrate\lmx_stroud_torus_1`](../../docs/core_catalog/bindings/math.lm2#L9000)
- [`math\integrate\lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/math.lm2#L9001)
- [`math\integrate\lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/math.lm2#L9002)
- [`math\integrate\lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/math.lm2#L9003)
- [`math\integrate\lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/math.lm2#L9004)
- [`math\integrate\lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L9009)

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

- [`math\integrate\lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/math.lm2#L8665)
- [`math\integrate\lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/math.lm2#L8666)
- [`math\integrate\lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/math.lm2#L8667)
- [`math\integrate\lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/math.lm2#L8668)
- [`math\integrate\lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/math.lm2#L8669)
- [`math\integrate\lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/math.lm2#L8670)
- [`math\integrate\lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/math.lm2#L8671)
- [`math\integrate\lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/math.lm2#L8672)
- [`math\integrate\lmx_sparse_cc`](../../docs/core_catalog/bindings/math.lm2#L8697)
- [`math\integrate\lmx_sparse_cce_order`](../../docs/core_catalog/bindings/math.lm2#L8698)
- [`math\integrate\lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/math.lm2#L8699)
- [`math\integrate\lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/math.lm2#L8700)
- [`math\integrate\lmx_sparse_gqn`](../../docs/core_catalog/bindings/math.lm2#L8706)
- [`math\integrate\lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/math.lm2#L8707)
- [`math\integrate\lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/math.lm2#L8708)
- [`math\integrate\lmx_sparse_gqu`](../../docs/core_catalog/bindings/math.lm2#L8709)
- [`math\integrate\lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/math.lm2#L8710)
- [`math\integrate\lmx_sparse_kpn`](../../docs/core_catalog/bindings/math.lm2#L8724)
- [`math\integrate\lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/math.lm2#L8725)
- [`math\integrate\lmx_sparse_kpu`](../../docs/core_catalog/bindings/math.lm2#L8726)
- [`math\integrate\lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/math.lm2#L8727)
- [`math\integrate\lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/math.lm2#L8731)
- [`math\integrate\lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L8750)
- [`math\integrate\lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/math.lm2#L8751)
- [`math\integrate\lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L8944)

<a id="example-capi_3f328afa80aba66f"></a>
### Example: `math\integrate\lmx_sparse_cce_order`

Compute the Clenshaw-Curtis exponential rule order at level 3.

```lmx
Examples:
    usage:
        int: l 3
        return: int
        run:
            return: math\integrate\lmx_sparse_cce_order(l := l)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_sparse_grid_hw\Examples\usage\run(3)
C99Help_base_sparse_grid_hw\Examples\usage\run(1)
```

Results in order: `5`, `1`.


The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx#L55)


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

- [`math\integrate\lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/math.lm2#L8701)
- [`math\integrate\lmx_sparse_fn_value`](../../docs/core_catalog/bindings/math.lm2#L8702)
- [`math\integrate\lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/math.lm2#L8703)
- [`math\integrate\lmx_sparse_fu_value`](../../docs/core_catalog/bindings/math.lm2#L8704)
- [`math\integrate\lmx_sparse_get_seq`](../../docs/core_catalog/bindings/math.lm2#L8705)
- [`math\integrate\lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/math.lm2#L8711)
- [`math\integrate\lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L8712)
- [`math\integrate\lmx_sparse_i4_max`](../../docs/core_catalog/bindings/math.lm2#L8713)
- [`math\integrate\lmx_sparse_i4_min`](../../docs/core_catalog/bindings/math.lm2#L8714)
- [`math\integrate\lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/math.lm2#L8715)
- [`math\integrate\lmx_sparse_i4_power`](../../docs/core_catalog/bindings/math.lm2#L8716)
- [`math\integrate\lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/math.lm2#L8717)
- [`math\integrate\lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/math.lm2#L8718)
- [`math\integrate\lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/math.lm2#L8719)
- [`math\integrate\lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/math.lm2#L8720)
- [`math\integrate\lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/math.lm2#L8721)
- [`math\integrate\lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L8722)
- [`math\integrate\lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L8723)
- [`math\integrate\lmx_sparse_num_seq`](../../docs/core_catalog/bindings/math.lm2#L8728)
- [`math\integrate\lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/math.lm2#L8729)
- [`math\integrate\lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/math.lm2#L8730)
- [`math\integrate\lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L8732)
- [`math\integrate\lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/math.lm2#L8733)
- [`math\integrate\lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/math.lm2#L8734)
- [`math\integrate\lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/math.lm2#L8735)
- [`math\integrate\lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/math.lm2#L8736)
- [`math\integrate\lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L8737)
- [`math\integrate\lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L8738)
- [`math\integrate\lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/math.lm2#L8739)
- [`math\integrate\lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L8740)
- [`math\integrate\lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/math.lm2#L8741)
- [`math\integrate\lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/math.lm2#L8742)
- [`math\integrate\lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/math.lm2#L8743)
- [`math\integrate\lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L8744)
- [`math\integrate\lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L8745)
- [`math\integrate\lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L8746)
- [`math\integrate\lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/math.lm2#L8747)
- [`math\integrate\lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L8748)
- [`math\integrate\lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L8749)
- [`math\integrate\lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/math.lm2#L8752)
- [`math\integrate\lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/math.lm2#L8753)
- [`math\integrate\lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/math.lm2#L8754)
- [`math\integrate\lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/math.lm2#L8755)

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

- [`math\integrate\c99_quad_dqagi`](../../docs/core_catalog/bindings/math.lm2#L8661)
- [`math\integrate\c99_quad_dqags`](../../docs/core_catalog/bindings/math.lm2#L8662)
- [`math\integrate\c99_quad_dqk21`](../../docs/core_catalog/bindings/math.lm2#L8663)
- [`math\integrate\c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/math.lm2#L8664)
- [`math\integrate\lmx_quadpack_dqag`](../../docs/core_catalog/bindings/math.lm2#L8673)
- [`math\integrate\lmx_quadpack_dqage`](../../docs/core_catalog/bindings/math.lm2#L8674)
- [`math\integrate\lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/math.lm2#L8675)
- [`math\integrate\lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/math.lm2#L8676)
- [`math\integrate\lmx_quadpack_dqags`](../../docs/core_catalog/bindings/math.lm2#L8677)
- [`math\integrate\lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/math.lm2#L8678)
- [`math\integrate\lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/math.lm2#L8679)
- [`math\integrate\lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/math.lm2#L8680)
- [`math\integrate\lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/math.lm2#L8681)
- [`math\integrate\lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/math.lm2#L8682)
- [`math\integrate\lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/math.lm2#L8683)
- [`math\integrate\lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/math.lm2#L8684)
- [`math\integrate\lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/math.lm2#L8685)
- [`math\integrate\lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/math.lm2#L8686)
- [`math\integrate\lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/math.lm2#L8687)
- [`math\integrate\lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/math.lm2#L8688)
- [`math\integrate\lmx_quadpack_dqext`](../../docs/core_catalog/bindings/math.lm2#L8689)
- [`math\integrate\lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/math.lm2#L8690)
- [`math\integrate\lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/math.lm2#L8691)
- [`math\integrate\lmx_quadpack_dqng`](../../docs/core_catalog/bindings/math.lm2#L8692)
- [`math\integrate\lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/math.lm2#L8693)
- [`math\integrate\lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/math.lm2#L8694)
- [`math\integrate\lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/math.lm2#L8695)
- [`math\integrate\lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/math.lm2#L8696)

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
            return: math\integrate\lmx_quadpack_dqwgtc(x := x; c := c; p2 := p2; p3 := p3; p4 := p4; kp := kp)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_cquadpack\Examples\usage\run(3.0, 1.0, 0.0, 0.0, 0.0, 0)
```

Results in order: `0.5`.


The example check expects: `0.5`.

[LMX example](../../docs/core_catalog/bindings/base_cquadpack.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/base_cquadpack.help.lmx#L60)


<a id="purpose-moments"></a>
## Moments, monomials and exact integrals

Exact monomial integrals and region volumes allow numerical rules to be checked against functions with known results.

| Arguments | Meaning and use |
| --- | --- |
| `expon`, `dim_num`, `n` | Coordinate exponents of the monomial and domain dimension. |
| `x`, `y`, `z`, `v`, `point_num` | Evaluation points and their count, or domain vertices. |
| `alpha`, `beta`, `r`, `r1`, `r2`, `theta1`, `theta2`, `h` | Weight and geometry parameters; sector angles are in radians. |

- [`math\integrate\lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8768)
- [`math\integrate\lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8769)
- [`math\integrate\lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8770)
- [`math\integrate\lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8823)
- [`math\integrate\lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8860)
- [`math\integrate\lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L8861)
- [`math\integrate\lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8895)
- [`math\integrate\lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8896)
- [`math\integrate\lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8897)
- [`math\integrate\lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/math.lm2#L8898)
- [`math\integrate\lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8900)
- [`math\integrate\lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8901)
- [`math\integrate\lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L8902)

<a id="purpose-utilities"></a>
## Numeric support operations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `n` | Numeric arrays/vectors and their size. |
| `i`, `j`, `i1`, `i2`, `k`, `in`, `iout` | Indices, bounds or indices of elements being permuted. |
| `pivot`, `more` | Pivot permutation and iteration-continuation state. |
| `func`, `center`, `r`, `theta1` | Function callback and geometric evaluation parameters. |

- [`math\integrate\lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/math.lm2#L8824)
- [`math\integrate\lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/math.lm2#L8825)
- [`math\integrate\lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/math.lm2#L8883)
- [`math\integrate\lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L8884)
- [`math\integrate\lmx_stroud_i4_max`](../../docs/core_catalog/bindings/math.lm2#L8885)
- [`math\integrate\lmx_stroud_i4_min`](../../docs/core_catalog/bindings/math.lm2#L8886)
- [`math\integrate\lmx_stroud_i4_power`](../../docs/core_catalog/bindings/math.lm2#L8887)
- [`math\integrate\lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L8888)
- [`math\integrate\lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/math.lm2#L8889)
- [`math\integrate\lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/math.lm2#L8890)
- [`math\integrate\lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/math.lm2#L8894)
- [`math\integrate\lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L8899)
- [`math\integrate\lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/math.lm2#L8922)
- [`math\integrate\lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/math.lm2#L8926)
- [`math\integrate\lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/math.lm2#L8927)
- [`math\integrate\lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/math.lm2#L8928)
- [`math\integrate\lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/math.lm2#L8929)
- [`math\integrate\lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/math.lm2#L8930)
- [`math\integrate\lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/math.lm2#L8931)
- [`math\integrate\lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/math.lm2#L8932)
- [`math\integrate\lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/math.lm2#L8933)
- [`math\integrate\lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L8934)
- [`math\integrate\lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/math.lm2#L8935)
- [`math\integrate\lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/math.lm2#L8936)
- [`math\integrate\lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L8937)
- [`math\integrate\lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/math.lm2#L8938)
- [`math\integrate\lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/math.lm2#L8939)
- [`math\integrate\lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L8940)
- [`math\integrate\lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/math.lm2#L8941)
- [`math\integrate\lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/math.lm2#L8945)
- [`math\integrate\lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/math.lm2#L8991)
- [`math\integrate\lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/math.lm2#L9027)

[All operator groups](../operators.en.md)
