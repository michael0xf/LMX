# Векторы — 2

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


<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glm_vec4_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31526) — Проверить точное равенство двух векторов.
- [`math\linear\glm_vec4_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31539) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\glm_vec4_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31552) — Заполнить вектор указанным значением.
- [`math\linear\glm_vec4_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31565) — Округлить каждый компонент вектора вниз.
- [`math\linear\glm_vec4_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31578) — Получить дробную часть каждого компонента вектора.
- [`math\linear\glm_vec4_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31591) — Свести вектор суммированием компонентов.
- [`math\linear\glm_vec4_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31603) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\glm_vec4_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31615) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\glm_vec4_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31627) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\glm_vec4_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31639) — Линейная интерполяция между двумя векторами.
- [`math\linear\glm_vec4_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31654) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\glm_vec4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31669) — Создать четырёхмерный вектор из данных по указателю.
- [`math\linear\glm_vec4_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31682) — Максимальный компонент вектора.
- [`math\linear\glm_vec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31694) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\glm_vec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31708) — Вычесть покомпонентный максимум двух векторов из `dest`.
- [`math\linear\glm_vec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31722) — Покомпонентные максимумы векторов.
- [`math\linear\glm_vec4_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31736) — Минимальный компонент вектора.
- [`math\linear\glm_vec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31748) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\glm_vec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31762) — Вычесть покомпонентный минимум двух векторов из `dest`.
- [`math\linear\glm_vec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31776) — Покомпонентные минимумы векторов.
- [`math\linear\glm_vec4_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31790) — Линейная интерполяция между двумя векторами.
- [`math\linear\glm_vec4_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31805) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\glm_vec4_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31820) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\glm_vec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31834) — Покомпонентно перемножить два вектора.
- [`math\linear\glm_vec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31848) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\glm_vec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31862) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\glm_vec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31876) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\glm_vec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31890) — Умножить вектор на скаляр и вычесть результат из `dest`.
- [`math\linear\glm_vec4_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31904) — Поменять знак всех компонентов `vec4`.
- [`math\linear\glm_vec4_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31916) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\glm_vec4_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31929) — Евклидова длина вектора, или L2-норма.
- [`math\linear\glm_vec4_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31941) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\glm_vec4_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31953) — Вычислить бесконечную, или максимальную, норму `vec4`.
- [`math\linear\glm_vec4_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31965) — Вычислить L1-норму вектора `vec4` — манхэттенскую норму.
- [`math\linear\glm_vec4_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31977) — Нормализовать `vec4` на месте.
- [`math\linear\glm_vec4_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L31989) — Нормализовать `vec4` и записать результат в `dest`.
- [`math\linear\glm_vec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32002)
- [`math\linear\glm_vec4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32014)
- [`math\linear\glm_vec4_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32027) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\glm_vec4_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32041) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\glm_vec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32056) — Масштабировать вектор `vec4` скаляром: `result = v * s`.
- [`math\linear\glm_vec4_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32070) — Задать длину вектора `vec4`: `result = unit(v) * s`.
- [`math\linear\glm_vec4_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32084) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\glm_vec4_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32097) — Выполнить плавную интерполяцию Эрмита между двумя векторами.
- [`math\linear\glm_vec4_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32112) — Выполнить плавную интерполяцию Эрмита между двумя векторами с ограничением параметра.
- [`math\linear\glm_vec4_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32127) — Пороговая функция с плавным переходом.
- [`math\linear\glm_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32142) — Одномерная пороговая функция с плавным переходом.
- [`math\linear\glm_vec4_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32157) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\glm_vec4_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32170)
- [`math\linear\glm_vec4_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32184) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\glm_vec4_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32198) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\glm_vec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32212) — Вычесть вектор b из вектора a и записать результат в `dest`: `d = a - b`.
- [`math\linear\glm_vec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32226) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\glm_vec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32240) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - vec(s)`.
- [`math\linear\glm_vec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32254) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\glm_vec4_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32268)
- [`math\linear\glm_vec4_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32281)
- [`math\linear\glm_vec4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32295) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\glm_vec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32308)
- [`math\linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36771)
- [`math\linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37734)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33132)
- [`math\linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33145)
- [`math\linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33158)
- [`math\linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33172)
- [`math\linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33186)
- [`math\linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33200)
- [`math\linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33214)
- [`math\linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33228)
- [`math\linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33242)
- [`math\linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33256)
- [`math\linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33269)
- [`math\linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33282)
- [`math\linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33295)
- [`math\linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33308)
- [`math\linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33322)
- [`math\linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33336)
- [`math\linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33349)
- [`math\linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33362)
- [`math\linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33375)
- [`math\linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33388)
- [`math\linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33402)
- [`math\linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33416)
- [`math\linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33430)
- [`math\linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33444)
- [`math\linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33458)
- [`math\linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33472)
- [`math\linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33486)
- [`math\linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33500)
- [`math\linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33514)
- [`math\linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33528)
- [`math\linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33542)
- [`math\linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33556)
- [`math\linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33568)
- [`math\linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33582)
- [`math\linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33596)
- [`math\linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33610)
- [`math\linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33624)
- [`math\linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33638)
- [`math\linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33652)
- [`math\linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33666)


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33678)
- [`math\linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33691)
- [`math\linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33704)
- [`math\linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33718)
- [`math\linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33732)
- [`math\linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33746)
- [`math\linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33760)
- [`math\linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33774)
- [`math\linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33788)
- [`math\linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33802)
- [`math\linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33815)
- [`math\linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33828)
- [`math\linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33841)
- [`math\linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33855)
- [`math\linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33869)
- [`math\linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33882)
- [`math\linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33895)
- [`math\linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33908)
- [`math\linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33921)
- [`math\linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33935)
- [`math\linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33949)
- [`math\linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33963)
- [`math\linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33977)
- [`math\linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33991)
- [`math\linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34005)
- [`math\linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34019)
- [`math\linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34033)
- [`math\linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34047)
- [`math\linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34061)
- [`math\linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34075)
- [`math\linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34089)
- [`math\linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34101)
- [`math\linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34113)
- [`math\linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34125)
- [`math\linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34139)
- [`math\linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34153)
- [`math\linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34167)
- [`math\linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34181)
- [`math\linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34195)
- [`math\linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34209)
- [`math\linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34223)


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34235)
- [`math\linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34249)
- [`math\linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34262)
- [`math\linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34276)
- [`math\linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34290)
- [`math\linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34304)
- [`math\linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34318)
- [`math\linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34332)
- [`math\linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34346)
- [`math\linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34360)
- [`math\linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34373)
- [`math\linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34386)
- [`math\linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34399)
- [`math\linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34413)
- [`math\linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34427)
- [`math\linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34441)
- [`math\linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34455)
- [`math\linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34469)
- [`math\linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34483)
- [`math\linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34497)
- [`math\linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34511)
- [`math\linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34525)
- [`math\linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34539)
- [`math\linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34553)
- [`math\linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34565)
- [`math\linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34579)
- [`math\linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34593)
- [`math\linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34607)
- [`math\linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34621)
- [`math\linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34635)
- [`math\linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34649)
- [`math\linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34663)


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

- [`math\linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36747)
- [`math\linear\glmc_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39116)
- [`math\linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39129)
- [`math\linear\glmc_vec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39142)
- [`math\linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39156)
- [`math\linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39170)
- [`math\linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39184)
- [`math\linear\glmc_vec2_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39198)
- [`math\linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39212)
- [`math\linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39226)
- [`math\linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39239)
- [`math\linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39253)
- [`math\linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39267)
- [`math\linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39280)
- [`math\linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39293)
- [`math\linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39306)
- [`math\linear\glmc_vec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39319)
- [`math\linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39333)
- [`math\linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39347)
- [`math\linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39360)
- [`math\linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39373)
- [`math\linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39386)
- [`math\linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39399)
- [`math\linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39412)
- [`math\linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39425)
- [`math\linear\glmc_vec2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39440)
- [`math\linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39453)
- [`math\linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39467)
- [`math\linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39481)
- [`math\linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39495)
- [`math\linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39509)
- [`math\linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39523)
- [`math\linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39537)
- [`math\linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39551)
- [`math\linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39565)
- [`math\linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39579)
- [`math\linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39593)
- [`math\linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39607)
- [`math\linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39621)
- [`math\linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39633)
- [`math\linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39646)
- [`math\linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39658)
- [`math\linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39670)
- [`math\linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39682)
- [`math\linear\glmc_vec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39695)
- [`math\linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39707)
- [`math\linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39721)
- [`math\linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39736)
- [`math\linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39750)
- [`math\linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39764)
- [`math\linear\glmc_vec2_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39778)
- [`math\linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39792)
- [`math\linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39806)
- [`math\linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39820)
- [`math\linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39834)
- [`math\linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39848)
- [`math\linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39862)
- [`math\linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39876)
- [`math\linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39889)
- [`math\linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39903)


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |

- [`math\linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36759)
- [`math\linear\glmc_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39915)
- [`math\linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39928)
- [`math\linear\glmc_vec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39941)
- [`math\linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39955)
- [`math\linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39969)
- [`math\linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39983)
- [`math\linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39997)
- [`math\linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40010)
- [`math\linear\glmc_vec3_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40023)
- [`math\linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40037)
- [`math\linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40051)
- [`math\linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40064)
- [`math\linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40078)
- [`math\linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40092)
- [`math\linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40105)
- [`math\linear\glmc_vec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40118)
- [`math\linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40132)
- [`math\linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40146)
- [`math\linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40159)
- [`math\linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40172)
- [`math\linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40184)
- [`math\linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40197)
- [`math\linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40210)
- [`math\linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40223)
- [`math\linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40238)
- [`math\linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40251)
- [`math\linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40264)
- [`math\linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40277)
- [`math\linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40289)
- [`math\linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40301)
- [`math\linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40313)
- [`math\linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40325)
- [`math\linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40340)
- [`math\linear\glmc_vec3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40355)
- [`math\linear\glmc_vec3_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40368)
- [`math\linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40380)
- [`math\linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40394)
- [`math\linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40408)
- [`math\linear\glmc_vec3_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40422)
- [`math\linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40434)
- [`math\linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40448)
- [`math\linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40462)
- [`math\linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40476)
- [`math\linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40491)
- [`math\linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40506)
- [`math\linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40520)
- [`math\linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40534)
- [`math\linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40548)
- [`math\linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40562)
- [`math\linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40576)
- [`math\linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40590)
- [`math\linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40604)
- [`math\linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40616)
- [`math\linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40629)
- [`math\linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40641)
- [`math\linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40653)
- [`math\linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40665)
- [`math\linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40677)
- [`math\linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40689)
- [`math\linear\glmc_vec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40702)
- [`math\linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40714)
- [`math\linear\glmc_vec3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40727)
- [`math\linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40740)
- [`math\linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40754)
- [`math\linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40768)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
