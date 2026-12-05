# Векторы — 3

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
| `a`, `b`, `v` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40783)
- [`math\linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40797)
- [`math\linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40811)
- [`math\linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40825)
- [`math\linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40839)
- [`math\linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40853)
- [`math\linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40866)
- [`math\linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40881)
- [`math\linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40896)
- [`math\linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40911)
- [`math\linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40926)
- [`math\linear\glmc_vec3_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40939)
- [`math\linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40953)
- [`math\linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40967)
- [`math\linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40981)
- [`math\linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L40995)
- [`math\linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41009)
- [`math\linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41023)
- [`math\linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41037)
- [`math\linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41050)
- [`math\linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41064)
- [`math\linear\glms_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42371)
- [`math\linear\glms_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42425)
- [`math\linear\glms_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46076) — Нормализовать `vec3` на месте.
- [`math\linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46500)
- [`math\linear\glms_vec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49597) — Инициализировать `vec3` из `vec4`.
- [`math\linear\glms_vec3_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49609)
- [`math\linear\glms_vec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49621)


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

- [`math\linear\glmc_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41076)
- [`math\linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41090)
- [`math\linear\glmc_vec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41103)
- [`math\linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41117)
- [`math\linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41131)
- [`math\linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41145)
- [`math\linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41159)
- [`math\linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41172)
- [`math\linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41186)
- [`math\linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41199)
- [`math\linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41212)
- [`math\linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41225)
- [`math\linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41238)
- [`math\linear\glmc_vec4_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41251)
- [`math\linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41265)
- [`math\linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41279)
- [`math\linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41292)
- [`math\linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41305)
- [`math\linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41317)
- [`math\linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41330)
- [`math\linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41343)
- [`math\linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41356)
- [`math\linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41369)
- [`math\linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41382)
- [`math\linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41395)
- [`math\linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41407)
- [`math\linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41419)
- [`math\linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41431)
- [`math\linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41443)
- [`math\linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41458)
- [`math\linear\glmc_vec4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41473)
- [`math\linear\glmc_vec4_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41486)
- [`math\linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41498)
- [`math\linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41512)
- [`math\linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41526)
- [`math\linear\glmc_vec4_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41540)
- [`math\linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41552)
- [`math\linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41566)
- [`math\linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41580)
- [`math\linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41594)
- [`math\linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41609)
- [`math\linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41624)
- [`math\linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41638)
- [`math\linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41652)
- [`math\linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41666)
- [`math\linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41680)
- [`math\linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41694)
- [`math\linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41708)
- [`math\linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41722)
- [`math\linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41734)
- [`math\linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41747)
- [`math\linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41759)
- [`math\linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41771)
- [`math\linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41783)
- [`math\linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41795)
- [`math\linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41807)
- [`math\linear\glmc_vec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41820)
- [`math\linear\glmc_vec4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41832)
- [`math\linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41845)
- [`math\linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41859)
- [`math\linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41874)
- [`math\linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41888)
- [`math\linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41902)
- [`math\linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41915)
- [`math\linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41930)
- [`math\linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41945)
- [`math\linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41960)
- [`math\linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41975)
- [`math\linear\glmc_vec4_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L41988)
- [`math\linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42002)
- [`math\linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42016)
- [`math\linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42030)
- [`math\linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42044)
- [`math\linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42058)
- [`math\linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42072)
- [`math\linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42086)
- [`math\linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42099)
- [`math\linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42113)
- [`math\linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42126)
- [`math\linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46512)
- [`math\linear\glms_plane_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47483)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42915) — Инициализировать `ivec2` из `ivec3` или `ivec4`.
- [`math\linear\glms_ivec2_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42927)
- [`math\linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42939)
- [`math\linear\glms_ivec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42951)
- [`math\linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42964)
- [`math\linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42978)
- [`math\linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42992)
- [`math\linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43005)
- [`math\linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43019)
- [`math\linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43033)
- [`math\linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43047)
- [`math\linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43060)
- [`math\linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43073)
- [`math\linear\glms_ivec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43086)
- [`math\linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43099)
- [`math\linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43112)
- [`math\linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43125)
- [`math\linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43138)
- [`math\linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43151)
- [`math\linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43163)
- [`math\linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43177)
- [`math\linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43191)
- [`math\linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43204)
- [`math\linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43218)
- [`math\linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43232)
- [`math\linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43245)
- [`math\linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43258)
- [`math\linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43271)
- [`math\linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43285)
- [`math\linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43299)
- [`math\linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43313)
- [`math\linear\glms_ivec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43327)
- [`math\linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43338)
- [`math\linear\glms_ivec2_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43352)
- [`math\linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43365)
- [`math\linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43378)
- [`math\linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43391)
- [`math\linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43405)
- [`math\linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43419)
- [`math\linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43432)
- [`math\linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43446)
- [`math\linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43460)
- [`math\linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43474)


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43485) — Инициализировать `ivec3` из `ivec4`.
- [`math\linear\glms_ivec3_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43497)
- [`math\linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43509)
- [`math\linear\glms_ivec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43521)
- [`math\linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43534)
- [`math\linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43548)
- [`math\linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43562)
- [`math\linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43575)
- [`math\linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43589)
- [`math\linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43603)
- [`math\linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43617)
- [`math\linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43630)
- [`math\linear\glms_ivec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43643)
- [`math\linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43656)
- [`math\linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43669)
- [`math\linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43682)
- [`math\linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43695)
- [`math\linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43708)
- [`math\linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43720)
- [`math\linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43734)
- [`math\linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43748)
- [`math\linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43761)
- [`math\linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43775)
- [`math\linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43789)
- [`math\linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43802)
- [`math\linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43815)
- [`math\linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43828)
- [`math\linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43842)
- [`math\linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43856)
- [`math\linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43870)
- [`math\linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43884)
- [`math\linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43896)
- [`math\linear\glms_ivec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43908)
- [`math\linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43919)
- [`math\linear\glms_ivec3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43933)
- [`math\linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43946)
- [`math\linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43959)
- [`math\linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43972)
- [`math\linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L43986)
- [`math\linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44000)
- [`math\linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44013)
- [`math\linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44027)
- [`math\linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44041)
- [`math\linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44055)


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44066) — Инициализировать `ivec4` из `ivec3`.
- [`math\linear\glms_ivec4_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44079)
- [`math\linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44091)
- [`math\linear\glms_ivec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44103)
- [`math\linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44116)
- [`math\linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44130)
- [`math\linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44144)
- [`math\linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44157)
- [`math\linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44171)
- [`math\linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44185)
- [`math\linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44199)
- [`math\linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44212)
- [`math\linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44225)
- [`math\linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44239)
- [`math\linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44253)
- [`math\linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44266)
- [`math\linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44280)
- [`math\linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44294)
- [`math\linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44307)
- [`math\linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44320)
- [`math\linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44334)
- [`math\linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44348)
- [`math\linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44362)
- [`math\linear\glms_ivec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44376)
- [`math\linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44387)
- [`math\linear\glms_ivec4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44401)
- [`math\linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44414)
- [`math\linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44427)
- [`math\linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44440)
- [`math\linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44454)
- [`math\linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44468)
- [`math\linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44481)
- [`math\linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44495)
- [`math\linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44509)
- [`math\linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44523)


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

- [`math\linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46488)
- [`math\linear\glms_vec2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48716) — Инициализировать `vec2` из `vec2`.
- [`math\linear\glms_vec2_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48728)
- [`math\linear\glms_vec2_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48740)
- [`math\linear\glms_vec2_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48752)
- [`math\linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48765)
- [`math\linear\glms_vec2_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48779)
- [`math\linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48792)
- [`math\linear\glms_vec2_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48806)
- [`math\linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48819)
- [`math\linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48833)
- [`math\linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48846)
- [`math\linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48860)
- [`math\linear\glms_vec2_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48874)
- [`math\linear\glms_vec2_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48887)
- [`math\linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48900)
- [`math\linear\glms_vec2_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48913)
- [`math\linear\glms_vec2_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48926)
- [`math\linear\glms_vec2_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48939)
- [`math\linear\glms_vec2_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48952)
- [`math\linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48965)
- [`math\linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48977)
- [`math\linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48990)
- [`math\linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49003)
- [`math\linear\glms_vec2_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49016)
- [`math\linear\glms_vec2_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49028)
- [`math\linear\glms_vec2_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49040)
- [`math\linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49052)
- [`math\linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49064)
- [`math\linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49076) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49088)
- [`math\linear\glms_vec2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49102)
- [`math\linear\glms_vec2_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49114)
- [`math\linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49126)
- [`math\linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49140)
- [`math\linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49154)
- [`math\linear\glms_vec2_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49167) — Минимальный компонент вектора.
- [`math\linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49179)
- [`math\linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49193)
- [`math\linear\glms_vec2_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49207)
- [`math\linear\glms_vec2_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49220)
- [`math\linear\glms_vec2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49233)
- [`math\linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49246)
- [`math\linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49260)
- [`math\linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49274)
- [`math\linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49288)
- [`math\linear\glms_vec2_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49302)
- [`math\linear\glms_vec2_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49314)
- [`math\linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49326)
- [`math\linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49338)
- [`math\linear\glms_vec2_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49350)
- [`math\linear\glms_vec2_pack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49361)
- [`math\linear\glms_vec2_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49375)
- [`math\linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49388)
- [`math\linear\glms_vec2_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49401)
- [`math\linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49416)
- [`math\linear\glms_vec2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49429)
- [`math\linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49442)
- [`math\linear\glms_vec2_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49455)
- [`math\linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49467)
- [`math\linear\glms_vec2_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49479)
- [`math\linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49492)
- [`math\linear\glms_vec2_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49505)
- [`math\linear\glms_vec2_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49518)
- [`math\linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49531)
- [`math\linear\glms_vec2_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49545)
- [`math\linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49558)
- [`math\linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49572)
- [`math\linear\glms_vec2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49586)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
