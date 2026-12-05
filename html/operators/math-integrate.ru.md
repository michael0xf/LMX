# Численное интегрирование

Численное интегрирование — библиотеки CQUADPACK, Sparse Grid HW и Stroud Rule.

[Все группы операторов](../operators.ru.md)

Группа: `math\integrate`.

Сначала выберите область интегрирования и вес, затем правило квадратуры или адаптивный алгоритм. Узлы и веса задают взвешенную сумму значений функции; адаптивный метод дополнительно уточняет разбиение по оценке ошибки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CQUADPACK | [Справка](../../docs/core_catalog/bindings/base_cquadpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_cquadpack.lm3) | Численное интегрирование с адаптивным разбиением интервала и весовыми функциями. |
| Sparse Grid HW | [Справка](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sparse_grid_hw.lm3) | Правила Кленшоу — Кёртиса и другие разреженные сетки для многомерного интегрирования. |
| Stroud Rule | [Справка](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stroud_rule.lm3) | Многомерное численное интегрирование и вычисление объёмов областей. |

## Содержание

- [Области с весовыми функциями](#purpose-weighted-regions)
- [Многоугольники и многогранники](#purpose-polygons)
- [Одномерные и составные квадратуры](#purpose-quadrature)
- [Сферы, шары и эллипсоиды](#purpose-sphere-ball)
- [Симплексы, треугольники и тетраэдры](#purpose-simplex)
- [Прямоугольные области](#purpose-box)
- [Круги, кольца, конусы и торы](#purpose-round-regions)
- [Квадратурные правила, узлы и веса](#purpose-gauss)
- [Разреженные сетки](#purpose-sparse)
- [Адаптивное интегрирование](#purpose-adaptive)
- [Моменты, мономы и точные интегралы](#purpose-moments)
- [Числовые вспомогательные операции](#purpose-utilities)

<a id="purpose-weighted-regions"></a>
## Области с весовыми функциями

Вес входит в определение интеграла. Для экспоненциального или другого заданного веса используйте предназначенное для него правило и соответствующую область.

- `math\integrate\lmx_stroud_cn_geg_00_1`
- `math\integrate\lmx_stroud_cn_geg_00_1_size`
- `math\integrate\lmx_stroud_cn_geg_01_1`
- `math\integrate\lmx_stroud_cn_geg_01_1_size`
- `math\integrate\lmx_stroud_cn_geg_02_xiu`
- `math\integrate\lmx_stroud_cn_geg_02_xiu_size`
- `math\integrate\lmx_stroud_cn_geg_03_xiu`
- `math\integrate\lmx_stroud_cn_geg_03_xiu_size`
- `math\integrate\lmx_stroud_cn_geg_monomial_integral`
- `math\integrate\lmx_stroud_cn_jac_00_1`
- `math\integrate\lmx_stroud_cn_jac_00_1_size`
- `math\integrate\lmx_stroud_cn_jac_01_1`
- `math\integrate\lmx_stroud_cn_jac_01_1_size`
- `math\integrate\lmx_stroud_cn_jac_02_xiu`
- `math\integrate\lmx_stroud_cn_jac_02_xiu_size`
- `math\integrate\lmx_stroud_cn_jac_monomial_integral`
- `math\integrate\lmx_stroud_cn_leg_01_1`
- `math\integrate\lmx_stroud_cn_leg_01_1_size`
- `math\integrate\lmx_stroud_cn_leg_02_xiu`
- `math\integrate\lmx_stroud_cn_leg_02_xiu_size`
- `math\integrate\lmx_stroud_cn_leg_03_1`
- `math\integrate\lmx_stroud_cn_leg_03_1_size`
- `math\integrate\lmx_stroud_cn_leg_03_xiu`
- `math\integrate\lmx_stroud_cn_leg_03_xiu_size`
- `math\integrate\lmx_stroud_cn_leg_05_1`
- `math\integrate\lmx_stroud_cn_leg_05_1_size`
- `math\integrate\lmx_stroud_cn_leg_05_2`
- `math\integrate\lmx_stroud_cn_leg_05_2_size`
- `math\integrate\lmx_stroud_cn_leg_monomial_integral`
- `math\integrate\lmx_stroud_en_r2_01_1`
- `math\integrate\lmx_stroud_en_r2_01_1_size`
- `math\integrate\lmx_stroud_en_r2_02_xiu`
- `math\integrate\lmx_stroud_en_r2_02_xiu_size`
- `math\integrate\lmx_stroud_en_r2_03_1`
- `math\integrate\lmx_stroud_en_r2_03_1_size`
- `math\integrate\lmx_stroud_en_r2_03_2`
- `math\integrate\lmx_stroud_en_r2_03_2_size`
- `math\integrate\lmx_stroud_en_r2_03_xiu`
- `math\integrate\lmx_stroud_en_r2_03_xiu_size`
- `math\integrate\lmx_stroud_en_r2_05_1`
- `math\integrate\lmx_stroud_en_r2_05_1_size`
- `math\integrate\lmx_stroud_en_r2_05_2`
- `math\integrate\lmx_stroud_en_r2_05_2_size`
- `math\integrate\lmx_stroud_en_r2_05_3`
- `math\integrate\lmx_stroud_en_r2_05_3_size`
- `math\integrate\lmx_stroud_en_r2_05_4`
- `math\integrate\lmx_stroud_en_r2_05_4_size`
- `math\integrate\lmx_stroud_en_r2_05_5`
- `math\integrate\lmx_stroud_en_r2_05_5_size`
- `math\integrate\lmx_stroud_en_r2_05_6`
- `math\integrate\lmx_stroud_en_r2_05_6_size`
- `math\integrate\lmx_stroud_en_r2_07_1`
- `math\integrate\lmx_stroud_en_r2_07_1_size`
- `math\integrate\lmx_stroud_en_r2_07_2`
- `math\integrate\lmx_stroud_en_r2_07_2_size`
- `math\integrate\lmx_stroud_en_r2_07_3`
- `math\integrate\lmx_stroud_en_r2_07_3_size`
- `math\integrate\lmx_stroud_en_r2_09_1`
- `math\integrate\lmx_stroud_en_r2_09_1_size`
- `math\integrate\lmx_stroud_en_r2_11_1`
- `math\integrate\lmx_stroud_en_r2_11_1_size`
- `math\integrate\lmx_stroud_en_r2_monomial_integral`
- `math\integrate\lmx_stroud_epn_glg_00_1`
- `math\integrate\lmx_stroud_epn_glg_00_1_size`
- `math\integrate\lmx_stroud_epn_glg_01_1`
- `math\integrate\lmx_stroud_epn_glg_01_1_size`
- `math\integrate\lmx_stroud_epn_glg_02_xiu`
- `math\integrate\lmx_stroud_epn_glg_02_xiu_size`
- `math\integrate\lmx_stroud_epn_glg_monomial_integral`
- `math\integrate\lmx_stroud_epn_lag_00_1`
- `math\integrate\lmx_stroud_epn_lag_00_1_size`
- `math\integrate\lmx_stroud_epn_lag_01_1`
- `math\integrate\lmx_stroud_epn_lag_01_1_size`
- `math\integrate\lmx_stroud_epn_lag_02_xiu`
- `math\integrate\lmx_stroud_epn_lag_02_xiu_size`
- `math\integrate\lmx_stroud_epn_lag_monomial_integral`
- `math\integrate\lmx_stroud_gw_02_xiu`
- `math\integrate\lmx_stroud_gw_02_xiu_size`

<a id="purpose-polygons"></a>
## Многоугольники и многогранники

- `math\integrate\lmx_stroud_hexagon_area_2d`
- `math\integrate\lmx_stroud_hexagon_sum`
- `math\integrate\lmx_stroud_hexagon_unit_area_2d`
- `math\integrate\lmx_stroud_hexagon_unit_set`
- `math\integrate\lmx_stroud_hexagon_unit_size`
- `math\integrate\lmx_stroud_polygon_1_2d`
- `math\integrate\lmx_stroud_polygon_x_2d`
- `math\integrate\lmx_stroud_polygon_xx_2d`
- `math\integrate\lmx_stroud_polygon_xy_2d`
- `math\integrate\lmx_stroud_polygon_y_2d`
- `math\integrate\lmx_stroud_polygon_yy_2d`
- `math\integrate\lmx_stroud_pyramid_unit_monomial_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o01_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o05_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o06_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o08_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o08b_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o09_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o13_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o18_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o27_3d`
- `math\integrate\lmx_stroud_pyramid_unit_o48_3d`
- `math\integrate\lmx_stroud_pyramid_unit_volume_3d`
- `math\integrate\lmx_stroud_pyramid_volume_3d`

<a id="purpose-quadrature"></a>
## Одномерные и составные квадратуры

- `math\integrate\lmx_stroud_legendre_set`
- `math\integrate\lmx_stroud_legendre_set_x1`
- `math\integrate\lmx_stroud_legendre_set_x2`
- `math\integrate\lmx_stroud_qmult_1d`
- `math\integrate\lmx_stroud_qmult_2d`
- `math\integrate\lmx_stroud_qmult_3d`
- `math\integrate\lmx_stroud_sin_power_int`
- `math\integrate\lmx_stroud_sphere_monomial_int_nd`
- `math\integrate\lmx_stroud_tvec_even`
- `math\integrate\lmx_stroud_tvec_even2`
- `math\integrate\lmx_stroud_tvec_even3`
- `math\integrate\lmx_stroud_tvec_even_bracket`
- `math\integrate\lmx_stroud_tvec_even_bracket2`
- `math\integrate\lmx_stroud_tvec_even_bracket3`

<a id="purpose-sphere-ball"></a>
## Сферы, шары и эллипсоиды

- `math\integrate\lmx_stroud_ball_f1_nd`
- `math\integrate\lmx_stroud_ball_f3_nd`
- `math\integrate\lmx_stroud_ball_monomial_nd`
- `math\integrate\lmx_stroud_ball_unit_07_3d`
- `math\integrate\lmx_stroud_ball_unit_14_3d`
- `math\integrate\lmx_stroud_ball_unit_15_3d`
- `math\integrate\lmx_stroud_ball_unit_f1_nd`
- `math\integrate\lmx_stroud_ball_unit_f3_nd`
- `math\integrate\lmx_stroud_ball_unit_volume_3d`
- `math\integrate\lmx_stroud_ball_unit_volume_nd`
- `math\integrate\lmx_stroud_ball_volume_3d`
- `math\integrate\lmx_stroud_ball_volume_nd`
- `math\integrate\lmx_stroud_cube_shell_nd`
- `math\integrate\lmx_stroud_cube_shell_volume_nd`
- `math\integrate\lmx_stroud_ellipsoid_volume_3d`
- `math\integrate\lmx_stroud_sphere_05_nd`
- `math\integrate\lmx_stroud_sphere_07_1_nd`
- `math\integrate\lmx_stroud_sphere_area_3d`
- `math\integrate\lmx_stroud_sphere_area_nd`
- `math\integrate\lmx_stroud_sphere_cap_area_2d`
- `math\integrate\lmx_stroud_sphere_cap_area_3d`
- `math\integrate\lmx_stroud_sphere_cap_area_nd`
- `math\integrate\lmx_stroud_sphere_cap_volume_2d`
- `math\integrate\lmx_stroud_sphere_cap_volume_3d`
- `math\integrate\lmx_stroud_sphere_cap_volume_nd`
- `math\integrate\lmx_stroud_sphere_k`
- `math\integrate\lmx_stroud_sphere_shell_03_nd`
- `math\integrate\lmx_stroud_sphere_shell_volume_nd`
- `math\integrate\lmx_stroud_sphere_unit_03_nd`
- `math\integrate\lmx_stroud_sphere_unit_04_nd`
- `math\integrate\lmx_stroud_sphere_unit_05_nd`
- `math\integrate\lmx_stroud_sphere_unit_07_1_nd`
- `math\integrate\lmx_stroud_sphere_unit_07_2_nd`
- `math\integrate\lmx_stroud_sphere_unit_07_3d`
- `math\integrate\lmx_stroud_sphere_unit_11_3d`
- `math\integrate\lmx_stroud_sphere_unit_11_nd`
- `math\integrate\lmx_stroud_sphere_unit_14_3d`
- `math\integrate\lmx_stroud_sphere_unit_15_3d`
- `math\integrate\lmx_stroud_sphere_unit_area_3d`
- `math\integrate\lmx_stroud_sphere_unit_area_nd`
- `math\integrate\lmx_stroud_sphere_unit_area_values`
- `math\integrate\lmx_stroud_sphere_unit_monomial_nd`
- `math\integrate\lmx_stroud_sphere_unit_volume_nd`
- `math\integrate\lmx_stroud_sphere_unit_volume_values`
- `math\integrate\lmx_stroud_sphere_volume_2d`
- `math\integrate\lmx_stroud_sphere_volume_3d`
- `math\integrate\lmx_stroud_sphere_volume_nd`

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

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_stroud_rule\Examples\usage\run()
```

Результаты по порядку: `4.1887902047863905`. Допуск: `0.000000000001`.


В проверке примера ожидается: `4.1887902047863905`.

[Пример на LMX](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/base_stroud_rule.help.lmx#L52)


<a id="purpose-simplex"></a>
## Симплексы, треугольники и тетраэдры

- `math\integrate\lmx_stroud_circle_triangle_area_2d`
- `math\integrate\lmx_stroud_simplex_nd`
- `math\integrate\lmx_stroud_simplex_unit_01_nd`
- `math\integrate\lmx_stroud_simplex_unit_03_nd`
- `math\integrate\lmx_stroud_simplex_unit_05_2_nd`
- `math\integrate\lmx_stroud_simplex_unit_05_nd`
- `math\integrate\lmx_stroud_simplex_unit_volume_nd`
- `math\integrate\lmx_stroud_simplex_volume_nd`
- `math\integrate\lmx_stroud_tetra_07`
- `math\integrate\lmx_stroud_tetra_sum`
- `math\integrate\lmx_stroud_tetra_tproduct`
- `math\integrate\lmx_stroud_tetra_unit_set`
- `math\integrate\lmx_stroud_tetra_unit_size`
- `math\integrate\lmx_stroud_tetra_unit_sum`
- `math\integrate\lmx_stroud_tetra_unit_volume`
- `math\integrate\lmx_stroud_tetra_volume`
- `math\integrate\lmx_stroud_triangle_rule_adjust`
- `math\integrate\lmx_stroud_triangle_sub`
- `math\integrate\lmx_stroud_triangle_sum`
- `math\integrate\lmx_stroud_triangle_sum_adjusted`
- `math\integrate\lmx_stroud_triangle_unit_product_set`
- `math\integrate\lmx_stroud_triangle_unit_product_size`
- `math\integrate\lmx_stroud_triangle_unit_set`
- `math\integrate\lmx_stroud_triangle_unit_size`
- `math\integrate\lmx_stroud_triangle_unit_sum`
- `math\integrate\lmx_stroud_triangle_unit_volume`
- `math\integrate\lmx_stroud_triangle_volume`

<a id="purpose-box"></a>
## Прямоугольные области

- `math\integrate\lmx_stroud_cube_unit_3d`
- `math\integrate\lmx_stroud_cube_unit_nd`
- `math\integrate\lmx_stroud_cube_unit_volume_nd`
- `math\integrate\lmx_stroud_rectangle_3d`
- `math\integrate\lmx_stroud_rectangle_sub_2d`
- `math\integrate\lmx_stroud_square_sum`
- `math\integrate\lmx_stroud_square_unit_set`
- `math\integrate\lmx_stroud_square_unit_size`
- `math\integrate\lmx_stroud_square_unit_sum`
- `math\integrate\lmx_stroud_torus_square_14c`
- `math\integrate\lmx_stroud_torus_square_5c2`
- `math\integrate\lmx_stroud_torus_square_area_3d`
- `math\integrate\lmx_stroud_torus_square_volume_3d`

<a id="purpose-round-regions"></a>
## Круги, кольца, конусы и торы

- `math\integrate\lmx_stroud_circle_annulus`
- `math\integrate\lmx_stroud_circle_annulus_area_2d`
- `math\integrate\lmx_stroud_circle_annulus_sector`
- `math\integrate\lmx_stroud_circle_annulus_sector_area_2d`
- `math\integrate\lmx_stroud_circle_area_2d`
- `math\integrate\lmx_stroud_circle_cap_area_2d`
- `math\integrate\lmx_stroud_circle_cum`
- `math\integrate\lmx_stroud_circle_rt_set`
- `math\integrate\lmx_stroud_circle_rt_size`
- `math\integrate\lmx_stroud_circle_rt_sum`
- `math\integrate\lmx_stroud_circle_sector`
- `math\integrate\lmx_stroud_circle_sector_area_2d`
- `math\integrate\lmx_stroud_circle_xy_set`
- `math\integrate\lmx_stroud_circle_xy_size`
- `math\integrate\lmx_stroud_circle_xy_sum`
- `math\integrate\lmx_stroud_cone_unit_3d`
- `math\integrate\lmx_stroud_cone_volume_3d`
- `math\integrate\lmx_stroud_torus_1`
- `math\integrate\lmx_stroud_torus_14s`
- `math\integrate\lmx_stroud_torus_5s2`
- `math\integrate\lmx_stroud_torus_6s2`
- `math\integrate\lmx_stroud_torus_area_3d`
- `math\integrate\lmx_stroud_torus_volume_3d`

<a id="purpose-gauss"></a>
## Квадратурные правила, узлы и веса

Правила Gauss–Kronrod вычисляют интеграл и оценку ошибки на участке. Другие методы этого раздела формируют или упорядочивают узлы и веса для последующего суммирования.

- `math\integrate\lmx_quadpack_G_K15`
- `math\integrate\lmx_quadpack_G_K15I`
- `math\integrate\lmx_quadpack_G_K15W`
- `math\integrate\lmx_quadpack_G_K21`
- `math\integrate\lmx_quadpack_G_K31`
- `math\integrate\lmx_quadpack_G_K41`
- `math\integrate\lmx_quadpack_G_K51`
- `math\integrate\lmx_quadpack_G_K61`
- `math\integrate\lmx_sparse_cc`
- `math\integrate\lmx_sparse_cce_order`
- `math\integrate\lmx_sparse_ccl_order`
- `math\integrate\lmx_sparse_ccs_order`
- `math\integrate\lmx_sparse_gqn`
- `math\integrate\lmx_sparse_gqn2_order`
- `math\integrate\lmx_sparse_gqn_order`
- `math\integrate\lmx_sparse_gqu`
- `math\integrate\lmx_sparse_gqu_order`
- `math\integrate\lmx_sparse_kpn`
- `math\integrate\lmx_sparse_kpn_order`
- `math\integrate\lmx_sparse_kpu`
- `math\integrate\lmx_sparse_kpu_order`
- `math\integrate\lmx_sparse_quad_rule_print`
- `math\integrate\lmx_sparse_rule_adjust`
- `math\integrate\lmx_sparse_rule_sort`
- `math\integrate\lmx_stroud_rule_adjust`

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

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_sparse_grid_hw\Examples\usage\run(3)
C99Help_base_sparse_grid_hw\Examples\usage\run(1)
```

Результаты по порядку: `5`, `1`.


В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lmx#L53)


<a id="purpose-sparse"></a>
## Разреженные сетки

Размерность и уровень задают разреженную сетку. Сначала определите размер результата, затем получите точки и веса в подготовленные массивы.

- `math\integrate\lmx_sparse_fn_integral`
- `math\integrate\lmx_sparse_fn_value`
- `math\integrate\lmx_sparse_fu_integral`
- `math\integrate\lmx_sparse_fu_value`
- `math\integrate\lmx_sparse_get_seq`
- `math\integrate\lmx_sparse_i4_choose`
- `math\integrate\lmx_sparse_i4_factorial2`
- `math\integrate\lmx_sparse_i4_max`
- `math\integrate\lmx_sparse_i4_min`
- `math\integrate\lmx_sparse_i4_mop`
- `math\integrate\lmx_sparse_i4_power`
- `math\integrate\lmx_sparse_i4mat_print`
- `math\integrate\lmx_sparse_i4mat_print_some`
- `math\integrate\lmx_sparse_i4vec_cum0_new`
- `math\integrate\lmx_sparse_i4vec_print`
- `math\integrate\lmx_sparse_i4vec_product`
- `math\integrate\lmx_sparse_i4vec_sum`
- `math\integrate\lmx_sparse_i4vec_transpose_print`
- `math\integrate\lmx_sparse_num_seq`
- `math\integrate\lmx_sparse_nwspgr`
- `math\integrate\lmx_sparse_nwspgr_size`
- `math\integrate\lmx_sparse_r8_uniform_01`
- `math\integrate\lmx_sparse_r8cvv_offset`
- `math\integrate\lmx_sparse_r8cvv_print`
- `math\integrate\lmx_sparse_r8cvv_rget_new`
- `math\integrate\lmx_sparse_r8cvv_rset`
- `math\integrate\lmx_sparse_r8mat_normal_01_new`
- `math\integrate\lmx_sparse_r8mat_transpose_print`
- `math\integrate\lmx_sparse_r8mat_transpose_print_some`
- `math\integrate\lmx_sparse_r8mat_uniform_01_new`
- `math\integrate\lmx_sparse_r8vec_copy`
- `math\integrate\lmx_sparse_r8vec_direct_product`
- `math\integrate\lmx_sparse_r8vec_direct_product2`
- `math\integrate\lmx_sparse_r8vec_dot_product`
- `math\integrate\lmx_sparse_r8vec_normal_01_new`
- `math\integrate\lmx_sparse_r8vec_print`
- `math\integrate\lmx_sparse_r8vec_sum`
- `math\integrate\lmx_sparse_r8vec_transpose_print`
- `math\integrate\lmx_sparse_r8vec_uniform_01_new`
- `math\integrate\lmx_sparse_sort_heap_external`
- `math\integrate\lmx_sparse_symmetric_sparse_size`
- `math\integrate\lmx_sparse_tensor_product`
- `math\integrate\lmx_sparse_tensor_product_cell`

<a id="purpose-adaptive"></a>
## Адаптивное интегрирование

Метод подынтегральной функции синхронно возвращает значение в заданной точке. Границы, абсолютный и относительный допуски задают задачу; возвращаемая оценка ошибки помогает оценить результат.

- `math\integrate\c99_quad_dqagi`
- `math\integrate\c99_quad_dqags`
- `math\integrate\c99_quad_dqk21`
- `math\integrate\c99_quad_qmc_sobol`
- `math\integrate\lmx_quadpack_dqag`
- `math\integrate\lmx_quadpack_dqage`
- `math\integrate\lmx_quadpack_dqagi`
- `math\integrate\lmx_quadpack_dqagp`
- `math\integrate\lmx_quadpack_dqags`
- `math\integrate\lmx_quadpack_dqawc`
- `math\integrate\lmx_quadpack_dqawce`
- `math\integrate\lmx_quadpack_dqawf`
- `math\integrate\lmx_quadpack_dqawfe`
- `math\integrate\lmx_quadpack_dqawo`
- `math\integrate\lmx_quadpack_dqaws`
- `math\integrate\lmx_quadpack_dqawse`
- `math\integrate\lmx_quadpack_dqc25c`
- `math\integrate\lmx_quadpack_dqc25o`
- `math\integrate\lmx_quadpack_dqc25s`
- `math\integrate\lmx_quadpack_dqcheb`
- `math\integrate\lmx_quadpack_dqext`
- `math\integrate\lmx_quadpack_dqfour`
- `math\integrate\lmx_quadpack_dqmomo`
- `math\integrate\lmx_quadpack_dqng`
- `math\integrate\lmx_quadpack_dqsort`
- `math\integrate\lmx_quadpack_dqwgtc`
- `math\integrate\lmx_quadpack_dqwgto`
- `math\integrate\lmx_quadpack_dqwgts`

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

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_cquadpack\Examples\usage\run(3.0, 1.0, 0.0, 0.0, 0.0, 0)
```

Результаты по порядку: `0.5`.


В проверке примера ожидается: `0.5`.

[Пример на LMX](../../docs/core_catalog/bindings/base_cquadpack.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/base_cquadpack.help.lmx#L58)


<a id="purpose-moments"></a>
## Моменты, мономы и точные интегралы

Точные интегралы мономов и объёмы областей позволяют проверять численное правило на функциях с известным ответом.

- `math\integrate\lmx_stroud_c1_geg_monomial_integral`
- `math\integrate\lmx_stroud_c1_jac_monomial_integral`
- `math\integrate\lmx_stroud_c1_leg_monomial_integral`
- `math\integrate\lmx_stroud_ellipse_area_2d`
- `math\integrate\lmx_stroud_ep1_glg_monomial_integral`
- `math\integrate\lmx_stroud_ep1_lag_monomial_integral`
- `math\integrate\lmx_stroud_lens_half_area_2d`
- `math\integrate\lmx_stroud_lens_half_h_area_2d`
- `math\integrate\lmx_stroud_lens_half_w_area_2d`
- `math\integrate\lmx_stroud_monomial_value`
- `math\integrate\lmx_stroud_octahedron_unit_volume_nd`
- `math\integrate\lmx_stroud_parallelipiped_volume_3d`
- `math\integrate\lmx_stroud_parallelipiped_volume_nd`

<a id="purpose-utilities"></a>
## Числовые вспомогательные операции

- `math\integrate\lmx_stroud_ellipse_circumference_2d`
- `math\integrate\lmx_stroud_ellipse_eccentricity_2d`
- `math\integrate\lmx_stroud_i4_factorial`
- `math\integrate\lmx_stroud_i4_factorial2`
- `math\integrate\lmx_stroud_i4_max`
- `math\integrate\lmx_stroud_i4_min`
- `math\integrate\lmx_stroud_i4_power`
- `math\integrate\lmx_stroud_i4vec_sum`
- `math\integrate\lmx_stroud_i4vec_zero`
- `math\integrate\lmx_stroud_ksub_next2`
- `math\integrate\lmx_stroud_lens_half_2d`
- `math\integrate\lmx_stroud_octahedron_unit_nd`
- `math\integrate\lmx_stroud_qmdpt`
- `math\integrate\lmx_stroud_r8_asin`
- `math\integrate\lmx_stroud_r8_choose`
- `math\integrate\lmx_stroud_r8_factorial`
- `math\integrate\lmx_stroud_r8_hyper_2f1`
- `math\integrate\lmx_stroud_r8_mop`
- `math\integrate\lmx_stroud_r8_psi`
- `math\integrate\lmx_stroud_r8_swap`
- `math\integrate\lmx_stroud_r8_swap3`
- `math\integrate\lmx_stroud_r8_uniform_01`
- `math\integrate\lmx_stroud_r8ge_det`
- `math\integrate\lmx_stroud_r8ge_fa`
- `math\integrate\lmx_stroud_r8vec_dot_product`
- `math\integrate\lmx_stroud_r8vec_even_select`
- `math\integrate\lmx_stroud_r8vec_mirror_next`
- `math\integrate\lmx_stroud_r8vec_print`
- `math\integrate\lmx_stroud_r8vec_zero`
- `math\integrate\lmx_stroud_s_len_trim`
- `math\integrate\lmx_stroud_subset_gray_next`
- `math\integrate\lmx_stroud_vec_lex_next`

[Все группы операторов](../operators.ru.md)
