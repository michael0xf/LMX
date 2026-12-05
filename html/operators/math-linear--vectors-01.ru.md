# Векторы — 1

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glm_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21459)
- [`math\linear\glm_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21543)
- [`math\linear\glm_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25943) — Нормализовать `vec3` на месте.
- [`math\linear\glm_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25955) — Нормализовать `vec3` и записать результат в `dest`.
- [`math\linear\glm_perlin_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26438)
- [`math\linear\glm_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30101) — Инициализировать `vec3` из `vec4`.
- [`math\linear\glm_vec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30114) — Вычислить абсолютное значение каждого компонента вектора.
- [`math\linear\glm_vec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30127) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\glm_vec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30141) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\glm_vec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30155) — Прибавить скаляр к вектору: `d = v + s`.
- [`math\linear\glm_vec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30169) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\glm_vec3_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30183) — Вычислить угол между двумя векторами.
- [`math\linear\glm_vec3_applesimd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30196) — Преобразовать `vec3` в тип Apple SIMD `simd_float3`.
- [`math\linear\glm_vec3_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30208) — Заполнить вектор указанным значением.
- [`math\linear\glm_vec3_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30221) — Найти середину между двумя векторами.
- [`math\linear\glm_vec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30235) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\glm_vec3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30249) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\glm_vec3_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30262) — Вычислить векторное произведение в правой системе координат.
- [`math\linear\glm_vec3_crossn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30276) — Вычислить векторное произведение в правой системе координат и нормализовать результат.
- [`math\linear\glm_vec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30290) — Расстояние между двумя векторами.
- [`math\linear\glm_vec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30303) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\glm_vec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30316) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\glm_vec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30330) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\glm_vec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30344)
- [`math\linear\glm_vec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30357) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\glm_vec3_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30370) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\glm_vec3_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30382) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.
- [`math\linear\glm_vec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30395) — Проверить точное равенство двух векторов.
- [`math\linear\glm_vec3_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30408) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\glm_vec3_faceforward`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30421) — Получить вектор, направленный так же, как другой вектор.
- [`math\linear\glm_vec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30436) — Заполнить вектор указанным значением.
- [`math\linear\glm_vec3_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30449) — Округлить каждый компонент вектора вниз.
- [`math\linear\glm_vec3_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30462) — Получить дробную часть каждого компонента вектора.
- [`math\linear\glm_vec3_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30475) — Свести вектор суммированием компонентов.
- [`math\linear\glm_vec3_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30487) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\glm_vec3_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30499) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\glm_vec3_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30511) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\glm_vec3_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30523) — Линейная интерполяция между двумя векторами.
- [`math\linear\glm_vec3_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30538) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\glm_vec3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30553) — Создать трёхмерный вектор из данных по указателю.
- [`math\linear\glm_vec3_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30566) — Максимальный компонент вектора.
- [`math\linear\glm_vec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30578) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\glm_vec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30592) — Вычесть покомпонентный максимум двух векторов из `result`/`dest`.
- [`math\linear\glm_vec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30606) — Покомпонентные максимумы векторов.
- [`math\linear\glm_vec3_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30620) — Минимальный компонент вектора.
- [`math\linear\glm_vec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30632) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\glm_vec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30646) — Вычесть покомпонентный минимум двух векторов из `result`/`dest`.
- [`math\linear\glm_vec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30660) — Покомпонентные минимумы векторов.
- [`math\linear\glm_vec3_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30674) — Линейная интерполяция между двумя векторами.
- [`math\linear\glm_vec3_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30689) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\glm_vec3_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30704) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\glm_vec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30718) — Покомпонентно перемножить два вектора.
- [`math\linear\glm_vec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30732) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\glm_vec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30746) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\glm_vec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30760) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\glm_vec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30774) — Умножить вектор на скаляр и вычесть результат из `dest`.
- [`math\linear\glm_vec3_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30788)
- [`math\linear\glm_vec3_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30800) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\glm_vec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30813) — Евклидова длина вектора, или L2-норма.
- [`math\linear\glm_vec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30825) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\glm_vec3_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30837) — Вычислить бесконечную, или максимальную, норму `vec3`.
- [`math\linear\glm_vec3_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30849) — Вычислить L1-норму вектора `vec3` — манхэттенскую норму.
- [`math\linear\glm_vec3_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30861) — Нормализовать `vec3` на месте.
- [`math\linear\glm_vec3_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30873) — Нормализовать `vec3` и записать результат в `dest`.
- [`math\linear\glm_vec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30886)
- [`math\linear\glm_vec3_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30898) — Получить возможный ортогональный вектор.
- [`math\linear\glm_vec3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30911)
- [`math\linear\glm_vec3_proj`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30924) — Спроецировать вектор a на вектор b.
- [`math\linear\glm_vec3_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30938) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\glm_vec3_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30952) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\glm_vec3_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30967) — Повернуть `vec3` вокруг оси на заданный угол по формуле Родрига.
- [`math\linear\glm_vec3_rotate_m3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30981) — Применить матрицу вращения к вектору.
- [`math\linear\glm_vec3_rotate_m4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30995) — Применить матрицу вращения к вектору.
- [`math\linear\glm_vec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31009) — Масштабировать вектор `vec3` скаляром: `result = v * s`.
- [`math\linear\glm_vec3_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31023) — Задать длину вектора `vec3`: `result = unit(v) * s`.
- [`math\linear\glm_vec3_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31037) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\glm_vec3_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31050) — Выполнить плавную интерполяцию Эрмита между двумя векторами.
- [`math\linear\glm_vec3_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31065) — Выполнить плавную интерполяцию Эрмита между двумя векторами с ограничением параметра.
- [`math\linear\glm_vec3_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31080) — Пороговая функция с плавным переходом.
- [`math\linear\glm_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31095) — Одномерная пороговая функция с плавным переходом.
- [`math\linear\glm_vec3_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31110) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\glm_vec3_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31123)
- [`math\linear\glm_vec3_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31137) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\glm_vec3_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31151) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\glm_vec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31165) — Вычесть вектор b из вектора a и записать результат в `dest`.
- [`math\linear\glm_vec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31179) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\glm_vec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31193) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - s`.
- [`math\linear\glm_vec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31207) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\glm_vec3_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31221)
- [`math\linear\glm_vec3_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31234)
- [`math\linear\glm_vec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31248)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glm_ivec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22517) — Инициализировать `ivec2` из `vec3` или `vec4`.
- [`math\linear\glm_ivec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22530) — Вычислить абсолютное значение `v`.
- [`math\linear\glm_ivec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22543) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\glm_ivec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22557) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\glm_ivec2_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22571) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\glm_ivec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22585) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\glm_ivec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22599) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\glm_ivec2_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22613) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\glm_ivec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22627) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\glm_ivec2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22641) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\glm_ivec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22654)
- [`math\linear\glm_ivec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22667) — Расстояние между двумя векторами.
- [`math\linear\glm_ivec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22680) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\glm_ivec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22693) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\glm_ivec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22707) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\glm_ivec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22721)
- [`math\linear\glm_ivec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22734) — Проверить равенство компонентов вектора заданному значению.
- [`math\linear\glm_ivec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22747) — Проверить равенство двух векторов.
- [`math\linear\glm_ivec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22760) — Заполнить вектор указанным значением.
- [`math\linear\glm_ivec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22773) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\glm_ivec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22787) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\glm_ivec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22801) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\glm_ivec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22815) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\glm_ivec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22829) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\glm_ivec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22843) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\glm_ivec2_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22857) — Покомпонентно вычислить остатки деления одного вектора на другой: `d = a % b`.
- [`math\linear\glm_ivec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22871) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\glm_ivec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22885) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\glm_ivec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22899) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\glm_ivec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22913) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\glm_ivec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22927) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\glm_ivec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22941) — Установить все компоненты `v` в 1.
- [`math\linear\glm_ivec2_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22953)
- [`math\linear\glm_ivec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22966) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\glm_ivec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22980) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\glm_ivec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22994) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\glm_ivec2_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23008) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\glm_ivec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23022) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\glm_ivec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23036) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\glm_ivec2_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23050) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\glm_ivec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23064) — Установить все компоненты `v` в 0.


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glm_ivec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23076) — Инициализировать `ivec3` из `ivec4`.
- [`math\linear\glm_ivec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23089) — Вычислить абсолютное значение `v`.
- [`math\linear\glm_ivec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23102) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\glm_ivec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23116) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\glm_ivec3_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23130) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\glm_ivec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23144) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\glm_ivec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23158) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\glm_ivec3_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23172) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\glm_ivec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23186) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\glm_ivec3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23200) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\glm_ivec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23213) — Расстояние между двумя векторами.
- [`math\linear\glm_ivec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23226) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\glm_ivec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23239) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\glm_ivec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23253) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\glm_ivec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23267)
- [`math\linear\glm_ivec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23280) — Проверить равенство компонентов вектора заданному значению.
- [`math\linear\glm_ivec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23293) — Проверить равенство двух векторов.
- [`math\linear\glm_ivec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23306) — Заполнить вектор указанным значением.
- [`math\linear\glm_ivec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23319) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\glm_ivec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23333) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\glm_ivec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23347) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\glm_ivec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23361) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\glm_ivec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23375) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\glm_ivec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23389) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\glm_ivec3_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23403) — Вычислить поэлементный остаток от деления векторов `ivec3`: `dest = a % b`.
- [`math\linear\glm_ivec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23417) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\glm_ivec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23431) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\glm_ivec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23445) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\glm_ivec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23459) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\glm_ivec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23473) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\glm_ivec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23487) — Евклидова длина вектора, или L2-норма.
- [`math\linear\glm_ivec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23499) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\glm_ivec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23511) — Установить все компоненты `v` в 1.
- [`math\linear\glm_ivec3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23523)
- [`math\linear\glm_ivec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23536) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\glm_ivec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23550) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\glm_ivec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23564) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\glm_ivec3_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23578) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\glm_ivec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23592) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\glm_ivec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23606) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\glm_ivec3_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23620) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\glm_ivec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23634) — Установить все компоненты `v` в 0.


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glm_ivec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23646) — Инициализировать `ivec4` из `ivec3`.
- [`math\linear\glm_ivec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23660) — Вычислить абсолютное значение `v`.
- [`math\linear\glm_ivec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23673) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\glm_ivec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23687) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\glm_ivec4_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23701) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\glm_ivec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23715) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\glm_ivec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23729) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\glm_ivec4_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23743) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\glm_ivec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23757) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\glm_ivec4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23771) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\glm_ivec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23784) — Расстояние между двумя векторами.
- [`math\linear\glm_ivec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23797) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\glm_ivec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23810) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\glm_ivec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23824) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\glm_ivec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23838) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\glm_ivec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23852) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\glm_ivec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23866) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\glm_ivec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23880) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\glm_ivec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23894) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\glm_ivec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23908) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\glm_ivec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23922) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\glm_ivec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23936) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\glm_ivec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23950) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\glm_ivec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23964) — Установить все компоненты `v` в 1.
- [`math\linear\glm_ivec4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23976)
- [`math\linear\glm_ivec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L23989) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\glm_ivec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24003) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\glm_ivec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24017) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\glm_ivec4_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24031) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\glm_ivec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24045) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\glm_ivec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24059) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\glm_ivec4_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24073) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\glm_ivec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24087) — Установить все компоненты `v` в 0.


<a id="family-v2"></a>
### Векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 компонентов (`vec2`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minval`, `maxval` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glm_perlin_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26426)
- [`math\linear\glm_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29165) — Инициализировать `vec2` из другого вектора.
- [`math\linear\glm_vec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29178) — Вычислить абсолютное значение `v`.
- [`math\linear\glm_vec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29191) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\glm_vec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29205) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\glm_vec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29219) — Прибавить скаляр к вектору: `d = v + s`.
- [`math\linear\glm_vec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29233) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\glm_vec2_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29247) — Найти середину между двумя векторами.
- [`math\linear\glm_vec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29261) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\glm_vec2_complex_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29275) — Получить комплексно-сопряжённое значение вектора, рассматривая его как комплексное число.
- [`math\linear\glm_vec2_complex_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29288) — Разделить векторы как комплексные числа.
- [`math\linear\glm_vec2_complex_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29302) — Перемножить векторы как комплексные числа.
- [`math\linear\glm_vec2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29316) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\glm_vec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29329)
- [`math\linear\glm_vec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29342) — Расстояние между двумя векторами.
- [`math\linear\glm_vec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29355) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\glm_vec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29368) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\glm_vec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29382) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\glm_vec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29396)
- [`math\linear\glm_vec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29409) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\glm_vec2_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29422) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\glm_vec2_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29434) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.
- [`math\linear\glm_vec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29447) — Проверить точное равенство двух векторов.
- [`math\linear\glm_vec2_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29460) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\glm_vec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29473) — Заполнить вектор указанным значением.
- [`math\linear\glm_vec2_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29486) — Округлить каждый компонент вектора вниз.
- [`math\linear\glm_vec2_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29499) — Получить дробную часть каждого компонента вектора.
- [`math\linear\glm_vec2_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29512) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\glm_vec2_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29524) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\glm_vec2_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29536) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\glm_vec2_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29548) — Линейная интерполяция между двумя векторами.
- [`math\linear\glm_vec2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29563) — Создать двумерный вектор из данных по указателю.
- [`math\linear\glm_vec2_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29576) — Максимальный компонент вектора.
- [`math\linear\glm_vec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29588) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\glm_vec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29602) — Вычесть покомпонентный максимум двух векторов из `result`/`dest`.
- [`math\linear\glm_vec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29616) — Покомпонентные максимумы векторов.
- [`math\linear\glm_vec2_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29630) — Минимальный компонент вектора.
- [`math\linear\glm_vec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29642) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\glm_vec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29656) — Вычесть покомпонентный минимум двух векторов из `result`/`dest`.
- [`math\linear\glm_vec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29670) — Покомпонентные минимумы векторов.
- [`math\linear\glm_vec2_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29684) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\glm_vec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29698) — Покомпонентно перемножить два вектора.
- [`math\linear\glm_vec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29712) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\glm_vec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29726) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\glm_vec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29740) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\glm_vec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29754) — Умножить вектор на скаляр и вычесть результат из `sum`.
- [`math\linear\glm_vec2_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29768)
- [`math\linear\glm_vec2_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29780) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\glm_vec2_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29793) — Вычислить длину вектора `vec2`.
- [`math\linear\glm_vec2_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29805) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\glm_vec2_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29817) — Нормализовать вектор на месте.
- [`math\linear\glm_vec2_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29829) — Нормализовать вектор и записать результат в `dest`.
- [`math\linear\glm_vec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29842)
- [`math\linear\glm_vec2_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29854)
- [`math\linear\glm_vec2_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29867) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\glm_vec2_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29881) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\glm_vec2_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29896) — Повернуть `vec2` вокруг начала координат на заданный угол против часовой стрелки.
- [`math\linear\glm_vec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29910) — Масштабировать вектор скаляром: `result = v * s`.
- [`math\linear\glm_vec2_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29924) — Задать длину вектора: `result = unit(v) * s`.
- [`math\linear\glm_vec2_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29938) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\glm_vec2_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29951) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\glm_vec2_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29964)
- [`math\linear\glm_vec2_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29978) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\glm_vec2_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29992) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\glm_vec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30006) — Вычесть вектор b из вектора a и записать результат в `dest`.
- [`math\linear\glm_vec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30020) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\glm_vec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30034) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - s`.
- [`math\linear\glm_vec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30048) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\glm_vec2_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30062)
- [`math\linear\glm_vec2_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30075)
- [`math\linear\glm_vec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L30089)


<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glm_perlin_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26450)
- [`math\linear\glm_plane_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27577)
- [`math\linear\glm_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31260) — Инициализировать `vec4` из `vec3`.
- [`math\linear\glm_vec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31274) — Вычислить абсолютное значение каждого компонента вектора.
- [`math\linear\glm_vec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31287) — Прибавить вектор `b` к `a` и сохранить в `dest`.
- [`math\linear\glm_vec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31301) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\glm_vec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31315) — Прибавить скаляр к вектору: `d = v + vec(s)`.
- [`math\linear\glm_vec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31329) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\glm_vec4_applesimd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31343) — Преобразовать `vec4` в тип Apple SIMD `simd_float4`.
- [`math\linear\glm_vec4_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31355) — Заполнить вектор указанным значением.
- [`math\linear\glm_vec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31368) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\glm_vec4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31382) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\glm_vec4_copy3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31395) — Скопировать первые три компонента `a` в `dest`.
- [`math\linear\glm_vec4_cubic`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31408) — Заполнить `vec4` значениями `[S^3, S^2, S, 1]`.
- [`math\linear\glm_vec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31421) — Расстояние между двумя векторами.
- [`math\linear\glm_vec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31434) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\glm_vec4_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31447) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\glm_vec4_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31461) — Разделить вектор `vec4` на скаляр: `d = v / s`.
- [`math\linear\glm_vec4_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31475)
- [`math\linear\glm_vec4_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31488) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\glm_vec4_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31501) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\glm_vec4_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31513) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
