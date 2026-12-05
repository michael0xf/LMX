# Векторы — 3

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


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L48543)
- [`math\linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L48544)
- [`math\linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L48545)
- [`math\linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L48546)
- [`math\linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L48547)
- [`math\linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L48548)
- [`math\linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L48549)
- [`math\linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L48550)
- [`math\linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L48551)
- [`math\linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L48552)
- [`math\linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L48553)
- [`math\linear\glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L48554)
- [`math\linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L48555)
- [`math\linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L48556)
- [`math\linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L48557)
- [`math\linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L48558)
- [`math\linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L48559)
- [`math\linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L48560)
- [`math\linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L48561)
- [`math\linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L48562)
- [`math\linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L48563)
- [`math\linear\glms_cross`](../../docs/core_catalog/bindings/math.lm2#L48661)
- [`math\linear\glms_dot`](../../docs/core_catalog/bindings/math.lm2#L48665)
- [`math\linear\glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L48947) — Нормализовать `vec3` на месте.
- [`math\linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L48979)
- [`math\linear\glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L49214) — Инициализировать `vec3` из `vec4`.
- [`math\linear\glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L49215)
- [`math\linear\glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L49216)


<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L48564)
- [`math\linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L48565)
- [`math\linear\glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L48566)
- [`math\linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L48567)
- [`math\linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L48568)
- [`math\linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L48569)
- [`math\linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L48570)
- [`math\linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L48571)
- [`math\linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L48572)
- [`math\linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L48573)
- [`math\linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L48574)
- [`math\linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L48575)
- [`math\linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L48576)
- [`math\linear\glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L48577)
- [`math\linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L48578)
- [`math\linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L48579)
- [`math\linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L48580)
- [`math\linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L48581)
- [`math\linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L48582)
- [`math\linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L48583)
- [`math\linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L48584)
- [`math\linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L48585)
- [`math\linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L48586)
- [`math\linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L48587)
- [`math\linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L48588)
- [`math\linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L48589)
- [`math\linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L48590)
- [`math\linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L48591)
- [`math\linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L48592)
- [`math\linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L48593)
- [`math\linear\glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L48594)
- [`math\linear\glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L48595)
- [`math\linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L48596)
- [`math\linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48597)
- [`math\linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L48598)
- [`math\linear\glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L48599)
- [`math\linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L48600)
- [`math\linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L48601)
- [`math\linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L48602)
- [`math\linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L48603)
- [`math\linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L48604)
- [`math\linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L48605)
- [`math\linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L48606)
- [`math\linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L48607)
- [`math\linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L48608)
- [`math\linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48609)
- [`math\linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48610)
- [`math\linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48611)
- [`math\linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L48612)
- [`math\linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L48613)
- [`math\linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L48614)
- [`math\linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L48615)
- [`math\linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L48616)
- [`math\linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L48617)
- [`math\linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L48618)
- [`math\linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L48619)
- [`math\linear\glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L48620)
- [`math\linear\glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L48621)
- [`math\linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L48622)
- [`math\linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L48623)
- [`math\linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L48624)
- [`math\linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L48625)
- [`math\linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L48626)
- [`math\linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L48627)
- [`math\linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L48628)
- [`math\linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L48629)
- [`math\linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L48630)
- [`math\linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L48631)
- [`math\linear\glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L48632)
- [`math\linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L48633)
- [`math\linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L48634)
- [`math\linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L48635)
- [`math\linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L48636)
- [`math\linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L48637)
- [`math\linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L48638)
- [`math\linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L48639)
- [`math\linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L48640)
- [`math\linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L48641)
- [`math\linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L48642)
- [`math\linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L48980)
- [`math\linear\glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L49052)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L48703) — Инициализировать `ivec2` из `ivec3` или `ivec4`.
- [`math\linear\glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L48704)
- [`math\linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L48705)
- [`math\linear\glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L48706)
- [`math\linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L48707)
- [`math\linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L48708)
- [`math\linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L48709)
- [`math\linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L48710)
- [`math\linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L48711)
- [`math\linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L48712)
- [`math\linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L48713)
- [`math\linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L48714)
- [`math\linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L48715)
- [`math\linear\glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L48716)
- [`math\linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L48717)
- [`math\linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L48718)
- [`math\linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L48719)
- [`math\linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L48720)
- [`math\linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L48721)
- [`math\linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L48722)
- [`math\linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48723)
- [`math\linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L48724)
- [`math\linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L48725)
- [`math\linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L48726)
- [`math\linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L48727)
- [`math\linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L48728)
- [`math\linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L48729)
- [`math\linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L48730)
- [`math\linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L48731)
- [`math\linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48732)
- [`math\linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48733)
- [`math\linear\glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L48734)
- [`math\linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L48735)
- [`math\linear\glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L48736)
- [`math\linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L48737)
- [`math\linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L48738)
- [`math\linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L48739)
- [`math\linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L48740)
- [`math\linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L48741)
- [`math\linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L48742)
- [`math\linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L48743)
- [`math\linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L48744)
- [`math\linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L48745)


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L48746) — Инициализировать `ivec3` из `ivec4`.
- [`math\linear\glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L48747)
- [`math\linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L48748)
- [`math\linear\glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L48749)
- [`math\linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L48750)
- [`math\linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L48751)
- [`math\linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L48752)
- [`math\linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L48753)
- [`math\linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L48754)
- [`math\linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L48755)
- [`math\linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L48756)
- [`math\linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L48757)
- [`math\linear\glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L48758)
- [`math\linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L48759)
- [`math\linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L48760)
- [`math\linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L48761)
- [`math\linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L48762)
- [`math\linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L48763)
- [`math\linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L48764)
- [`math\linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48765)
- [`math\linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L48766)
- [`math\linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L48767)
- [`math\linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L48768)
- [`math\linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L48769)
- [`math\linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L48770)
- [`math\linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L48771)
- [`math\linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L48772)
- [`math\linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L48773)
- [`math\linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48774)
- [`math\linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48775)
- [`math\linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L48776)
- [`math\linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L48777)
- [`math\linear\glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L48778)
- [`math\linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L48779)
- [`math\linear\glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L48780)
- [`math\linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L48781)
- [`math\linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L48782)
- [`math\linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L48783)
- [`math\linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L48784)
- [`math\linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L48785)
- [`math\linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L48786)
- [`math\linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L48787)
- [`math\linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L48788)
- [`math\linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L48789)


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L48790) — Инициализировать `ivec4` из `ivec3`.
- [`math\linear\glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L48791)
- [`math\linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L48792)
- [`math\linear\glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L48793)
- [`math\linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L48794)
- [`math\linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L48795)
- [`math\linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L48796)
- [`math\linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L48797)
- [`math\linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L48798)
- [`math\linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L48799)
- [`math\linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L48800)
- [`math\linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L48801)
- [`math\linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L48802)
- [`math\linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L48803)
- [`math\linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L48804)
- [`math\linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L48805)
- [`math\linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L48806)
- [`math\linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L48807)
- [`math\linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L48808)
- [`math\linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L48809)
- [`math\linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L48810)
- [`math\linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L48811)
- [`math\linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L48812)
- [`math\linear\glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L48813)
- [`math\linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L48814)
- [`math\linear\glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L48815)
- [`math\linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L48816)
- [`math\linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L48817)
- [`math\linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L48818)
- [`math\linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L48819)
- [`math\linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L48820)
- [`math\linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L48821)
- [`math\linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L48822)
- [`math\linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L48823)
- [`math\linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L48824)


<a id="family-v2"></a>
### Векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 компонентов (`vec2`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L48978)
- [`math\linear\glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L49146) — Инициализировать `vec2` из `vec2`.
- [`math\linear\glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L49147)
- [`math\linear\glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L49148)
- [`math\linear\glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L49149)
- [`math\linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L49150)
- [`math\linear\glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L49151)
- [`math\linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L49152)
- [`math\linear\glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L49153)
- [`math\linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L49154)
- [`math\linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L49155)
- [`math\linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L49156)
- [`math\linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L49157)
- [`math\linear\glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L49158)
- [`math\linear\glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L49159)
- [`math\linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L49160)
- [`math\linear\glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L49161)
- [`math\linear\glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L49162)
- [`math\linear\glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L49163)
- [`math\linear\glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L49164)
- [`math\linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L49165)
- [`math\linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L49166)
- [`math\linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L49167)
- [`math\linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L49168)
- [`math\linear\glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L49169)
- [`math\linear\glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L49170)
- [`math\linear\glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L49171)
- [`math\linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L49172)
- [`math\linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L49173)
- [`math\linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L49174) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L49175)
- [`math\linear\glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L49176)
- [`math\linear\glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L49177)
- [`math\linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49178)
- [`math\linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49179)
- [`math\linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L49180)
- [`math\linear\glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L49181) — Минимальный компонент вектора.
- [`math\linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L49182)
- [`math\linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L49183)
- [`math\linear\glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L49184)
- [`math\linear\glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L49185)
- [`math\linear\glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L49186)
- [`math\linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L49187)
- [`math\linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L49188)
- [`math\linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49189)
- [`math\linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49190)
- [`math\linear\glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L49191)
- [`math\linear\glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L49192)
- [`math\linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L49193)
- [`math\linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L49194)
- [`math\linear\glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L49195)
- [`math\linear\glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L49196)
- [`math\linear\glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L49197)
- [`math\linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L49198)
- [`math\linear\glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L49199)
- [`math\linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L49200)
- [`math\linear\glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L49201)
- [`math\linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L49202)
- [`math\linear\glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L49203)
- [`math\linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L49204)
- [`math\linear\glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L49205)
- [`math\linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L49206)
- [`math\linear\glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L49207)
- [`math\linear\glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L49208)
- [`math\linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L49209)
- [`math\linear\glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L49210)
- [`math\linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L49211)
- [`math\linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L49212)
- [`math\linear\glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L49213)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
