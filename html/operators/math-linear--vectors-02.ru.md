# Векторы — 2

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math\linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L50135) — Проверить точное равенство двух векторов.
- [`math\linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L50136) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L50137) — Заполнить вектор указанным значением.
- [`math\linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L50138) — Округлить каждый компонент вектора вниз.
- [`math\linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L50139) — Получить дробную часть каждого компонента вектора.
- [`math\linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L50140) — Свести вектор суммированием компонентов.
- [`math\linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L50141) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L50142) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L50143) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L50145) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L50146) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L50147) — Создать четырёхмерный вектор из данных по указателю.
- [`math\linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L50148) — Максимальный компонент вектора.
- [`math\linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L50149) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L50150) — Вычесть покомпонентный максимум двух векторов из `dest`.
- [`math\linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L50151) — Покомпонентные максимумы векторов.
- [`math\linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L50152) — Минимальный компонент вектора.
- [`math\linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L50153) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L50154) — Вычесть покомпонентный минимум двух векторов из `dest`.
- [`math\linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L50155) — Покомпонентные минимумы векторов.
- [`math\linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L50156) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L50157) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L50158) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L50159) — Покомпонентно перемножить два вектора.
- [`math\linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L50162) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L50163) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L50164) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L50165) — Умножить вектор на скаляр и вычесть результат из `dest`.
- [`math\linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L50166) — Поменять знак всех компонентов `vec4`.
- [`math\linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L50167) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L50168) — Евклидова длина вектора, или L2-норма.
- [`math\linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L50169) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L50170) — Вычислить бесконечную, или максимальную, норму `vec4`.
- [`math\linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L50171) — Вычислить L1-норму вектора `vec4` — манхэттенскую норму.
- [`math\linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L50172) — Нормализовать `vec4` на месте.
- [`math\linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L50173) — Нормализовать `vec4` и записать результат в `dest`.
- [`math\linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L50174)
- [`math\linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L50175)
- [`math\linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L50176) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L50177) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L50178) — Масштабировать вектор `vec4` скаляром: `result = v * s`.
- [`math\linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L50179) — Задать длину вектора `vec4`: `result = unit(v) * s`.
- [`math\linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L50180) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L50181) — Выполнить плавную интерполяцию Эрмита между двумя векторами.
- [`math\linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L50182) — Выполнить плавную интерполяцию Эрмита между двумя векторами с ограничением параметра.
- [`math\linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L50183) — Пороговая функция с плавным переходом.
- [`math\linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L50184) — Одномерная пороговая функция с плавным переходом.
- [`math\linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L50185) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L50186)
- [`math\linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L50187) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L50188) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L50189) — Вычесть вектор b из вектора a и записать результат в `dest`: `d = a - b`.
- [`math\linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L50190) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L50191) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - vec(s)`.
- [`math\linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L50192) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L50193)
- [`math\linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L50194)
- [`math\linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L50195) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L50196)
- [`math\linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L48248)
- [`math\linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L48318)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L47980)
- [`math\linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L47981)
- [`math\linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L47982)
- [`math\linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L47983)
- [`math\linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L47984)
- [`math\linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L47985)
- [`math\linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L47986)
- [`math\linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L47987)
- [`math\linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L47988)
- [`math\linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L47989)
- [`math\linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L47990)
- [`math\linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L47991)
- [`math\linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L47992)
- [`math\linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L47993)
- [`math\linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L47994)
- [`math\linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L47995)
- [`math\linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L47996)
- [`math\linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L47997)
- [`math\linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L47998)
- [`math\linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L47999)
- [`math\linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48000)
- [`math\linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L48001)
- [`math\linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L48002)
- [`math\linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L48003)
- [`math\linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L48004)
- [`math\linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L48005)
- [`math\linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L48006)
- [`math\linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L48007)
- [`math\linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L48008)
- [`math\linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48009)
- [`math\linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48010)
- [`math\linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L48011)
- [`math\linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L48012)
- [`math\linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L48013)
- [`math\linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L48014)
- [`math\linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L48015)
- [`math\linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L48016)
- [`math\linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L48017)
- [`math\linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L48018)
- [`math\linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L48019)


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L48020)
- [`math\linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L48021)
- [`math\linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L48022)
- [`math\linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L48023)
- [`math\linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L48024)
- [`math\linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L48025)
- [`math\linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L48026)
- [`math\linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L48027)
- [`math\linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L48028)
- [`math\linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L48029)
- [`math\linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L48030)
- [`math\linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L48031)
- [`math\linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L48032)
- [`math\linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L48033)
- [`math\linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L48034)
- [`math\linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L48035)
- [`math\linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L48036)
- [`math\linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L48037)
- [`math\linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L48038)
- [`math\linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48039)
- [`math\linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L48040)
- [`math\linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L48041)
- [`math\linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L48042)
- [`math\linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L48043)
- [`math\linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L48044)
- [`math\linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L48045)
- [`math\linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L48046)
- [`math\linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L48047)
- [`math\linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48048)
- [`math\linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48049)
- [`math\linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L48050)
- [`math\linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L48051)
- [`math\linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L48052)
- [`math\linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L48053)
- [`math\linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L48054)
- [`math\linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L48055)
- [`math\linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L48056)
- [`math\linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L48057)
- [`math\linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L48058)
- [`math\linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L48059)
- [`math\linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L48060)


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L48061)
- [`math\linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L48062)
- [`math\linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L48063)
- [`math\linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L48064)
- [`math\linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L48065)
- [`math\linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L48066)
- [`math\linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L48067)
- [`math\linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L48068)
- [`math\linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L48069)
- [`math\linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L48070)
- [`math\linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L48071)
- [`math\linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L48072)
- [`math\linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L48073)
- [`math\linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48074)
- [`math\linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L48075)
- [`math\linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L48076)
- [`math\linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L48077)
- [`math\linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L48078)
- [`math\linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L48079)
- [`math\linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L48080)
- [`math\linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L48081)
- [`math\linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48082)
- [`math\linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48083)
- [`math\linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L48084)
- [`math\linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L48085)
- [`math\linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L48086)
- [`math\linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L48087)
- [`math\linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L48088)
- [`math\linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L48089)
- [`math\linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L48090)
- [`math\linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L48091)
- [`math\linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L48092)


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

- [`math\linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L48246)
- [`math\linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L48419)
- [`math\linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L48420)
- [`math\linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L48421)
- [`math\linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L48422)
- [`math\linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L48423)
- [`math\linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L48424)
- [`math\linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L48425)
- [`math\linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L48426)
- [`math\linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L48427)
- [`math\linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L48428)
- [`math\linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L48429)
- [`math\linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L48430)
- [`math\linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L48431)
- [`math\linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L48432)
- [`math\linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L48433)
- [`math\linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L48434)
- [`math\linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L48435)
- [`math\linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L48436)
- [`math\linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L48437)
- [`math\linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L48438)
- [`math\linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L48439)
- [`math\linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L48440)
- [`math\linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L48441)
- [`math\linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L48442)
- [`math\linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L48443)
- [`math\linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L48444)
- [`math\linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48445)
- [`math\linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L48446)
- [`math\linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L48447)
- [`math\linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L48448)
- [`math\linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L48449)
- [`math\linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L48450)
- [`math\linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L48451)
- [`math\linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L48452)
- [`math\linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L48453)
- [`math\linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48454)
- [`math\linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48455)
- [`math\linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L48456)
- [`math\linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L48457)
- [`math\linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L48458)
- [`math\linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L48459)
- [`math\linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L48460)
- [`math\linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L48461)
- [`math\linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L48462)
- [`math\linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L48463)
- [`math\linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L48464)
- [`math\linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L48465)
- [`math\linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L48466)
- [`math\linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L48467)
- [`math\linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L48468)
- [`math\linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L48469)
- [`math\linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L48470)
- [`math\linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L48471)
- [`math\linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L48472)
- [`math\linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L48473)
- [`math\linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L48474)
- [`math\linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L48475)
- [`math\linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L48476)
- [`math\linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L48477)


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |

- [`math\linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L48247)
- [`math\linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L48478)
- [`math\linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L48479)
- [`math\linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L48480)
- [`math\linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L48481)
- [`math\linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L48482)
- [`math\linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L48483)
- [`math\linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L48484)
- [`math\linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L48485)
- [`math\linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L48486)
- [`math\linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L48487)
- [`math\linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L48488)
- [`math\linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L48489)
- [`math\linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L48490)
- [`math\linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L48491)
- [`math\linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L48492)
- [`math\linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L48493)
- [`math\linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L48494)
- [`math\linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L48495)
- [`math\linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L48496)
- [`math\linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L48497)
- [`math\linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L48498)
- [`math\linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L48499)
- [`math\linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L48500)
- [`math\linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L48501)
- [`math\linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L48502)
- [`math\linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L48503)
- [`math\linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L48504)
- [`math\linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L48505)
- [`math\linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L48506)
- [`math\linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L48507)
- [`math\linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L48508)
- [`math\linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L48509)
- [`math\linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L48510)
- [`math\linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L48511)
- [`math\linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L48512)
- [`math\linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L48513)
- [`math\linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48514)
- [`math\linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L48515)
- [`math\linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L48516)
- [`math\linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L48517)
- [`math\linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L48518)
- [`math\linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L48519)
- [`math\linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L48520)
- [`math\linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L48521)
- [`math\linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L48522)
- [`math\linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L48523)
- [`math\linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L48524)
- [`math\linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L48525)
- [`math\linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48526)
- [`math\linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48527)
- [`math\linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48528)
- [`math\linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L48529)
- [`math\linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L48530)
- [`math\linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L48531)
- [`math\linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L48532)
- [`math\linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L48533)
- [`math\linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L48534)
- [`math\linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L48535)
- [`math\linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L48536)
- [`math\linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L48537)
- [`math\linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L48538)
- [`math\linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L48539)
- [`math\linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L48540)
- [`math\linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L48541)
- [`math\linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L48542)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
