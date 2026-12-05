# Векторы — 4

Векторы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L46539) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L45488) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L49217)
- [`math\linear\glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L49218)
- [`math\linear\glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L49219)
- [`math\linear\glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L49220)
- [`math\linear\glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L49221)
- [`math\linear\glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L49222)
- [`math\linear\glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L49223)
- [`math\linear\glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L49224)
- [`math\linear\glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L49225)
- [`math\linear\glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L49226)
- [`math\linear\glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L49227)
- [`math\linear\glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L49228)
- [`math\linear\glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L49229)
- [`math\linear\glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L49230)
- [`math\linear\glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L49231)
- [`math\linear\glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L49232)
- [`math\linear\glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L49233)
- [`math\linear\glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L49234)
- [`math\linear\glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L49235)
- [`math\linear\glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L49236)
- [`math\linear\glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L49237)
- [`math\linear\glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L49238)
- [`math\linear\glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L49239)
- [`math\linear\glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L49240)
- [`math\linear\glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L49241)
- [`math\linear\glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L49242)
- [`math\linear\glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L49243)
- [`math\linear\glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L49244)
- [`math\linear\glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L49245)
- [`math\linear\glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L49246)
- [`math\linear\glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L49247)
- [`math\linear\glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L49248)
- [`math\linear\glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L49249)
- [`math\linear\glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49250)
- [`math\linear\glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49251)
- [`math\linear\glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L49252)
- [`math\linear\glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L49253)
- [`math\linear\glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L49254)
- [`math\linear\glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L49255)
- [`math\linear\glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L49256)
- [`math\linear\glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L49257)
- [`math\linear\glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L49258)
- [`math\linear\glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L49259)
- [`math\linear\glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L49260)
- [`math\linear\glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L49261)
- [`math\linear\glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L49262)
- [`math\linear\glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49263)
- [`math\linear\glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49264)
- [`math\linear\glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L49265)
- [`math\linear\glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L49266)
- [`math\linear\glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L49267)
- [`math\linear\glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L49268)
- [`math\linear\glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L49269)
- [`math\linear\glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L49270)
- [`math\linear\glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L49271)
- [`math\linear\glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L49272)
- [`math\linear\glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L49273)
- [`math\linear\glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L49274)
- [`math\linear\glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L49275)
- [`math\linear\glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L49276)
- [`math\linear\glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L49277)
- [`math\linear\glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L49278)
- [`math\linear\glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L49279)
- [`math\linear\glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L49280)
- [`math\linear\glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L49281)
- [`math\linear\glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L49282)
- [`math\linear\glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L49283)
- [`math\linear\glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L49284)
- [`math\linear\glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L49285)
- [`math\linear\glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L49286)
- [`math\linear\glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L49287)
- [`math\linear\glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L49288)
- [`math\linear\glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L49289)
- [`math\linear\glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L49290)
- [`math\linear\glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L49291)
- [`math\linear\glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L49292)
- [`math\linear\glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L49293)
- [`math\linear\glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L49294)
- [`math\linear\glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L49295)
- [`math\linear\glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L49296)
- [`math\linear\glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L49297)
- [`math\linear\glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L49298)
- [`math\linear\linmath\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L47749)
- [`math\linear\vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L50043)
- [`math\linear\vec3_len`](../../docs/core_catalog/bindings/math.lm2#L50057)
- [`math\linear\linmath\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L47752)
- [`math\linear\linmath\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L47753)
- [`math\linear\vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L50073)
- [`math\linear\vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L50074)
- [`math\linear\linmath\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L47756)
- [`math\linear\linmath\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L47757)
- [`math\linear\linmath\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L47758)
- [`math\linear\linmath\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L47759)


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

- [`math\linear\glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L49299) — Инициализировать `vec4` из `vec3`.
- [`math\linear\glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L49300)
- [`math\linear\glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L49301)
- [`math\linear\glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L49302)
- [`math\linear\glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L49303)
- [`math\linear\glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L49304)
- [`math\linear\glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L49305)
- [`math\linear\glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L49306)
- [`math\linear\glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L49307)
- [`math\linear\glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L49308)
- [`math\linear\glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L49309)
- [`math\linear\glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L49310)
- [`math\linear\glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L49311)
- [`math\linear\glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L49312)
- [`math\linear\glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L49313)
- [`math\linear\glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L49314)
- [`math\linear\glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L49315)
- [`math\linear\glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L49316)
- [`math\linear\glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L49317)
- [`math\linear\glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L49318)
- [`math\linear\glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L49319)
- [`math\linear\glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L49320)
- [`math\linear\glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L49321)
- [`math\linear\glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L49322)
- [`math\linear\glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L49323)
- [`math\linear\glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L49324)
- [`math\linear\glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L49325)
- [`math\linear\glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L49326)
- [`math\linear\glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L49327)
- [`math\linear\glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L49328)
- [`math\linear\glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L49329)
- [`math\linear\glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L49330)
- [`math\linear\glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L49331)
- [`math\linear\glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49332)
- [`math\linear\glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49333)
- [`math\linear\glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L49334)
- [`math\linear\glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L49335)
- [`math\linear\glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L49336)
- [`math\linear\glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L49337)
- [`math\linear\glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L49338)
- [`math\linear\glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L49339)
- [`math\linear\glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L49340)
- [`math\linear\glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L49341)
- [`math\linear\glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L49342)
- [`math\linear\glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L49343)
- [`math\linear\glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L49344)
- [`math\linear\glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49345)
- [`math\linear\glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49346)
- [`math\linear\glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L49347)
- [`math\linear\glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L49348)
- [`math\linear\glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L49349)
- [`math\linear\glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L49350)
- [`math\linear\glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L49351)
- [`math\linear\glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L49352)
- [`math\linear\glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L49353)
- [`math\linear\glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L49354)
- [`math\linear\glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L49355)
- [`math\linear\glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L49356)
- [`math\linear\glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L49357)
- [`math\linear\glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L49358)
- [`math\linear\glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L49359)
- [`math\linear\glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L49360)
- [`math\linear\glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L49361)
- [`math\linear\glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L49362)
- [`math\linear\glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L49363)
- [`math\linear\glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L49364)
- [`math\linear\glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L49365)
- [`math\linear\glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L49366)
- [`math\linear\glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L49367)
- [`math\linear\glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L49368)
- [`math\linear\glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L49369)
- [`math\linear\glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L49370)
- [`math\linear\glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L49371)
- [`math\linear\glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L49372)
- [`math\linear\glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L49373)
- [`math\linear\glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L49374)
- [`math\linear\glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L49375)
- [`math\linear\glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L49376)
- [`math\linear\linmath\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L47760)
- [`math\linear\vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L50131)
- [`math\linear\vec4_len`](../../docs/core_catalog/bindings/math.lm2#L50144)
- [`math\linear\linmath\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L47763)
- [`math\linear\linmath\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L47764)
- [`math\linear\vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L50160)
- [`math\linear\vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L50161)
- [`math\linear\linmath\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L47767)
- [`math\linear\linmath\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L47768)
- [`math\linear\linmath\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L47769)
- [`math\linear\linmath\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L47770)


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные векторы `v2d`/`v3d` с компонентами Q16.16; в `mul_s` и `div_s` аргумент `b` — скаляр. |
| `dest` | Место для вектора результата. |
| `angle` | Угол поворота в радианах, также в Q16.16. |

- [`math\linear\v2d_add`](../../docs/core_catalog/bindings/math.lm2#L49935)
- [`math\linear\v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L49936)
- [`math\linear\v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L49937)
- [`math\linear\v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L49938)
- [`math\linear\v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L49939)
- [`math\linear\v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L49940)
- [`math\linear\v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L49941)
- [`math\linear\v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L49942)
- [`math\linear\v3d_add`](../../docs/core_catalog/bindings/math.lm2#L49943)
- [`math\linear\v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L49944)
- [`math\linear\v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L49945)
- [`math\linear\v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L49946)
- [`math\linear\v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L49947)
- [`math\linear\v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L49948)
- [`math\linear\v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L49949)
- [`math\linear\v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L49950)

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

- [`math\linear\linmath\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L47740)
- [`math\linear\vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L49969)
- [`math\linear\vec2_len`](../../docs/core_catalog/bindings/math.lm2#L49981)
- [`math\linear\linmath\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L47743)
- [`math\linear\linmath\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L47744)
- [`math\linear\vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L49994)
- [`math\linear\linmath\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L47746)
- [`math\linear\linmath\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L47747)
- [`math\linear\linmath\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L47748)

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
