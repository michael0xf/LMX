# Векторы — 3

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

- [`math\linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L11335)
- [`math\linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L18386)
- [`math\linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18391)
- [`math\linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L11414)
- [`math\linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11419)
- [`math\linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L20750)
- [`math\linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L12468)
- [`math\linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L12473)
- [`math\linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L17042)
- [`math\linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L9111)
- [`math\linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20755)
- [`math\linear\glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L17095)
- [`math\linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L11039)
- [`math\linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L9396)
- [`math\linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L15502)
- [`math\linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L15507)
- [`math\linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L11424)
- [`math\linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L15512)
- [`math\linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L14483)
- [`math\linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12158)
- [`math\linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L19953)
- [`math\linear\glms_cross`](../../docs/core_catalog/bindings/math.lm2#L14518)
- [`math\linear\glms_dot`](../../docs/core_catalog/bindings/math.lm2#L14523)
- [`math\linear\glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L20058) — Нормализовать `vec3` на месте.
- [`math\linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L18897)
- [`math\linear\glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L20643) — Инициализировать `vec3` из `vec4`.
- [`math\linear\glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L16949)
- [`math\linear\glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20158)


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

- [`math\linear\glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L11318)
- [`math\linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20760)
- [`math\linear\glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L15517)
- [`math\linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L15522)
- [`math\linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L11429)
- [`math\linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L15527)
- [`math\linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9368)
- [`math\linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L10838)
- [`math\linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L20765)
- [`math\linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L20770)
- [`math\linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9347)
- [`math\linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14488)
- [`math\linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14493)
- [`math\linear\glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L15532)
- [`math\linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L11434)
- [`math\linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L14498)
- [`math\linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L10735)
- [`math\linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L19958)
- [`math\linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10740)
- [`math\linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L14503)
- [`math\linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14508)
- [`math\linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L10745)
- [`math\linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L20775)
- [`math\linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L20780)
- [`math\linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L19963)
- [`math\linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L19968)
- [`math\linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L19973)
- [`math\linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L19978)
- [`math\linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L12478)
- [`math\linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12483)
- [`math\linear\glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13662)
- [`math\linear\glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L19983)
- [`math\linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15537)
- [`math\linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15542)
- [`math\linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L15547)
- [`math\linear\glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L19988)
- [`math\linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L15552)
- [`math\linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L15557)
- [`math\linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L15562)
- [`math\linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L12488)
- [`math\linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L12493)
- [`math\linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L11439)
- [`math\linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L15060)
- [`math\linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L15567)
- [`math\linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L10957)
- [`math\linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15572)
- [`math\linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L10962)
- [`math\linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15065)
- [`math\linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L19993)
- [`math\linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20785)
- [`math\linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L19998)
- [`math\linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L20003)
- [`math\linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L20008)
- [`math\linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L20013)
- [`math\linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L20018)
- [`math\linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20790)
- [`math\linear\glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L20023)
- [`math\linear\glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L13155)
- [`math\linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L21024)
- [`math\linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L12723)
- [`math\linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L11444)
- [`math\linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11449)
- [`math\linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L20795)
- [`math\linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L12498)
- [`math\linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L12503)
- [`math\linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L17047)
- [`math\linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L9116)
- [`math\linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20800)
- [`math\linear\glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L17100)
- [`math\linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L11044)
- [`math\linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L9401)
- [`math\linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L15577)
- [`math\linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L15582)
- [`math\linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L11454)
- [`math\linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L15587)
- [`math\linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L14513)
- [`math\linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12163)
- [`math\linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L20805)
- [`math\linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L20028)
- [`math\linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L18902)
- [`math\linear\glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L18862)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L21176) — Инициализировать `ivec2` из `ivec3` или `ivec4`.
- [`math\linear\glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L16874)
- [`math\linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20033)
- [`math\linear\glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L14528)
- [`math\linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L15592)
- [`math\linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L11949)
- [`math\linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L11583)
- [`math\linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L15597)
- [`math\linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L11954)
- [`math\linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L11821)
- [`math\linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14533)
- [`math\linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14538)
- [`math\linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14543)
- [`math\linear\glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L14548)
- [`math\linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L11588)
- [`math\linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14553)
- [`math\linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L11664)
- [`math\linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14558)
- [`math\linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L8761)
- [`math\linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15602)
- [`math\linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15607)
- [`math\linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L14563)
- [`math\linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L15612)
- [`math\linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L15617)
- [`math\linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L14568)
- [`math\linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L14573)
- [`math\linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L14578)
- [`math\linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L15622)
- [`math\linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L11959)
- [`math\linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15627)
- [`math\linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11964)
- [`math\linear\glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L13842)
- [`math\linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L9640)
- [`math\linear\glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L13165)
- [`math\linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L11593)
- [`math\linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L14583)
- [`math\linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L15632)
- [`math\linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L11969)
- [`math\linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L11598)
- [`math\linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L15637)
- [`math\linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L11974)
- [`math\linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L9645)
- [`math\linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L13847)


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L20638) — Инициализировать `ivec3` из `ivec4`.
- [`math\linear\glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L16879)
- [`math\linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20038)
- [`math\linear\glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L14588)
- [`math\linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L15642)
- [`math\linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L11979)
- [`math\linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L11603)
- [`math\linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L15647)
- [`math\linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L11984)
- [`math\linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L11826)
- [`math\linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14593)
- [`math\linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14598)
- [`math\linear\glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L14603)
- [`math\linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L11608)
- [`math\linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14608)
- [`math\linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L11669)
- [`math\linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14613)
- [`math\linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L8766)
- [`math\linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15652)
- [`math\linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15657)
- [`math\linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L14618)
- [`math\linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L15662)
- [`math\linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L15667)
- [`math\linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L14623)
- [`math\linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L14628)
- [`math\linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L14633)
- [`math\linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L15672)
- [`math\linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L11989)
- [`math\linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15677)
- [`math\linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11994)
- [`math\linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L20043)
- [`math\linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L20048)
- [`math\linear\glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L13852)
- [`math\linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L9650)
- [`math\linear\glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L13170)
- [`math\linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L11613)
- [`math\linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L14638)
- [`math\linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L15682)
- [`math\linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L11999)
- [`math\linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L11618)
- [`math\linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L15687)
- [`math\linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L12004)
- [`math\linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L9655)
- [`math\linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L13857)


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L11556) — Инициализировать `ivec4` из `ivec3`.
- [`math\linear\glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L16884)
- [`math\linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20053)
- [`math\linear\glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L14643)
- [`math\linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L15692)
- [`math\linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L12009)
- [`math\linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L11623)
- [`math\linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L15697)
- [`math\linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L12014)
- [`math\linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L11831)
- [`math\linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14648)
- [`math\linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14653)
- [`math\linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15702)
- [`math\linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15707)
- [`math\linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L14658)
- [`math\linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L15712)
- [`math\linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L15717)
- [`math\linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L14663)
- [`math\linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L14668)
- [`math\linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L15722)
- [`math\linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L12019)
- [`math\linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15727)
- [`math\linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L12024)
- [`math\linear\glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L13862)
- [`math\linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L9660)
- [`math\linear\glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L13175)
- [`math\linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L11628)
- [`math\linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L14673)
- [`math\linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L15732)
- [`math\linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L12029)
- [`math\linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L11633)
- [`math\linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L15737)
- [`math\linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L12034)
- [`math\linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L9665)
- [`math\linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L13867)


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

- [`math\linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L18892)
- [`math\linear\glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L20628) — Инициализировать `vec2` из `vec2`.
- [`math\linear\glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L16944)
- [`math\linear\glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20083)
- [`math\linear\glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L14683)
- [`math\linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L15742)
- [`math\linear\glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L10006)
- [`math\linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L15747)
- [`math\linear\glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L14688)
- [`math\linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L10843)
- [`math\linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L16463)
- [`math\linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L15752)
- [`math\linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L15757)
- [`math\linear\glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14693)
- [`math\linear\glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14698)
- [`math\linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14703)
- [`math\linear\glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L14708)
- [`math\linear\glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L10011)
- [`math\linear\glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14713)
- [`math\linear\glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L10750)
- [`math\linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20088)
- [`math\linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10755)
- [`math\linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14718)
- [`math\linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14723)
- [`math\linear\glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L8674)
- [`math\linear\glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L20093)
- [`math\linear\glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L20098)
- [`math\linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L20103)
- [`math\linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L20108)
- [`math\linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20113) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L12800)
- [`math\linear\glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L21156)
- [`math\linear\glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L20118)
- [`math\linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15762)
- [`math\linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15767)
- [`math\linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L14728)
- [`math\linear\glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L20123) — Минимальный компонент вектора.
- [`math\linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L15772)
- [`math\linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L15777)
- [`math\linear\glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L14733)
- [`math\linear\glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L10644)
- [`math\linear\glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L14738)
- [`math\linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L15782)
- [`math\linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L10967)
- [`math\linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15787)
- [`math\linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L10972)
- [`math\linear\glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L20128)
- [`math\linear\glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L20133)
- [`math\linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L20138)
- [`math\linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L20143)
- [`math\linear\glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L13937)
- [`math\linear\glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L9670)
- [`math\linear\glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L13180)
- [`math\linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L20992)
- [`math\linear\glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L12752)
- [`math\linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L10633)
- [`math\linear\glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L10649)
- [`math\linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L10654)
- [`math\linear\glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L20148)
- [`math\linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20153)
- [`math\linear\glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L17068)
- [`math\linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L10042)
- [`math\linear\glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L9326)
- [`math\linear\glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L14743)
- [`math\linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L15792)
- [`math\linear\glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L10016)
- [`math\linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L15797)
- [`math\linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L9675)
- [`math\linear\glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L13942)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
