# Численное интегрирование

Численное интегрирование — библиотеки CQUADPACK, Sparse Grid HW и Stroud Rule.

[Все группы операторов](../operators.ru.md)

Группа: `math\integrate`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| CQUADPACK | [Справка](../../docs/core_catalog/bindings/base_cquadpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_cquadpack.lm3) | [Каталог](../../docs/core_catalog/catalog/base_cquadpack.lmx) |
| Sparse Grid HW | [Справка](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3) | [Каталог](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx) |
| Stroud Rule | [Справка](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stroud_rule.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stroud_rule.lmx) |

## Содержание

- [Области с весовыми функциями](#purpose-weighted-regions)
- [Многоугольники и многогранники](#purpose-polygons)
- [Одномерные и составные квадратуры](#purpose-quadrature)
- [Сферы, шары и эллипсоиды](#purpose-sphere-ball)
- [Симплексы, треугольники и тетраэдры](#purpose-simplex)
- [Прямоугольные области](#purpose-box)
- [Круги, кольца, конусы и торы](#purpose-round-regions)
- [Квадратурные узлы и веса](#purpose-gauss)
- [Разреженные сетки](#purpose-sparse)
- [Адаптивное интегрирование](#purpose-adaptive)
- [Моменты, мономы и точные интегралы](#purpose-moments)
- [Числовые вспомогательные операции](#purpose-utilities)

<a id="purpose-weighted-regions"></a>
## Области с весовыми функциями

- [`math\integrate\lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L249)
- [`math\integrate\lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L250)
- [`math\integrate\lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L251)
- [`math\integrate\lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L252)
- [`math\integrate\lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L253)
- [`math\integrate\lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L254)
- [`math\integrate\lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L255)
- [`math\integrate\lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L256)
- [`math\integrate\lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L257)
- [`math\integrate\lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L258)
- [`math\integrate\lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L259)
- [`math\integrate\lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L260)
- [`math\integrate\lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L261)
- [`math\integrate\lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L262)
- [`math\integrate\lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L263)
- [`math\integrate\lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L264)
- [`math\integrate\lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L265)
- [`math\integrate\lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L266)
- [`math\integrate\lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L267)
- [`math\integrate\lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L268)
- [`math\integrate\lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L269)
- [`math\integrate\lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L270)
- [`math\integrate\lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L271)
- [`math\integrate\lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L272)
- [`math\integrate\lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L273)
- [`math\integrate\lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L274)
- [`math\integrate\lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L275)
- [`math\integrate\lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L276)
- [`math\integrate\lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L277)
- [`math\integrate\lmx_stroud_en_r2_01_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L289)
- [`math\integrate\lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L290)
- [`math\integrate\lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L291)
- [`math\integrate\lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L292)
- [`math\integrate\lmx_stroud_en_r2_03_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L293)
- [`math\integrate\lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L294)
- [`math\integrate\lmx_stroud_en_r2_03_2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L295)
- [`math\integrate\lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L296)
- [`math\integrate\lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L297)
- [`math\integrate\lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L298)
- [`math\integrate\lmx_stroud_en_r2_05_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L299)
- [`math\integrate\lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L300)
- [`math\integrate\lmx_stroud_en_r2_05_2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L301)
- [`math\integrate\lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L302)
- [`math\integrate\lmx_stroud_en_r2_05_3`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L303)
- [`math\integrate\lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L304)
- [`math\integrate\lmx_stroud_en_r2_05_4`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L305)
- [`math\integrate\lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L306)
- [`math\integrate\lmx_stroud_en_r2_05_5`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L307)
- [`math\integrate\lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L308)
- [`math\integrate\lmx_stroud_en_r2_05_6`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L309)
- [`math\integrate\lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L310)
- [`math\integrate\lmx_stroud_en_r2_07_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L311)
- [`math\integrate\lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L312)
- [`math\integrate\lmx_stroud_en_r2_07_2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L313)
- [`math\integrate\lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L314)
- [`math\integrate\lmx_stroud_en_r2_07_3`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L315)
- [`math\integrate\lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L316)
- [`math\integrate\lmx_stroud_en_r2_09_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L317)
- [`math\integrate\lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L318)
- [`math\integrate\lmx_stroud_en_r2_11_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L319)
- [`math\integrate\lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L320)
- [`math\integrate\lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L321)
- [`math\integrate\lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L324)
- [`math\integrate\lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L325)
- [`math\integrate\lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L326)
- [`math\integrate\lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L327)
- [`math\integrate\lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L328)
- [`math\integrate\lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L329)
- [`math\integrate\lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L330)
- [`math\integrate\lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L331)
- [`math\integrate\lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L332)
- [`math\integrate\lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L333)
- [`math\integrate\lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L334)
- [`math\integrate\lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L335)
- [`math\integrate\lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L336)
- [`math\integrate\lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L337)
- [`math\integrate\lmx_stroud_gw_02_xiu`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L338)
- [`math\integrate\lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L339)

<a id="purpose-polygons"></a>
## Многоугольники и многогранники

- [`math\integrate\lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L340)
- [`math\integrate\lmx_stroud_hexagon_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L341)
- [`math\integrate\lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L342)
- [`math\integrate\lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L343)
- [`math\integrate\lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L344)
- [`math\integrate\lmx_stroud_polygon_1_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L365)
- [`math\integrate\lmx_stroud_polygon_x_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L366)
- [`math\integrate\lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L367)
- [`math\integrate\lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L368)
- [`math\integrate\lmx_stroud_polygon_y_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L369)
- [`math\integrate\lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L370)
- [`math\integrate\lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L371)
- [`math\integrate\lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L372)
- [`math\integrate\lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L373)
- [`math\integrate\lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L374)
- [`math\integrate\lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L375)
- [`math\integrate\lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L376)
- [`math\integrate\lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L377)
- [`math\integrate\lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L378)
- [`math\integrate\lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L379)
- [`math\integrate\lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L380)
- [`math\integrate\lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L381)
- [`math\integrate\lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L382)
- [`math\integrate\lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L383)

<a id="purpose-quadrature"></a>
## Одномерные и составные квадратуры

- [`math\integrate\lmx_stroud_legendre_set`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L353)
- [`math\integrate\lmx_stroud_legendre_set_x1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L354)
- [`math\integrate\lmx_stroud_legendre_set_x2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L355)
- [`math\integrate\lmx_stroud_qmult_1d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L385)
- [`math\integrate\lmx_stroud_qmult_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L386)
- [`math\integrate\lmx_stroud_qmult_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L387)
- [`math\integrate\lmx_stroud_sin_power_int`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L415)
- [`math\integrate\lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L427)
- [`math\integrate\lmx_stroud_tvec_even`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L483)
- [`math\integrate\lmx_stroud_tvec_even2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L484)
- [`math\integrate\lmx_stroud_tvec_even3`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L485)
- [`math\integrate\lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L486)
- [`math\integrate\lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L487)
- [`math\integrate\lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L488)

<a id="purpose-sphere-ball"></a>
## Сферы, шары и эллипсоиды

- [`math\integrate\lmx_stroud_ball_f1_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L218)
- [`math\integrate\lmx_stroud_ball_f3_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L219)
- [`math\integrate\lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L220)
- [`math\integrate\lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L221)
- [`math\integrate\lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L222)
- [`math\integrate\lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L223)
- [`math\integrate\lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L224)
- [`math\integrate\lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L225)
- [`math\integrate\lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L226)
- [`math\integrate\lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L227)
- [`math\integrate\lmx_stroud_ball_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L228)
- [`math\integrate\lmx_stroud_ball_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L229)
- [`math\integrate\lmx_stroud_cube_shell_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L280)
- [`math\integrate\lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L281)
- [`math\integrate\lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L288)
- [`math\integrate\lmx_stroud_sphere_05_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L416)
- [`math\integrate\lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L417)
- [`math\integrate\lmx_stroud_sphere_area_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L418)
- [`math\integrate\lmx_stroud_sphere_area_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L419)
- [`math\integrate\lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L420)
- [`math\integrate\lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L421)
- [`math\integrate\lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L422)
- [`math\integrate\lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L423)
- [`math\integrate\lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L424)
- [`math\integrate\lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L425)
- [`math\integrate\lmx_stroud_sphere_k`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L426)
- [`math\integrate\lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L428)
- [`math\integrate\lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L429)
- [`math\integrate\lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L430)
- [`math\integrate\lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L431)
- [`math\integrate\lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L432)
- [`math\integrate\lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L433)
- [`math\integrate\lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L434)
- [`math\integrate\lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L435)
- [`math\integrate\lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L436)
- [`math\integrate\lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L437)
- [`math\integrate\lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L438)
- [`math\integrate\lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L439)
- [`math\integrate\lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L440)
- [`math\integrate\lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L441)
- [`math\integrate\lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L442)
- [`math\integrate\lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L443)
- [`math\integrate\lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L444)
- [`math\integrate\lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L445)
- [`math\integrate\lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L446)
- [`math\integrate\lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L447)
- [`math\integrate\lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L448)

<a id="example-capi_2b4c9c5c84be171a"></a>
### Пример: `math\integrate\lmx_stroud_ball_unit_volume_3d`

Вычисление объёма трёхмерного единичного шара.

```lmx
Examples:
    usage:
        return: double
        run:
            return: C99Direct_capi_2b4c9c5c84be171a\invoke()
```

В проверке примера ожидается: `4.1887902047863905`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx)

<a id="purpose-simplex"></a>
## Симплексы, треугольники и тетраэдры

- [`math\integrate\lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L245)
- [`math\integrate\lmx_stroud_simplex_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L408)
- [`math\integrate\lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L409)
- [`math\integrate\lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L410)
- [`math\integrate\lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L411)
- [`math\integrate\lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L412)
- [`math\integrate\lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L413)
- [`math\integrate\lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L414)
- [`math\integrate\lmx_stroud_tetra_07`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L454)
- [`math\integrate\lmx_stroud_tetra_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L455)
- [`math\integrate\lmx_stroud_tetra_tproduct`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L456)
- [`math\integrate\lmx_stroud_tetra_unit_set`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L457)
- [`math\integrate\lmx_stroud_tetra_unit_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L458)
- [`math\integrate\lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L459)
- [`math\integrate\lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L460)
- [`math\integrate\lmx_stroud_tetra_volume`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L461)
- [`math\integrate\lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L472)
- [`math\integrate\lmx_stroud_triangle_sub`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L473)
- [`math\integrate\lmx_stroud_triangle_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L474)
- [`math\integrate\lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L475)
- [`math\integrate\lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L476)
- [`math\integrate\lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L477)
- [`math\integrate\lmx_stroud_triangle_unit_set`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L478)
- [`math\integrate\lmx_stroud_triangle_unit_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L479)
- [`math\integrate\lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L480)
- [`math\integrate\lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L481)
- [`math\integrate\lmx_stroud_triangle_volume`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L482)

<a id="purpose-box"></a>
## Прямоугольные области

- [`math\integrate\lmx_stroud_cube_unit_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L282)
- [`math\integrate\lmx_stroud_cube_unit_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L283)
- [`math\integrate\lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L284)
- [`math\integrate\lmx_stroud_rectangle_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L404)
- [`math\integrate\lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L405)
- [`math\integrate\lmx_stroud_square_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L449)
- [`math\integrate\lmx_stroud_square_unit_set`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L450)
- [`math\integrate\lmx_stroud_square_unit_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L451)
- [`math\integrate\lmx_stroud_square_unit_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L452)
- [`math\integrate\lmx_stroud_torus_square_14c`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L467)
- [`math\integrate\lmx_stroud_torus_square_5c2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L468)
- [`math\integrate\lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L469)
- [`math\integrate\lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L470)

<a id="purpose-round-regions"></a>
## Круги, кольца, конусы и торы

- [`math\integrate\lmx_stroud_circle_annulus`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L233)
- [`math\integrate\lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L234)
- [`math\integrate\lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L235)
- [`math\integrate\lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L236)
- [`math\integrate\lmx_stroud_circle_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L237)
- [`math\integrate\lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L238)
- [`math\integrate\lmx_stroud_circle_cum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L239)
- [`math\integrate\lmx_stroud_circle_rt_set`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L240)
- [`math\integrate\lmx_stroud_circle_rt_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L241)
- [`math\integrate\lmx_stroud_circle_rt_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L242)
- [`math\integrate\lmx_stroud_circle_sector`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L243)
- [`math\integrate\lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L244)
- [`math\integrate\lmx_stroud_circle_xy_set`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L246)
- [`math\integrate\lmx_stroud_circle_xy_size`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L247)
- [`math\integrate\lmx_stroud_circle_xy_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L248)
- [`math\integrate\lmx_stroud_cone_unit_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L278)
- [`math\integrate\lmx_stroud_cone_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L279)
- [`math\integrate\lmx_stroud_torus_1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L462)
- [`math\integrate\lmx_stroud_torus_14s`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L463)
- [`math\integrate\lmx_stroud_torus_5s2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L464)
- [`math\integrate\lmx_stroud_torus_6s2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L465)
- [`math\integrate\lmx_stroud_torus_area_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L466)
- [`math\integrate\lmx_stroud_torus_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L471)

<a id="purpose-gauss"></a>
## Квадратурные узлы и веса

- [`math\integrate\lmx_quadpack_G_K15`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L87)
- [`math\integrate\lmx_quadpack_G_K15I`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L88)
- [`math\integrate\lmx_quadpack_G_K15W`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L89)
- [`math\integrate\lmx_quadpack_G_K21`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L90)
- [`math\integrate\lmx_quadpack_G_K31`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L91)
- [`math\integrate\lmx_quadpack_G_K41`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L92)
- [`math\integrate\lmx_quadpack_G_K51`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L93)
- [`math\integrate\lmx_quadpack_G_K61`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L94)
- [`math\integrate\lmx_sparse_cc`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L78)
- [`math\integrate\lmx_sparse_cce_order`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L79)
- [`math\integrate\lmx_sparse_ccl_order`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L80)
- [`math\integrate\lmx_sparse_ccs_order`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L81)
- [`math\integrate\lmx_sparse_gqn`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L87)
- [`math\integrate\lmx_sparse_gqn2_order`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L88)
- [`math\integrate\lmx_sparse_gqn_order`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L89)
- [`math\integrate\lmx_sparse_gqu`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L90)
- [`math\integrate\lmx_sparse_gqu_order`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L91)
- [`math\integrate\lmx_sparse_kpn`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L105)
- [`math\integrate\lmx_sparse_kpn_order`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L106)
- [`math\integrate\lmx_sparse_kpu`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L107)
- [`math\integrate\lmx_sparse_kpu_order`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L108)
- [`math\integrate\lmx_sparse_quad_rule_print`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L112)
- [`math\integrate\lmx_sparse_rule_adjust`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L131)
- [`math\integrate\lmx_sparse_rule_sort`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L132)
- [`math\integrate\lmx_stroud_rule_adjust`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L406)

<a id="example-capi_3f328afa80aba66f"></a>
### Пример: `math\integrate\lmx_sparse_cce_order`

Вычисление порядка экспоненциального правила Кленшоу — Кёртиса для уровня 3.

```lmx
Examples:
    usage:
        int: l 3
        return: int
        run:
            return: C99Direct_capi_3f328afa80aba66f\invoke(l := l)
```

В проверке примера ожидается: `5`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx)

<a id="purpose-sparse"></a>
## Разреженные сетки

- [`math\integrate\lmx_sparse_fn_integral`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L82)
- [`math\integrate\lmx_sparse_fn_value`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L83)
- [`math\integrate\lmx_sparse_fu_integral`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L84)
- [`math\integrate\lmx_sparse_fu_value`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L85)
- [`math\integrate\lmx_sparse_get_seq`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L86)
- [`math\integrate\lmx_sparse_i4_choose`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L92)
- [`math\integrate\lmx_sparse_i4_factorial2`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L93)
- [`math\integrate\lmx_sparse_i4_max`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L94)
- [`math\integrate\lmx_sparse_i4_min`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L95)
- [`math\integrate\lmx_sparse_i4_mop`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L96)
- [`math\integrate\lmx_sparse_i4_power`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L97)
- [`math\integrate\lmx_sparse_i4mat_print`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L98)
- [`math\integrate\lmx_sparse_i4mat_print_some`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L99)
- [`math\integrate\lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L100)
- [`math\integrate\lmx_sparse_i4vec_print`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L101)
- [`math\integrate\lmx_sparse_i4vec_product`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L102)
- [`math\integrate\lmx_sparse_i4vec_sum`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L103)
- [`math\integrate\lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L104)
- [`math\integrate\lmx_sparse_num_seq`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L109)
- [`math\integrate\lmx_sparse_nwspgr`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L110)
- [`math\integrate\lmx_sparse_nwspgr_size`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L111)
- [`math\integrate\lmx_sparse_r8_uniform_01`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L113)
- [`math\integrate\lmx_sparse_r8cvv_offset`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L114)
- [`math\integrate\lmx_sparse_r8cvv_print`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L115)
- [`math\integrate\lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L116)
- [`math\integrate\lmx_sparse_r8cvv_rset`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L117)
- [`math\integrate\lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L118)
- [`math\integrate\lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L119)
- [`math\integrate\lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L120)
- [`math\integrate\lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L121)
- [`math\integrate\lmx_sparse_r8vec_copy`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L122)
- [`math\integrate\lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L123)
- [`math\integrate\lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L124)
- [`math\integrate\lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L125)
- [`math\integrate\lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L126)
- [`math\integrate\lmx_sparse_r8vec_print`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L127)
- [`math\integrate\lmx_sparse_r8vec_sum`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L128)
- [`math\integrate\lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L129)
- [`math\integrate\lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L130)
- [`math\integrate\lmx_sparse_sort_heap_external`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L133)
- [`math\integrate\lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L134)
- [`math\integrate\lmx_sparse_tensor_product`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L135)
- [`math\integrate\lmx_sparse_tensor_product_cell`](../../docs/core_catalog/catalog/base_sparse_grid_hw.lmx#L136)

<a id="purpose-adaptive"></a>
## Адаптивное интегрирование

- [`math\integrate\c99_quad_dqagi`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L57)
- [`math\integrate\c99_quad_dqags`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L58)
- [`math\integrate\c99_quad_dqk21`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L59)
- [`math\integrate\c99_quad_qmc_sobol`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L61)
- [`math\integrate\lmx_quadpack_dqag`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L96)
- [`math\integrate\lmx_quadpack_dqage`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L97)
- [`math\integrate\lmx_quadpack_dqagi`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L98)
- [`math\integrate\lmx_quadpack_dqagp`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L99)
- [`math\integrate\lmx_quadpack_dqags`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L100)
- [`math\integrate\lmx_quadpack_dqawc`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L101)
- [`math\integrate\lmx_quadpack_dqawce`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L102)
- [`math\integrate\lmx_quadpack_dqawf`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L103)
- [`math\integrate\lmx_quadpack_dqawfe`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L104)
- [`math\integrate\lmx_quadpack_dqawo`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L105)
- [`math\integrate\lmx_quadpack_dqaws`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L106)
- [`math\integrate\lmx_quadpack_dqawse`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L107)
- [`math\integrate\lmx_quadpack_dqc25c`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L108)
- [`math\integrate\lmx_quadpack_dqc25o`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L109)
- [`math\integrate\lmx_quadpack_dqc25s`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L110)
- [`math\integrate\lmx_quadpack_dqcheb`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L111)
- [`math\integrate\lmx_quadpack_dqext`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L112)
- [`math\integrate\lmx_quadpack_dqfour`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L113)
- [`math\integrate\lmx_quadpack_dqmomo`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L114)
- [`math\integrate\lmx_quadpack_dqng`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L115)
- [`math\integrate\lmx_quadpack_dqsort`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L116)
- [`math\integrate\lmx_quadpack_dqwgtc`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L117)
- [`math\integrate\lmx_quadpack_dqwgto`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L118)
- [`math\integrate\lmx_quadpack_dqwgts`](../../docs/core_catalog/catalog/base_cquadpack.lmx#L119)

<a id="example-capi_1ac1cfcc2ebda39f"></a>
### Пример: `math\integrate\lmx_quadpack_dqwgtc`

Вычисление веса Коши 1/(x-c) при x=3 и c=1.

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

В проверке примера ожидается: `0.5`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_cquadpack.help.lmx)

<a id="purpose-moments"></a>
## Моменты, мономы и точные интегралы

- [`math\integrate\lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L230)
- [`math\integrate\lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L231)
- [`math\integrate\lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L232)
- [`math\integrate\lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L285)
- [`math\integrate\lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L322)
- [`math\integrate\lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L323)
- [`math\integrate\lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L357)
- [`math\integrate\lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L358)
- [`math\integrate\lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L359)
- [`math\integrate\lmx_stroud_monomial_value`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L360)
- [`math\integrate\lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L362)
- [`math\integrate\lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L363)
- [`math\integrate\lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L364)

<a id="purpose-utilities"></a>
## Числовые вспомогательные операции

- [`math\integrate\lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L286)
- [`math\integrate\lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L287)
- [`math\integrate\lmx_stroud_i4_factorial`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L345)
- [`math\integrate\lmx_stroud_i4_factorial2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L346)
- [`math\integrate\lmx_stroud_i4_max`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L347)
- [`math\integrate\lmx_stroud_i4_min`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L348)
- [`math\integrate\lmx_stroud_i4_power`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L349)
- [`math\integrate\lmx_stroud_i4vec_sum`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L350)
- [`math\integrate\lmx_stroud_i4vec_zero`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L351)
- [`math\integrate\lmx_stroud_ksub_next2`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L352)
- [`math\integrate\lmx_stroud_lens_half_2d`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L356)
- [`math\integrate\lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L361)
- [`math\integrate\lmx_stroud_qmdpt`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L384)
- [`math\integrate\lmx_stroud_r8_asin`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L388)
- [`math\integrate\lmx_stroud_r8_choose`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L389)
- [`math\integrate\lmx_stroud_r8_factorial`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L390)
- [`math\integrate\lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L391)
- [`math\integrate\lmx_stroud_r8_mop`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L392)
- [`math\integrate\lmx_stroud_r8_psi`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L393)
- [`math\integrate\lmx_stroud_r8_swap`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L394)
- [`math\integrate\lmx_stroud_r8_swap3`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L395)
- [`math\integrate\lmx_stroud_r8_uniform_01`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L396)
- [`math\integrate\lmx_stroud_r8ge_det`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L397)
- [`math\integrate\lmx_stroud_r8ge_fa`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L398)
- [`math\integrate\lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L399)
- [`math\integrate\lmx_stroud_r8vec_even_select`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L400)
- [`math\integrate\lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L401)
- [`math\integrate\lmx_stroud_r8vec_print`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L402)
- [`math\integrate\lmx_stroud_r8vec_zero`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L403)
- [`math\integrate\lmx_stroud_s_len_trim`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L407)
- [`math\integrate\lmx_stroud_subset_gray_next`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L453)
- [`math\integrate\lmx_stroud_vec_lex_next`](../../docs/core_catalog/catalog/base_stroud_rule.lmx#L489)

[Все группы операторов](../operators.ru.md)
