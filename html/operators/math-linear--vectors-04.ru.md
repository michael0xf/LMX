# Векторы — 4

Векторы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L40889) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L39944) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-vectors"></a>
## Векторы

Компоненты векторов, арифметика, нормы, направления и произведения.


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest`, `r` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `dst`, `len`, `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L14748)
- [`math\linear\glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L15802)
- [`math\linear\glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L10021)
- [`math\linear\glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L15807)
- [`math\linear\glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L14753)
- [`math\linear\glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L8679)
- [`math\linear\glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L14758)
- [`math\linear\glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L10848)
- [`math\linear\glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L14763)
- [`math\linear\glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L14768)
- [`math\linear\glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14773)
- [`math\linear\glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14778)
- [`math\linear\glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L14783)
- [`math\linear\glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L10026)
- [`math\linear\glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14788)
- [`math\linear\glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L10760)
- [`math\linear\glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20163)
- [`math\linear\glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10765)
- [`math\linear\glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14793)
- [`math\linear\glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14798)
- [`math\linear\glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L18756)
- [`math\linear\glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L8684)
- [`math\linear\glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L20168)
- [`math\linear\glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L20173)
- [`math\linear\glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L20178)
- [`math\linear\glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L20183)
- [`math\linear\glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L20188)
- [`math\linear\glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L20193)
- [`math\linear\glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20198)
- [`math\linear\glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L12805)
- [`math\linear\glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12810)
- [`math\linear\glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L21161)
- [`math\linear\glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L20203)
- [`math\linear\glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15812)
- [`math\linear\glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15817)
- [`math\linear\glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L14803)
- [`math\linear\glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L20208)
- [`math\linear\glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L15822)
- [`math\linear\glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L15827)
- [`math\linear\glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L14808)
- [`math\linear\glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L12815)
- [`math\linear\glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L12820)
- [`math\linear\glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L10659)
- [`math\linear\glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L14813)
- [`math\linear\glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L15832)
- [`math\linear\glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L10977)
- [`math\linear\glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15837)
- [`math\linear\glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L10982)
- [`math\linear\glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L20213)
- [`math\linear\glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L20218)
- [`math\linear\glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L20223)
- [`math\linear\glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L20228)
- [`math\linear\glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L20233)
- [`math\linear\glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L20238)
- [`math\linear\glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L13947)
- [`math\linear\glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L20243)
- [`math\linear\glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L9680)
- [`math\linear\glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L13185)
- [`math\linear\glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L14818)
- [`math\linear\glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L20997)
- [`math\linear\glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L12757)
- [`math\linear\glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L11340)
- [`math\linear\glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L18244)
- [`math\linear\glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18249)
- [`math\linear\glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L10664)
- [`math\linear\glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L10669)
- [`math\linear\glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L20248)
- [`math\linear\glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L12825)
- [`math\linear\glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L12830)
- [`math\linear\glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L17024)
- [`math\linear\glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L9092)
- [`math\linear\glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20253)
- [`math\linear\glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L17073)
- [`math\linear\glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L10047)
- [`math\linear\glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L9331)
- [`math\linear\glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L14823)
- [`math\linear\glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L15842)
- [`math\linear\glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L10031)
- [`math\linear\glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L15847)
- [`math\linear\glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L11567)
- [`math\linear\glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L9685)
- [`math\linear\glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L13952)
- [`math\linear\linmath\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L41280)
- [`math\linear\vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L41376)
- [`math\linear\vec3_len`](../../docs/core_catalog/bindings/math.lm2#L41434)
- [`math\linear\linmath\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L41285)
- [`math\linear\linmath\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L41290)
- [`math\linear\vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L41295)
- [`math\linear\vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L41197)
- [`math\linear\linmath\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L41397)
- [`math\linear\linmath\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L41414)
- [`math\linear\linmath\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L41029)
- [`math\linear\linmath\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L41300)


<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest`, `r` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `dst`, `len`, `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L10622) — Инициализировать `vec4` из `vec3`.
- [`math\linear\glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L16954)
- [`math\linear\glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20258)
- [`math\linear\glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L14828)
- [`math\linear\glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L15852)
- [`math\linear\glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L10674)
- [`math\linear\glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L15857)
- [`math\linear\glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L8689)
- [`math\linear\glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L10853)
- [`math\linear\glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L20263)
- [`math\linear\glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L20268)
- [`math\linear\glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L8447)
- [`math\linear\glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14833)
- [`math\linear\glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14838)
- [`math\linear\glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L14843)
- [`math\linear\glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L10679)
- [`math\linear\glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L14848)
- [`math\linear\glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L10770)
- [`math\linear\glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20273)
- [`math\linear\glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10775)
- [`math\linear\glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L14853)
- [`math\linear\glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14858)
- [`math\linear\glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L8694)
- [`math\linear\glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L20278)
- [`math\linear\glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L20283)
- [`math\linear\glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L20288)
- [`math\linear\glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L20293)
- [`math\linear\glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L20298)
- [`math\linear\glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20303)
- [`math\linear\glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L12835)
- [`math\linear\glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12840)
- [`math\linear\glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L21166)
- [`math\linear\glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L20308)
- [`math\linear\glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15862)
- [`math\linear\glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15867)
- [`math\linear\glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L14863)
- [`math\linear\glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L20313)
- [`math\linear\glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L15872)
- [`math\linear\glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L15877)
- [`math\linear\glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L14868)
- [`math\linear\glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L12845)
- [`math\linear\glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L12850)
- [`math\linear\glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L10684)
- [`math\linear\glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L14873)
- [`math\linear\glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L15882)
- [`math\linear\glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L10987)
- [`math\linear\glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15887)
- [`math\linear\glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L10992)
- [`math\linear\glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L20318)
- [`math\linear\glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L20323)
- [`math\linear\glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L20328)
- [`math\linear\glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L20333)
- [`math\linear\glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L20338)
- [`math\linear\glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L20343)
- [`math\linear\glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L13957)
- [`math\linear\glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L9690)
- [`math\linear\glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L13190)
- [`math\linear\glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L21002)
- [`math\linear\glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L12762)
- [`math\linear\glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L10689)
- [`math\linear\glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L10694)
- [`math\linear\glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L20348)
- [`math\linear\glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L12855)
- [`math\linear\glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L12860)
- [`math\linear\glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L17029)
- [`math\linear\glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L9097)
- [`math\linear\glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20353)
- [`math\linear\glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L17078)
- [`math\linear\glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L10052)
- [`math\linear\glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L9336)
- [`math\linear\glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L14878)
- [`math\linear\glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L15892)
- [`math\linear\glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L10699)
- [`math\linear\glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L15897)
- [`math\linear\glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L11572)
- [`math\linear\glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L20358)
- [`math\linear\glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L9695)
- [`math\linear\glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L13962)
- [`math\linear\linmath\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L41305)
- [`math\linear\vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L41381)
- [`math\linear\vec4_len`](../../docs/core_catalog/bindings/math.lm2#L41439)
- [`math\linear\linmath\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L41310)
- [`math\linear\linmath\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L41315)
- [`math\linear\vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L41320)
- [`math\linear\vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L41202)
- [`math\linear\linmath\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L41402)
- [`math\linear\linmath\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L41419)
- [`math\linear\linmath\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L41034)
- [`math\linear\linmath\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L41325)


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные векторы `v2d`/`v3d` с компонентами Q16.16; в `mul_s` и `div_s` аргумент `b` — скаляр. |
| `dest` | Место для вектора результата. |
| `angle` | Угол поворота в радианах, также в Q16.16. |

- [`math\linear\v2d_add`](../../docs/core_catalog/bindings/math.lm2#L40226)
- [`math\linear\v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L40023)
- [`math\linear\v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L40178)
- [`math\linear\v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L40028)
- [`math\linear\v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L40162)
- [`math\linear\v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L40194)
- [`math\linear\v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L40011)
- [`math\linear\v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L40231)
- [`math\linear\v3d_add`](../../docs/core_catalog/bindings/math.lm2#L40236)
- [`math\linear\v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L40241)
- [`math\linear\v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L40033)
- [`math\linear\v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L40183)
- [`math\linear\v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L40038)
- [`math\linear\v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L40167)
- [`math\linear\v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L40199)
- [`math\linear\v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L40246)

<a id="example-capi_0200870c1a405c7c"></a>
#### Пример: `math\linear\v2d_dot`

Скалярное произведение векторов (1,2) и (3,4) даёт 11 в формате Q16.16.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: math\linear\libfixmatrix\prepared\v2d_dot(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | Живой `v2d` с `x = 65536` и `y = 131072` в сырых единицах `fix16_t`. |
| `arg_b` | Живой `v2d` с `x = 196608` и `y = 262144` в сырых единицах `fix16_t`. |

Условия примера:

- Оба вектора заимствуются и остаются неизменными после `v2d_dot`.

В проверке примера ожидается: `720896`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx#L75)


<a id="family-v2"></a>
### Векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Двухкомпонентные векторы `float`; скалярные произведения и нормы возвращают число. |
| `r` | Двухкомпонентный вектор для результата. |
| `s` | Скалярный множитель для масштабирования. |
| `src` | Исходные два компонента при копировании. |

- [`math\linear\linmath\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L41260)
- [`math\linear\vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L41371)
- [`math\linear\vec2_len`](../../docs/core_catalog/bindings/math.lm2#L41429)
- [`math\linear\linmath\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L41265)
- [`math\linear\linmath\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L41270)
- [`math\linear\vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L41192)
- [`math\linear\linmath\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L41392)
- [`math\linear\linmath\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L41024)
- [`math\linear\linmath\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L41275)

<a id="example-capi_5c0df10b87cda4a9"></a>
#### Пример: `math\linear\vec2_len`

Вычисление евклидовой длины вектора (3,4).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: math\linear\linmath\prepared\vec2_len(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `v` | Доступный для чтения нативный объект `vec2` ровно из двух элементов `float`: `[3.0, 4.0]`. |

В проверке примера ожидается: `5.0`.

[Пример на LMX](../../docs/core_catalog/bindings/base_linmath.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/base_linmath.help.lmx#L61)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
