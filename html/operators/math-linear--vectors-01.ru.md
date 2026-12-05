# Векторы — 1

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


<a id="family-v3"></a>
### Векторы из трёх компонентов

- `math\linear\glm_cross`
- `math\linear\glm_dot`
- `math\linear\glm_normalize` — Нормализовать `vec3` на месте.
- `math\linear\glm_normalize_to` — Нормализовать `vec3` и записать результат в `dest`.
- `math\linear\glm_perlin_vec3`
- `math\linear\glm_vec3` — Инициализировать `vec3` из `vec4`.
- `math\linear\glm_vec3_abs` — Вычислить абсолютное значение каждого компонента вектора.
- `math\linear\glm_vec3_add` — Сложить векторы `a` и `b` и сохранить в `dest`.
- `math\linear\glm_vec3_addadd` — Сложить два вектора и прибавить результат к сумме.
- `math\linear\glm_vec3_adds` — Прибавить скаляр к вектору: `d = v + s`.
- `math\linear\glm_vec3_addsub` — Сложить два вектора и вычесть результат из `dest`.
- `math\linear\glm_vec3_angle` — Вычислить угол между двумя векторами.
- `math\linear\glm_vec3_applesimd` — Преобразовать `vec3` в тип Apple SIMD `simd_float3`.
- `math\linear\glm_vec3_broadcast` — Заполнить вектор указанным значением.
- `math\linear\glm_vec3_center` — Найти середину между двумя векторами.
- `math\linear\glm_vec3_clamp` — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- `math\linear\glm_vec3_copy` — Скопировать все компоненты `a` в `dest`.
- `math\linear\glm_vec3_cross` — Вычислить векторное произведение в правой системе координат.
- `math\linear\glm_vec3_crossn` — Вычислить векторное произведение в правой системе координат и нормализовать результат.
- `math\linear\glm_vec3_distance` — Расстояние между двумя векторами.
- `math\linear\glm_vec3_distance2` — Вычислить квадрат расстояния между двумя векторами.
- `math\linear\glm_vec3_div` — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- `math\linear\glm_vec3_divs` — Разделить вектор на скаляр: `d = v / s`.
- `math\linear\glm_vec3_dot`
- `math\linear\glm_vec3_eq` — Проверить точное равенство компонентов вектора заданному значению.
- `math\linear\glm_vec3_eq_all` — Проверить точное равенство компонентов вектора между собой.
- `math\linear\glm_vec3_eq_eps` — Проверить равенство компонентов вектора заданному значению с допуском epsilon.
- `math\linear\glm_vec3_eqv` — Проверить точное равенство двух векторов.
- `math\linear\glm_vec3_eqv_eps` — Проверить равенство двух векторов с допуском epsilon.
- `math\linear\glm_vec3_faceforward` — Получить вектор, направленный так же, как другой вектор.
- `math\linear\glm_vec3_fill` — Заполнить вектор указанным значением.
- `math\linear\glm_vec3_floor` — Округлить каждый компонент вектора вниз.
- `math\linear\glm_vec3_fract` — Получить дробную часть каждого компонента вектора.
- `math\linear\glm_vec3_hadd` — Свести вектор суммированием компонентов.
- `math\linear\glm_vec3_isinf` — Проверить наличие `INFINITY` среди компонентов.
- `math\linear\glm_vec3_isnan` — Проверить наличие `NaN` среди компонентов.
- `math\linear\glm_vec3_isvalid` — Проверить, что все компоненты — допустимые числа.
- `math\linear\glm_vec3_lerp` — Линейная интерполяция между двумя векторами.
- `math\linear\glm_vec3_lerpc` — Линейная интерполяция между двумя векторами с ограничением параметра.
- `math\linear\glm_vec3_make` — Создать трёхмерный вектор из данных по указателю.
- `math\linear\glm_vec3_max` — Максимальный компонент вектора.
- `math\linear\glm_vec3_maxadd` — Прибавить максимум двух векторов к `dest`.
- `math\linear\glm_vec3_maxsub` — Вычесть покомпонентный максимум двух векторов из `result`/`dest`.
- `math\linear\glm_vec3_maxv` — Покомпонентные максимумы векторов.
- `math\linear\glm_vec3_min` — Минимальный компонент вектора.
- `math\linear\glm_vec3_minadd` — Прибавить минимум двух векторов к `dest`.
- `math\linear\glm_vec3_minsub` — Вычесть покомпонентный минимум двух векторов из `result`/`dest`.
- `math\linear\glm_vec3_minv` — Покомпонентные минимумы векторов.
- `math\linear\glm_vec3_mix` — Линейная интерполяция между двумя векторами.
- `math\linear\glm_vec3_mixc` — Линейная интерполяция между двумя векторами с ограничением параметра.
- `math\linear\glm_vec3_mods` — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- `math\linear\glm_vec3_mul` — Покомпонентно перемножить два вектора.
- `math\linear\glm_vec3_muladd` — Перемножить два вектора и прибавить результат к `dest`.
- `math\linear\glm_vec3_muladds` — Умножить вектор на скаляр и прибавить результат к `sum`.
- `math\linear\glm_vec3_mulsub` — Перемножить два вектора и вычесть результат из `dest`.
- `math\linear\glm_vec3_mulsubs` — Умножить вектор на скаляр и вычесть результат из `dest`.
- `math\linear\glm_vec3_negate`
- `math\linear\glm_vec3_negate_to` — Поменять знак компонентов вектора и записать результат в `dest`.
- `math\linear\glm_vec3_norm` — Евклидова длина вектора, или L2-норма.
- `math\linear\glm_vec3_norm2` — Вычислить квадрат длины вектора `vec`.
- `math\linear\glm_vec3_norm_inf` — Вычислить бесконечную, или максимальную, норму `vec3`.
- `math\linear\glm_vec3_norm_one` — Вычислить L1-норму вектора `vec3` — манхэттенскую норму.
- `math\linear\glm_vec3_normalize` — Нормализовать `vec3` на месте.
- `math\linear\glm_vec3_normalize_to` — Нормализовать `vec3` и записать результат в `dest`.
- `math\linear\glm_vec3_one`
- `math\linear\glm_vec3_ortho` — Получить возможный ортогональный вектор.
- `math\linear\glm_vec3_print`
- `math\linear\glm_vec3_proj` — Спроецировать вектор a на вектор b.
- `math\linear\glm_vec3_reflect` — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- `math\linear\glm_vec3_refract` — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- `math\linear\glm_vec3_rotate` — Повернуть `vec3` вокруг оси на заданный угол по формуле Родрига.
- `math\linear\glm_vec3_rotate_m3` — Применить матрицу вращения к вектору.
- `math\linear\glm_vec3_rotate_m4` — Применить матрицу вращения к вектору.
- `math\linear\glm_vec3_scale` — Масштабировать вектор `vec3` скаляром: `result = v * s`.
- `math\linear\glm_vec3_scale_as` — Задать длину вектора `vec3`: `result = unit(v) * s`.
- `math\linear\glm_vec3_sign` — Получить знак 32-битного `float`: +1, -1 или 0.
- `math\linear\glm_vec3_smoothinterp` — Выполнить плавную интерполяцию Эрмита между двумя векторами.
- `math\linear\glm_vec3_smoothinterpc` — Выполнить плавную интерполяцию Эрмита между двумя векторами с ограничением параметра.
- `math\linear\glm_vec3_smoothstep` — Пороговая функция с плавным переходом.
- `math\linear\glm_vec3_smoothstep_uni` — Одномерная пороговая функция с плавным переходом.
- `math\linear\glm_vec3_sqrt` — Вычислить квадратный корень каждого компонента вектора.
- `math\linear\glm_vec3_step`
- `math\linear\glm_vec3_stepr` — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- `math\linear\glm_vec3_steps` — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- `math\linear\glm_vec3_sub` — Вычесть вектор b из вектора a и записать результат в `dest`.
- `math\linear\glm_vec3_subadd` — Вычесть один вектор из другого и прибавить результат к `dest`.
- `math\linear\glm_vec3_subs` — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - s`.
- `math\linear\glm_vec3_subsub` — Вычесть один вектор из другого и вычесть результат из `dest`.
- `math\linear\glm_vec3_swap`
- `math\linear\glm_vec3_swizzle`
- `math\linear\glm_vec3_zero`


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

- `math\linear\glm_ivec2` — Инициализировать `ivec2` из `vec3` или `vec4`.
- `math\linear\glm_ivec2_abs` — Вычислить абсолютное значение `v`.
- `math\linear\glm_ivec2_add` — Сложить векторы `a` и `b` и сохранить в `dest`.
- `math\linear\glm_ivec2_addadd` — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- `math\linear\glm_ivec2_addadds` — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- `math\linear\glm_ivec2_adds` — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- `math\linear\glm_ivec2_addsub` — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- `math\linear\glm_ivec2_addsubs` — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- `math\linear\glm_ivec2_clamp` — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- `math\linear\glm_ivec2_copy` — Скопировать все компоненты `a` в `dest`.
- `math\linear\glm_ivec2_cross`
- `math\linear\glm_ivec2_distance` — Расстояние между двумя векторами.
- `math\linear\glm_ivec2_distance2` — Вычислить квадрат расстояния между двумя векторами.
- `math\linear\glm_ivec2_div` — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- `math\linear\glm_ivec2_divs` — Разделить вектор на скаляр: `d = v / s`.
- `math\linear\glm_ivec2_dot`
- `math\linear\glm_ivec2_eq` — Проверить равенство компонентов вектора заданному значению.
- `math\linear\glm_ivec2_eqv` — Проверить равенство двух векторов.
- `math\linear\glm_ivec2_fill` — Заполнить вектор указанным значением.
- `math\linear\glm_ivec2_maxadd` — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- `math\linear\glm_ivec2_maxsub` — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- `math\linear\glm_ivec2_maxv` — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- `math\linear\glm_ivec2_minadd` — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- `math\linear\glm_ivec2_minsub` — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- `math\linear\glm_ivec2_minv` — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- `math\linear\glm_ivec2_mod` — Покомпонентно вычислить остатки деления одного вектора на другой: `d = a % b`.
- `math\linear\glm_ivec2_mul` — Перемножить векторы `a` и `b` и записать результат в `dest`.
- `math\linear\glm_ivec2_muladd` — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- `math\linear\glm_ivec2_muladds` — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- `math\linear\glm_ivec2_mulsub` — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- `math\linear\glm_ivec2_mulsubs` — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- `math\linear\glm_ivec2_one` — Установить все компоненты `v` в 1.
- `math\linear\glm_ivec2_print`
- `math\linear\glm_ivec2_scale` — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- `math\linear\glm_ivec2_sub` — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- `math\linear\glm_ivec2_subadd` — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- `math\linear\glm_ivec2_subadds` — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- `math\linear\glm_ivec2_subs` — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- `math\linear\glm_ivec2_subsub` — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- `math\linear\glm_ivec2_subsubs` — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- `math\linear\glm_ivec2_zero` — Установить все компоненты `v` в 0.


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

- `math\linear\glm_ivec3` — Инициализировать `ivec3` из `ivec4`.
- `math\linear\glm_ivec3_abs` — Вычислить абсолютное значение `v`.
- `math\linear\glm_ivec3_add` — Сложить векторы `a` и `b` и сохранить в `dest`.
- `math\linear\glm_ivec3_addadd` — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- `math\linear\glm_ivec3_addadds` — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- `math\linear\glm_ivec3_adds` — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- `math\linear\glm_ivec3_addsub` — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- `math\linear\glm_ivec3_addsubs` — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- `math\linear\glm_ivec3_clamp` — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- `math\linear\glm_ivec3_copy` — Скопировать все компоненты `a` в `dest`.
- `math\linear\glm_ivec3_distance` — Расстояние между двумя векторами.
- `math\linear\glm_ivec3_distance2` — Вычислить квадрат расстояния между двумя векторами.
- `math\linear\glm_ivec3_div` — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- `math\linear\glm_ivec3_divs` — Разделить вектор на скаляр: `d = v / s`.
- `math\linear\glm_ivec3_dot`
- `math\linear\glm_ivec3_eq` — Проверить равенство компонентов вектора заданному значению.
- `math\linear\glm_ivec3_eqv` — Проверить равенство двух векторов.
- `math\linear\glm_ivec3_fill` — Заполнить вектор указанным значением.
- `math\linear\glm_ivec3_maxadd` — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- `math\linear\glm_ivec3_maxsub` — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- `math\linear\glm_ivec3_maxv` — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- `math\linear\glm_ivec3_minadd` — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- `math\linear\glm_ivec3_minsub` — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- `math\linear\glm_ivec3_minv` — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- `math\linear\glm_ivec3_mod` — Вычислить поэлементный остаток от деления векторов `ivec3`: `dest = a % b`.
- `math\linear\glm_ivec3_mul` — Перемножить векторы `a` и `b` и записать результат в `dest`.
- `math\linear\glm_ivec3_muladd` — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- `math\linear\glm_ivec3_muladds` — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- `math\linear\glm_ivec3_mulsub` — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- `math\linear\glm_ivec3_mulsubs` — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- `math\linear\glm_ivec3_norm` — Евклидова длина вектора, или L2-норма.
- `math\linear\glm_ivec3_norm2` — Вычислить квадрат длины вектора `vec`.
- `math\linear\glm_ivec3_one` — Установить все компоненты `v` в 1.
- `math\linear\glm_ivec3_print`
- `math\linear\glm_ivec3_scale` — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- `math\linear\glm_ivec3_sub` — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- `math\linear\glm_ivec3_subadd` — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- `math\linear\glm_ivec3_subadds` — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- `math\linear\glm_ivec3_subs` — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- `math\linear\glm_ivec3_subsub` — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- `math\linear\glm_ivec3_subsubs` — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- `math\linear\glm_ivec3_zero` — Установить все компоненты `v` в 0.


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

- `math\linear\glm_ivec4` — Инициализировать `ivec4` из `ivec3`.
- `math\linear\glm_ivec4_abs` — Вычислить абсолютное значение `v`.
- `math\linear\glm_ivec4_add` — Сложить векторы `a` и `b` и сохранить в `dest`.
- `math\linear\glm_ivec4_addadd` — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- `math\linear\glm_ivec4_addadds` — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- `math\linear\glm_ivec4_adds` — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- `math\linear\glm_ivec4_addsub` — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- `math\linear\glm_ivec4_addsubs` — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- `math\linear\glm_ivec4_clamp` — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- `math\linear\glm_ivec4_copy` — Скопировать все компоненты `a` в `dest`.
- `math\linear\glm_ivec4_distance` — Расстояние между двумя векторами.
- `math\linear\glm_ivec4_distance2` — Вычислить квадрат расстояния между двумя векторами.
- `math\linear\glm_ivec4_maxadd` — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- `math\linear\glm_ivec4_maxsub` — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- `math\linear\glm_ivec4_maxv` — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- `math\linear\glm_ivec4_minadd` — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- `math\linear\glm_ivec4_minsub` — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- `math\linear\glm_ivec4_minv` — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- `math\linear\glm_ivec4_mul` — Перемножить векторы `a` и `b` и записать результат в `dest`.
- `math\linear\glm_ivec4_muladd` — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- `math\linear\glm_ivec4_muladds` — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- `math\linear\glm_ivec4_mulsub` — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- `math\linear\glm_ivec4_mulsubs` — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- `math\linear\glm_ivec4_one` — Установить все компоненты `v` в 1.
- `math\linear\glm_ivec4_print`
- `math\linear\glm_ivec4_scale` — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- `math\linear\glm_ivec4_sub` — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- `math\linear\glm_ivec4_subadd` — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- `math\linear\glm_ivec4_subadds` — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- `math\linear\glm_ivec4_subs` — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- `math\linear\glm_ivec4_subsub` — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- `math\linear\glm_ivec4_subsubs` — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- `math\linear\glm_ivec4_zero` — Установить все компоненты `v` в 0.


<a id="family-v2"></a>
### Векторы из двух компонентов

- `math\linear\glm_perlin_vec2`
- `math\linear\glm_vec2` — Инициализировать `vec2` из другого вектора.
- `math\linear\glm_vec2_abs` — Вычислить абсолютное значение `v`.
- `math\linear\glm_vec2_add` — Сложить векторы `a` и `b` и сохранить в `dest`.
- `math\linear\glm_vec2_addadd` — Сложить два вектора и прибавить результат к сумме.
- `math\linear\glm_vec2_adds` — Прибавить скаляр к вектору: `d = v + s`.
- `math\linear\glm_vec2_addsub` — Сложить два вектора и вычесть результат из `dest`.
- `math\linear\glm_vec2_center` — Найти середину между двумя векторами.
- `math\linear\glm_vec2_clamp` — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- `math\linear\glm_vec2_complex_conjugate` — Получить комплексно-сопряжённое значение вектора, рассматривая его как комплексное число.
- `math\linear\glm_vec2_complex_div` — Разделить векторы как комплексные числа.
- `math\linear\glm_vec2_complex_mul` — Перемножить векторы как комплексные числа.
- `math\linear\glm_vec2_copy` — Скопировать все компоненты `a` в `dest`.
- `math\linear\glm_vec2_cross`
- `math\linear\glm_vec2_distance` — Расстояние между двумя векторами.
- `math\linear\glm_vec2_distance2` — Вычислить квадрат расстояния между двумя векторами.
- `math\linear\glm_vec2_div` — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- `math\linear\glm_vec2_divs` — Разделить вектор на скаляр: `d = v / s`.
- `math\linear\glm_vec2_dot`
- `math\linear\glm_vec2_eq` — Проверить точное равенство компонентов вектора заданному значению.
- `math\linear\glm_vec2_eq_all` — Проверить точное равенство компонентов вектора между собой.
- `math\linear\glm_vec2_eq_eps` — Проверить равенство компонентов вектора заданному значению с допуском epsilon.
- `math\linear\glm_vec2_eqv` — Проверить точное равенство двух векторов.
- `math\linear\glm_vec2_eqv_eps` — Проверить равенство двух векторов с допуском epsilon.
- `math\linear\glm_vec2_fill` — Заполнить вектор указанным значением.
- `math\linear\glm_vec2_floor` — Округлить каждый компонент вектора вниз.
- `math\linear\glm_vec2_fract` — Получить дробную часть каждого компонента вектора.
- `math\linear\glm_vec2_isinf` — Проверить наличие `INFINITY` среди компонентов.
- `math\linear\glm_vec2_isnan` — Проверить наличие `NaN` среди компонентов.
- `math\linear\glm_vec2_isvalid` — Проверить, что все компоненты — допустимые числа.
- `math\linear\glm_vec2_lerp` — Линейная интерполяция между двумя векторами.
- `math\linear\glm_vec2_make` — Создать двумерный вектор из данных по указателю.
- `math\linear\glm_vec2_max` — Максимальный компонент вектора.
- `math\linear\glm_vec2_maxadd` — Прибавить максимум двух векторов к `dest`.
- `math\linear\glm_vec2_maxsub` — Вычесть покомпонентный максимум двух векторов из `result`/`dest`.
- `math\linear\glm_vec2_maxv` — Покомпонентные максимумы векторов.
- `math\linear\glm_vec2_min` — Минимальный компонент вектора.
- `math\linear\glm_vec2_minadd` — Прибавить минимум двух векторов к `dest`.
- `math\linear\glm_vec2_minsub` — Вычесть покомпонентный минимум двух векторов из `result`/`dest`.
- `math\linear\glm_vec2_minv` — Покомпонентные минимумы векторов.
- `math\linear\glm_vec2_mods` — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- `math\linear\glm_vec2_mul` — Покомпонентно перемножить два вектора.
- `math\linear\glm_vec2_muladd` — Перемножить два вектора и прибавить результат к `dest`.
- `math\linear\glm_vec2_muladds` — Умножить вектор на скаляр и прибавить результат к `sum`.
- `math\linear\glm_vec2_mulsub` — Перемножить два вектора и вычесть результат из `dest`.
- `math\linear\glm_vec2_mulsubs` — Умножить вектор на скаляр и вычесть результат из `sum`.
- `math\linear\glm_vec2_negate`
- `math\linear\glm_vec2_negate_to` — Поменять знак компонентов вектора и записать результат в `dest`.
- `math\linear\glm_vec2_norm` — Вычислить длину вектора `vec2`.
- `math\linear\glm_vec2_norm2` — Вычислить квадрат длины вектора `vec`.
- `math\linear\glm_vec2_normalize` — Нормализовать вектор на месте.
- `math\linear\glm_vec2_normalize_to` — Нормализовать вектор и записать результат в `dest`.
- `math\linear\glm_vec2_one`
- `math\linear\glm_vec2_print`
- `math\linear\glm_vec2_reflect` — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- `math\linear\glm_vec2_refract` — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- `math\linear\glm_vec2_rotate` — Повернуть `vec2` вокруг начала координат на заданный угол против часовой стрелки.
- `math\linear\glm_vec2_scale` — Масштабировать вектор скаляром: `result = v * s`.
- `math\linear\glm_vec2_scale_as` — Задать длину вектора: `result = unit(v) * s`.
- `math\linear\glm_vec2_sign` — Получить знак 32-битного `float`: +1, -1 или 0.
- `math\linear\glm_vec2_sqrt` — Вычислить квадратный корень каждого компонента вектора.
- `math\linear\glm_vec2_step`
- `math\linear\glm_vec2_stepr` — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- `math\linear\glm_vec2_steps` — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- `math\linear\glm_vec2_sub` — Вычесть вектор b из вектора a и записать результат в `dest`.
- `math\linear\glm_vec2_subadd` — Вычесть один вектор из другого и прибавить результат к `dest`.
- `math\linear\glm_vec2_subs` — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - s`.
- `math\linear\glm_vec2_subsub` — Вычесть один вектор из другого и вычесть результат из `dest`.
- `math\linear\glm_vec2_swap`
- `math\linear\glm_vec2_swizzle`
- `math\linear\glm_vec2_zero`


<a id="family-v4"></a>
### Векторы из четырёх компонентов

- `math\linear\glm_perlin_vec4`
- `math\linear\glm_plane_normalize`
- `math\linear\glm_vec4` — Инициализировать `vec4` из `vec3`.
- `math\linear\glm_vec4_abs` — Вычислить абсолютное значение каждого компонента вектора.
- `math\linear\glm_vec4_add` — Прибавить вектор `b` к `a` и сохранить в `dest`.
- `math\linear\glm_vec4_addadd` — Сложить два вектора и прибавить результат к сумме.
- `math\linear\glm_vec4_adds` — Прибавить скаляр к вектору: `d = v + vec(s)`.
- `math\linear\glm_vec4_addsub` — Сложить два вектора и вычесть результат из `dest`.
- `math\linear\glm_vec4_applesimd` — Преобразовать `vec4` в тип Apple SIMD `simd_float4`.
- `math\linear\glm_vec4_broadcast` — Заполнить вектор указанным значением.
- `math\linear\glm_vec4_clamp` — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- `math\linear\glm_vec4_copy` — Скопировать все компоненты `a` в `dest`.
- `math\linear\glm_vec4_copy3` — Скопировать первые три компонента `a` в `dest`.
- `math\linear\glm_vec4_cubic` — Заполнить `vec4` значениями `[S^3, S^2, S, 1]`.
- `math\linear\glm_vec4_distance` — Расстояние между двумя векторами.
- `math\linear\glm_vec4_distance2` — Вычислить квадрат расстояния между двумя векторами.
- `math\linear\glm_vec4_div` — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- `math\linear\glm_vec4_divs` — Разделить вектор `vec4` на скаляр: `d = v / s`.
- `math\linear\glm_vec4_dot`
- `math\linear\glm_vec4_eq` — Проверить точное равенство компонентов вектора заданному значению.
- `math\linear\glm_vec4_eq_all` — Проверить точное равенство компонентов вектора между собой.
- `math\linear\glm_vec4_eq_eps` — Проверить равенство компонентов вектора заданному значению с допуском epsilon.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
