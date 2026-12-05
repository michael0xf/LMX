# Векторы — 2

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-vectors"></a>
## Векторы

Компоненты векторов, арифметика, нормы, направления и произведения.


<a id="family-v4"></a>
### Векторы из четырёх компонентов

- `math\linear\glm_vec4_eqv` — Проверить точное равенство двух векторов.
- `math\linear\glm_vec4_eqv_eps` — Проверить равенство двух векторов с допуском epsilon.
- `math\linear\glm_vec4_fill` — Заполнить вектор указанным значением.
- `math\linear\glm_vec4_floor` — Округлить каждый компонент вектора вниз.
- `math\linear\glm_vec4_fract` — Получить дробную часть каждого компонента вектора.
- `math\linear\glm_vec4_hadd` — Свести вектор суммированием компонентов.
- `math\linear\glm_vec4_isinf` — Проверить наличие `INFINITY` среди компонентов.
- `math\linear\glm_vec4_isnan` — Проверить наличие `NaN` среди компонентов.
- `math\linear\glm_vec4_isvalid` — Проверить, что все компоненты — допустимые числа.
- `math\linear\glm_vec4_lerp` — Линейная интерполяция между двумя векторами.
- `math\linear\glm_vec4_lerpc` — Линейная интерполяция между двумя векторами с ограничением параметра.
- `math\linear\glm_vec4_make` — Создать четырёхмерный вектор из данных по указателю.
- `math\linear\glm_vec4_max` — Максимальный компонент вектора.
- `math\linear\glm_vec4_maxadd` — Прибавить максимум двух векторов к `dest`.
- `math\linear\glm_vec4_maxsub` — Вычесть покомпонентный максимум двух векторов из `dest`.
- `math\linear\glm_vec4_maxv` — Покомпонентные максимумы векторов.
- `math\linear\glm_vec4_min` — Минимальный компонент вектора.
- `math\linear\glm_vec4_minadd` — Прибавить минимум двух векторов к `dest`.
- `math\linear\glm_vec4_minsub` — Вычесть покомпонентный минимум двух векторов из `dest`.
- `math\linear\glm_vec4_minv` — Покомпонентные минимумы векторов.
- `math\linear\glm_vec4_mix` — Линейная интерполяция между двумя векторами.
- `math\linear\glm_vec4_mixc` — Линейная интерполяция между двумя векторами с ограничением параметра.
- `math\linear\glm_vec4_mods` — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- `math\linear\glm_vec4_mul` — Покомпонентно перемножить два вектора.
- `math\linear\glm_vec4_muladd` — Перемножить два вектора и прибавить результат к `dest`.
- `math\linear\glm_vec4_muladds` — Умножить вектор на скаляр и прибавить результат к `sum`.
- `math\linear\glm_vec4_mulsub` — Перемножить два вектора и вычесть результат из `dest`.
- `math\linear\glm_vec4_mulsubs` — Умножить вектор на скаляр и вычесть результат из `dest`.
- `math\linear\glm_vec4_negate` — Поменять знак всех компонентов `vec4`.
- `math\linear\glm_vec4_negate_to` — Поменять знак компонентов вектора и записать результат в `dest`.
- `math\linear\glm_vec4_norm` — Евклидова длина вектора, или L2-норма.
- `math\linear\glm_vec4_norm2` — Вычислить квадрат длины вектора `vec`.
- `math\linear\glm_vec4_norm_inf` — Вычислить бесконечную, или максимальную, норму `vec4`.
- `math\linear\glm_vec4_norm_one` — Вычислить L1-норму вектора `vec4` — манхэттенскую норму.
- `math\linear\glm_vec4_normalize` — Нормализовать `vec4` на месте.
- `math\linear\glm_vec4_normalize_to` — Нормализовать `vec4` и записать результат в `dest`.
- `math\linear\glm_vec4_one`
- `math\linear\glm_vec4_print`
- `math\linear\glm_vec4_reflect` — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- `math\linear\glm_vec4_refract` — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- `math\linear\glm_vec4_scale` — Масштабировать вектор `vec4` скаляром: `result = v * s`.
- `math\linear\glm_vec4_scale_as` — Задать длину вектора `vec4`: `result = unit(v) * s`.
- `math\linear\glm_vec4_sign` — Получить знак 32-битного `float`: +1, -1 или 0.
- `math\linear\glm_vec4_smoothinterp` — Выполнить плавную интерполяцию Эрмита между двумя векторами.
- `math\linear\glm_vec4_smoothinterpc` — Выполнить плавную интерполяцию Эрмита между двумя векторами с ограничением параметра.
- `math\linear\glm_vec4_smoothstep` — Пороговая функция с плавным переходом.
- `math\linear\glm_vec4_smoothstep_uni` — Одномерная пороговая функция с плавным переходом.
- `math\linear\glm_vec4_sqrt` — Вычислить квадратный корень каждого компонента вектора.
- `math\linear\glm_vec4_step`
- `math\linear\glm_vec4_stepr` — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- `math\linear\glm_vec4_steps` — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- `math\linear\glm_vec4_sub` — Вычесть вектор b из вектора a и записать результат в `dest`: `d = a - b`.
- `math\linear\glm_vec4_subadd` — Вычесть один вектор из другого и прибавить результат к `dest`.
- `math\linear\glm_vec4_subs` — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - vec(s)`.
- `math\linear\glm_vec4_subsub` — Вычесть один вектор из другого и вычесть результат из `dest`.
- `math\linear\glm_vec4_swap`
- `math\linear\glm_vec4_swizzle`
- `math\linear\glm_vec4_ucopy` — Скопировать все компоненты `a` в `dest`.
- `math\linear\glm_vec4_zero`
- `math\linear\glmc_perlin_vec4`
- `math\linear\glmc_plane_normalize`


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

- `math\linear\glmc_ivec2`
- `math\linear\glmc_ivec2_abs`
- `math\linear\glmc_ivec2_add`
- `math\linear\glmc_ivec2_addadd`
- `math\linear\glmc_ivec2_addadds`
- `math\linear\glmc_ivec2_adds`
- `math\linear\glmc_ivec2_addsub`
- `math\linear\glmc_ivec2_addsubs`
- `math\linear\glmc_ivec2_clamp`
- `math\linear\glmc_ivec2_copy`
- `math\linear\glmc_ivec2_cross`
- `math\linear\glmc_ivec2_distance`
- `math\linear\glmc_ivec2_distance2`
- `math\linear\glmc_ivec2_div`
- `math\linear\glmc_ivec2_divs`
- `math\linear\glmc_ivec2_dot`
- `math\linear\glmc_ivec2_eq`
- `math\linear\glmc_ivec2_eqv`
- `math\linear\glmc_ivec2_fill`
- `math\linear\glmc_ivec2_maxadd`
- `math\linear\glmc_ivec2_maxsub`
- `math\linear\glmc_ivec2_maxv`
- `math\linear\glmc_ivec2_minadd`
- `math\linear\glmc_ivec2_minsub`
- `math\linear\glmc_ivec2_minv`
- `math\linear\glmc_ivec2_mod`
- `math\linear\glmc_ivec2_mul`
- `math\linear\glmc_ivec2_muladd`
- `math\linear\glmc_ivec2_muladds`
- `math\linear\glmc_ivec2_mulsub`
- `math\linear\glmc_ivec2_mulsubs`
- `math\linear\glmc_ivec2_one`
- `math\linear\glmc_ivec2_scale`
- `math\linear\glmc_ivec2_sub`
- `math\linear\glmc_ivec2_subadd`
- `math\linear\glmc_ivec2_subadds`
- `math\linear\glmc_ivec2_subs`
- `math\linear\glmc_ivec2_subsub`
- `math\linear\glmc_ivec2_subsubs`
- `math\linear\glmc_ivec2_zero`


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

- `math\linear\glmc_ivec3`
- `math\linear\glmc_ivec3_abs`
- `math\linear\glmc_ivec3_add`
- `math\linear\glmc_ivec3_addadd`
- `math\linear\glmc_ivec3_addadds`
- `math\linear\glmc_ivec3_adds`
- `math\linear\glmc_ivec3_addsub`
- `math\linear\glmc_ivec3_addsubs`
- `math\linear\glmc_ivec3_clamp`
- `math\linear\glmc_ivec3_copy`
- `math\linear\glmc_ivec3_distance`
- `math\linear\glmc_ivec3_distance2`
- `math\linear\glmc_ivec3_div`
- `math\linear\glmc_ivec3_divs`
- `math\linear\glmc_ivec3_dot`
- `math\linear\glmc_ivec3_eq`
- `math\linear\glmc_ivec3_eqv`
- `math\linear\glmc_ivec3_fill`
- `math\linear\glmc_ivec3_maxadd`
- `math\linear\glmc_ivec3_maxsub`
- `math\linear\glmc_ivec3_maxv`
- `math\linear\glmc_ivec3_minadd`
- `math\linear\glmc_ivec3_minsub`
- `math\linear\glmc_ivec3_minv`
- `math\linear\glmc_ivec3_mod`
- `math\linear\glmc_ivec3_mul`
- `math\linear\glmc_ivec3_muladd`
- `math\linear\glmc_ivec3_muladds`
- `math\linear\glmc_ivec3_mulsub`
- `math\linear\glmc_ivec3_mulsubs`
- `math\linear\glmc_ivec3_norm`
- `math\linear\glmc_ivec3_norm2`
- `math\linear\glmc_ivec3_one`
- `math\linear\glmc_ivec3_scale`
- `math\linear\glmc_ivec3_sub`
- `math\linear\glmc_ivec3_subadd`
- `math\linear\glmc_ivec3_subadds`
- `math\linear\glmc_ivec3_subs`
- `math\linear\glmc_ivec3_subsub`
- `math\linear\glmc_ivec3_subsubs`
- `math\linear\glmc_ivec3_zero`


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

- `math\linear\glmc_ivec4`
- `math\linear\glmc_ivec4_abs`
- `math\linear\glmc_ivec4_add`
- `math\linear\glmc_ivec4_addadd`
- `math\linear\glmc_ivec4_addadds`
- `math\linear\glmc_ivec4_adds`
- `math\linear\glmc_ivec4_addsub`
- `math\linear\glmc_ivec4_addsubs`
- `math\linear\glmc_ivec4_clamp`
- `math\linear\glmc_ivec4_copy`
- `math\linear\glmc_ivec4_distance`
- `math\linear\glmc_ivec4_distance2`
- `math\linear\glmc_ivec4_maxadd`
- `math\linear\glmc_ivec4_maxsub`
- `math\linear\glmc_ivec4_maxv`
- `math\linear\glmc_ivec4_minadd`
- `math\linear\glmc_ivec4_minsub`
- `math\linear\glmc_ivec4_minv`
- `math\linear\glmc_ivec4_mul`
- `math\linear\glmc_ivec4_muladd`
- `math\linear\glmc_ivec4_muladds`
- `math\linear\glmc_ivec4_mulsub`
- `math\linear\glmc_ivec4_mulsubs`
- `math\linear\glmc_ivec4_one`
- `math\linear\glmc_ivec4_scale`
- `math\linear\glmc_ivec4_sub`
- `math\linear\glmc_ivec4_subadd`
- `math\linear\glmc_ivec4_subadds`
- `math\linear\glmc_ivec4_subs`
- `math\linear\glmc_ivec4_subsub`
- `math\linear\glmc_ivec4_subsubs`
- `math\linear\glmc_ivec4_zero`


<a id="family-v2"></a>
### Векторы из двух компонентов

- `math\linear\glmc_perlin_vec2`
- `math\linear\glmc_vec2`
- `math\linear\glmc_vec2_abs`
- `math\linear\glmc_vec2_add`
- `math\linear\glmc_vec2_addadd`
- `math\linear\glmc_vec2_adds`
- `math\linear\glmc_vec2_addsub`
- `math\linear\glmc_vec2_center`
- `math\linear\glmc_vec2_clamp`
- `math\linear\glmc_vec2_complex_conjugate`
- `math\linear\glmc_vec2_complex_div`
- `math\linear\glmc_vec2_complex_mul`
- `math\linear\glmc_vec2_copy`
- `math\linear\glmc_vec2_cross`
- `math\linear\glmc_vec2_distance`
- `math\linear\glmc_vec2_distance2`
- `math\linear\glmc_vec2_div`
- `math\linear\glmc_vec2_divs`
- `math\linear\glmc_vec2_dot`
- `math\linear\glmc_vec2_eq`
- `math\linear\glmc_vec2_eqv`
- `math\linear\glmc_vec2_fill`
- `math\linear\glmc_vec2_floor`
- `math\linear\glmc_vec2_fract`
- `math\linear\glmc_vec2_lerp`
- `math\linear\glmc_vec2_make`
- `math\linear\glmc_vec2_maxadd`
- `math\linear\glmc_vec2_maxsub`
- `math\linear\glmc_vec2_maxv`
- `math\linear\glmc_vec2_minadd`
- `math\linear\glmc_vec2_minsub`
- `math\linear\glmc_vec2_minv`
- `math\linear\glmc_vec2_mods`
- `math\linear\glmc_vec2_mul`
- `math\linear\glmc_vec2_muladd`
- `math\linear\glmc_vec2_muladds`
- `math\linear\glmc_vec2_mulsub`
- `math\linear\glmc_vec2_mulsubs`
- `math\linear\glmc_vec2_negate`
- `math\linear\glmc_vec2_negate_to`
- `math\linear\glmc_vec2_norm`
- `math\linear\glmc_vec2_norm2`
- `math\linear\glmc_vec2_normalize`
- `math\linear\glmc_vec2_normalize_to`
- `math\linear\glmc_vec2_one`
- `math\linear\glmc_vec2_reflect`
- `math\linear\glmc_vec2_refract`
- `math\linear\glmc_vec2_rotate`
- `math\linear\glmc_vec2_scale`
- `math\linear\glmc_vec2_scale_as`
- `math\linear\glmc_vec2_step`
- `math\linear\glmc_vec2_stepr`
- `math\linear\glmc_vec2_steps`
- `math\linear\glmc_vec2_sub`
- `math\linear\glmc_vec2_subadd`
- `math\linear\glmc_vec2_subs`
- `math\linear\glmc_vec2_subsub`
- `math\linear\glmc_vec2_swap`
- `math\linear\glmc_vec2_swizzle`
- `math\linear\glmc_vec2_zero`


<a id="family-v3"></a>
### Векторы из трёх компонентов

- `math\linear\glmc_perlin_vec3`
- `math\linear\glmc_vec3`
- `math\linear\glmc_vec3_abs`
- `math\linear\glmc_vec3_add`
- `math\linear\glmc_vec3_addadd`
- `math\linear\glmc_vec3_adds`
- `math\linear\glmc_vec3_addsub`
- `math\linear\glmc_vec3_angle`
- `math\linear\glmc_vec3_broadcast`
- `math\linear\glmc_vec3_center`
- `math\linear\glmc_vec3_clamp`
- `math\linear\glmc_vec3_copy`
- `math\linear\glmc_vec3_cross`
- `math\linear\glmc_vec3_crossn`
- `math\linear\glmc_vec3_distance`
- `math\linear\glmc_vec3_distance2`
- `math\linear\glmc_vec3_div`
- `math\linear\glmc_vec3_divs`
- `math\linear\glmc_vec3_dot`
- `math\linear\glmc_vec3_eq`
- `math\linear\glmc_vec3_eq_all`
- `math\linear\glmc_vec3_eq_eps`
- `math\linear\glmc_vec3_eqv`
- `math\linear\glmc_vec3_eqv_eps`
- `math\linear\glmc_vec3_faceforward`
- `math\linear\glmc_vec3_fill`
- `math\linear\glmc_vec3_floor`
- `math\linear\glmc_vec3_fract`
- `math\linear\glmc_vec3_hadd`
- `math\linear\glmc_vec3_isinf`
- `math\linear\glmc_vec3_isnan`
- `math\linear\glmc_vec3_isvalid`
- `math\linear\glmc_vec3_lerp`
- `math\linear\glmc_vec3_lerpc`
- `math\linear\glmc_vec3_make`
- `math\linear\glmc_vec3_max`
- `math\linear\glmc_vec3_maxadd`
- `math\linear\glmc_vec3_maxsub`
- `math\linear\glmc_vec3_maxv`
- `math\linear\glmc_vec3_min`
- `math\linear\glmc_vec3_minadd`
- `math\linear\glmc_vec3_minsub`
- `math\linear\glmc_vec3_minv`
- `math\linear\glmc_vec3_mix`
- `math\linear\glmc_vec3_mixc`
- `math\linear\glmc_vec3_mods`
- `math\linear\glmc_vec3_mul`
- `math\linear\glmc_vec3_muladd`
- `math\linear\glmc_vec3_muladds`
- `math\linear\glmc_vec3_mulsub`
- `math\linear\glmc_vec3_mulsubs`
- `math\linear\glmc_vec3_mulv`
- `math\linear\glmc_vec3_negate`
- `math\linear\glmc_vec3_negate_to`
- `math\linear\glmc_vec3_norm`
- `math\linear\glmc_vec3_norm2`
- `math\linear\glmc_vec3_norm_inf`
- `math\linear\glmc_vec3_norm_one`
- `math\linear\glmc_vec3_normalize`
- `math\linear\glmc_vec3_normalize_to`
- `math\linear\glmc_vec3_one`
- `math\linear\glmc_vec3_ortho`
- `math\linear\glmc_vec3_print`
- `math\linear\glmc_vec3_proj`
- `math\linear\glmc_vec3_reflect`
- `math\linear\glmc_vec3_refract`


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
