# Векторы — 2

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math\linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L15023) — Проверить точное равенство двух векторов.
- [`math\linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L15028) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L10820) — Заполнить вектор указанным значением.
- [`math\linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L20915) — Округлить каждый компонент вектора вниз.
- [`math\linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L20920) — Получить дробную часть каждого компонента вектора.
- [`math\linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L20553) — Свести вектор суммированием компонентов.
- [`math\linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L20558) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L20563) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20568) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L12568) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12573) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13727) — Создать четырёхмерный вектор из данных по указателю.
- [`math\linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L20573) — Максимальный компонент вектора.
- [`math\linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16367) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16372) — Вычесть покомпонентный максимум двух векторов из `dest`.
- [`math\linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L16377) — Покомпонентные максимумы векторов.
- [`math\linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L20578) — Минимальный компонент вектора.
- [`math\linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L16382) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L16387) — Вычесть покомпонентный минимум двух векторов из `dest`.
- [`math\linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L16392) — Покомпонентные минимумы векторов.
- [`math\linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L12578) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L12583) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L11529) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L16397) — Покомпонентно перемножить два вектора.
- [`math\linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L16402) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L11017) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16407) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11022) — Умножить вектор на скаляр и вычесть результат из `dest`.
- [`math\linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L20583) — Поменять знак всех компонентов `vec4`.
- [`math\linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20925) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L20588) — Евклидова длина вектора, или L2-норма.
- [`math\linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L20593) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L20598) — Вычислить бесконечную, или максимальную, норму `vec4`.
- [`math\linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L20603) — Вычислить L1-норму вектора `vec4` — манхэттенскую норму.
- [`math\linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L20608) — Нормализовать `vec4` на месте.
- [`math\linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20930) — Нормализовать `vec4` и записать результат в `dest`.
- [`math\linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L20613)
- [`math\linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L13225)
- [`math\linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L21039) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L12738) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L11534) — Масштабировать вектор `vec4` скаляром: `result = v * s`.
- [`math\linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11539) — Задать длину вектора `vec4`: `result = unit(v) * s`.
- [`math\linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L20935) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L12588) — Выполнить плавную интерполяцию Эрмита между двумя векторами.
- [`math\linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L12593) — Выполнить плавную интерполяцию Эрмита между двумя векторами с ограничением параметра.
- [`math\linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L17057) — Пороговая функция с плавным переходом.
- [`math\linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L9126) — Одномерная пороговая функция с плавным переходом.
- [`math\linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20940) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L17115)
- [`math\linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L11059) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L9416) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L16412) — Вычесть вектор b из вектора a и записать результат в `dest`: `d = a - b`.
- [`math\linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L16417) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L11544) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - vec(s)`.
- [`math\linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L16422) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L15033)
- [`math\linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12178)
- [`math\linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L20945) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L20618)
- [`math\linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L18887)
- [`math\linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L18857)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L13738)
- [`math\linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20680)
- [`math\linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L15077)
- [`math\linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L15082)
- [`math\linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L11859)
- [`math\linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L12190)
- [`math\linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L15087)
- [`math\linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L11864)
- [`math\linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L11806)
- [`math\linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L16433)
- [`math\linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14368)
- [`math\linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14373)
- [`math\linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14378)
- [`math\linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L15092)
- [`math\linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L12195)
- [`math\linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14383)
- [`math\linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L11644)
- [`math\linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14388)
- [`math\linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L11649)
- [`math\linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15097)
- [`math\linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15102)
- [`math\linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L15107)
- [`math\linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L15112)
- [`math\linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L15117)
- [`math\linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L15122)
- [`math\linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L15127)
- [`math\linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L15132)
- [`math\linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L15137)
- [`math\linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L11869)
- [`math\linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15142)
- [`math\linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11874)
- [`math\linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L19813)
- [`math\linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L12200)
- [`math\linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L15147)
- [`math\linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L15152)
- [`math\linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L11879)
- [`math\linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L12205)
- [`math\linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L15157)
- [`math\linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L11884)
- [`math\linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L19818)


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L20654)
- [`math\linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20685)
- [`math\linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L15162)
- [`math\linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L15167)
- [`math\linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L11889)
- [`math\linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L12210)
- [`math\linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L15172)
- [`math\linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L11894)
- [`math\linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L11811)
- [`math\linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L16438)
- [`math\linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14393)
- [`math\linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14398)
- [`math\linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L15177)
- [`math\linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L12215)
- [`math\linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14403)
- [`math\linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L11654)
- [`math\linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14408)
- [`math\linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L11659)
- [`math\linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15182)
- [`math\linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15187)
- [`math\linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L15192)
- [`math\linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L15197)
- [`math\linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L15202)
- [`math\linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L15207)
- [`math\linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L15212)
- [`math\linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L15217)
- [`math\linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L15222)
- [`math\linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L11899)
- [`math\linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15227)
- [`math\linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11904)
- [`math\linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L19823)
- [`math\linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L19828)
- [`math\linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L19833)
- [`math\linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L12220)
- [`math\linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L15232)
- [`math\linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L15237)
- [`math\linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L11909)
- [`math\linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L12225)
- [`math\linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L15242)
- [`math\linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L11914)
- [`math\linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L19838)


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L12136)
- [`math\linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20690)
- [`math\linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L15247)
- [`math\linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L15252)
- [`math\linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L11919)
- [`math\linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L12230)
- [`math\linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L15257)
- [`math\linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L11924)
- [`math\linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L11816)
- [`math\linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L16443)
- [`math\linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14413)
- [`math\linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14418)
- [`math\linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15262)
- [`math\linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15267)
- [`math\linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L15272)
- [`math\linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L15277)
- [`math\linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L15282)
- [`math\linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L15287)
- [`math\linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L15292)
- [`math\linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L15297)
- [`math\linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L11929)
- [`math\linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15302)
- [`math\linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11934)
- [`math\linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L19843)
- [`math\linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L12235)
- [`math\linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L15307)
- [`math\linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L15312)
- [`math\linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L11939)
- [`math\linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L12240)
- [`math\linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L15317)
- [`math\linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L11944)
- [`math\linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L19848)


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

- [`math\linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L18877)
- [`math\linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L13743)
- [`math\linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20695)
- [`math\linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L15327)
- [`math\linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L15332)
- [`math\linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L11374)
- [`math\linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L15337)
- [`math\linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L15342)
- [`math\linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L10875)
- [`math\linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L16448)
- [`math\linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L15347)
- [`math\linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L15352)
- [`math\linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L16453)
- [`math\linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14423)
- [`math\linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14428)
- [`math\linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14433)
- [`math\linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L15357)
- [`math\linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L11379)
- [`math\linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14438)
- [`math\linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L10710)
- [`math\linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14443)
- [`math\linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L10715)
- [`math\linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L20700)
- [`math\linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L20705)
- [`math\linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L12443)
- [`math\linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13652)
- [`math\linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15362)
- [`math\linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15367)
- [`math\linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L15372)
- [`math\linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L15377)
- [`math\linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L15382)
- [`math\linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L15387)
- [`math\linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L11384)
- [`math\linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L15392)
- [`math\linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L15397)
- [`math\linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L10932)
- [`math\linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15402)
- [`math\linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L10937)
- [`math\linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L19853)
- [`math\linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20710)
- [`math\linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L19858)
- [`math\linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L19863)
- [`math\linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L19868)
- [`math\linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20715)
- [`math\linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L19873)
- [`math\linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L21014)
- [`math\linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L12713)
- [`math\linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L11357)
- [`math\linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L11389)
- [`math\linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11394)
- [`math\linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L17090)
- [`math\linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L11034)
- [`math\linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L9391)
- [`math\linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L15407)
- [`math\linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L15412)
- [`math\linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L11399)
- [`math\linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L15417)
- [`math\linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L14448)
- [`math\linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12153)
- [`math\linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L19878)


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |

- [`math\linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L18882)
- [`math\linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L20659)
- [`math\linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20720)
- [`math\linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L15422)
- [`math\linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L15427)
- [`math\linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L11404)
- [`math\linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L15432)
- [`math\linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L14453)
- [`math\linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9363)
- [`math\linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L15437)
- [`math\linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L10833)
- [`math\linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L16458)
- [`math\linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L15442)
- [`math\linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L15447)
- [`math\linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14458)
- [`math\linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14463)
- [`math\linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L15452)
- [`math\linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L10942)
- [`math\linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14468)
- [`math\linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L10720)
- [`math\linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L19883)
- [`math\linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10725)
- [`math\linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14473)
- [`math\linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14478)
- [`math\linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L18769)
- [`math\linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10730)
- [`math\linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L20725)
- [`math\linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L20730)
- [`math\linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L19888)
- [`math\linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L19893)
- [`math\linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L19898)
- [`math\linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L19903)
- [`math\linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L12448)
- [`math\linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12453)
- [`math\linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13657)
- [`math\linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L19908)
- [`math\linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15457)
- [`math\linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15462)
- [`math\linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L15467)
- [`math\linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L19913)
- [`math\linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L15472)
- [`math\linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L15477)
- [`math\linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L15482)
- [`math\linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L12458)
- [`math\linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L12463)
- [`math\linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L11409)
- [`math\linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L15050)
- [`math\linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L15487)
- [`math\linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L10947)
- [`math\linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15492)
- [`math\linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L10952)
- [`math\linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15055)
- [`math\linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L19918)
- [`math\linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20735)
- [`math\linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L19923)
- [`math\linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L19928)
- [`math\linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L19933)
- [`math\linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L19938)
- [`math\linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L19943)
- [`math\linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20740)
- [`math\linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L19948)
- [`math\linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L20745)
- [`math\linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L13150)
- [`math\linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L15497)
- [`math\linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L21019)
- [`math\linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L12718)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
