# Векторы — 4

Векторы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_linmath.lm3) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\glms_vec3_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49633)
- [`math\linear\glms_vec3_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49646)
- [`math\linear\glms_vec3_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49660)
- [`math\linear\glms_vec3_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49673)
- [`math\linear\glms_vec3_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49687)
- [`math\linear\glms_vec3_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49700)
- [`math\linear\glms_vec3_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49712)
- [`math\linear\glms_vec3_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49725)
- [`math\linear\glms_vec3_cross`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49739)
- [`math\linear\glms_vec3_crossn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49752)
- [`math\linear\glms_vec3_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49765)
- [`math\linear\glms_vec3_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49778)
- [`math\linear\glms_vec3_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49791)
- [`math\linear\glms_vec3_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49804)
- [`math\linear\glms_vec3_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49817)
- [`math\linear\glms_vec3_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49830)
- [`math\linear\glms_vec3_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49843)
- [`math\linear\glms_vec3_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49855)
- [`math\linear\glms_vec3_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49868)
- [`math\linear\glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49881)
- [`math\linear\glms_vec3_faceforward`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49894)
- [`math\linear\glms_vec3_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49908)
- [`math\linear\glms_vec3_flipsign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49920)
- [`math\linear\glms_vec3_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49932)
- [`math\linear\glms_vec3_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49944)
- [`math\linear\glms_vec3_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49956)
- [`math\linear\glms_vec3_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49968)
- [`math\linear\glms_vec3_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49980)
- [`math\linear\glms_vec3_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L49992)
- [`math\linear\glms_vec3_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50004)
- [`math\linear\glms_vec3_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50018)
- [`math\linear\glms_vec3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50032)
- [`math\linear\glms_vec3_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50044)
- [`math\linear\glms_vec3_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50056)
- [`math\linear\glms_vec3_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50070)
- [`math\linear\glms_vec3_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50084)
- [`math\linear\glms_vec3_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50097)
- [`math\linear\glms_vec3_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50109)
- [`math\linear\glms_vec3_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50123)
- [`math\linear\glms_vec3_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50137)
- [`math\linear\glms_vec3_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50150)
- [`math\linear\glms_vec3_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50164)
- [`math\linear\glms_vec3_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50178)
- [`math\linear\glms_vec3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50191)
- [`math\linear\glms_vec3_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50204)
- [`math\linear\glms_vec3_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50218)
- [`math\linear\glms_vec3_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50232)
- [`math\linear\glms_vec3_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50246)
- [`math\linear\glms_vec3_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50260)
- [`math\linear\glms_vec3_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50272)
- [`math\linear\glms_vec3_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50284)
- [`math\linear\glms_vec3_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50296)
- [`math\linear\glms_vec3_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50308)
- [`math\linear\glms_vec3_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50320)
- [`math\linear\glms_vec3_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50332)
- [`math\linear\glms_vec3_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50343)
- [`math\linear\glms_vec3_pack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50355)
- [`math\linear\glms_vec3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50369)
- [`math\linear\glms_vec3_proj`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50382)
- [`math\linear\glms_vec3_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50395)
- [`math\linear\glms_vec3_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50408)
- [`math\linear\glms_vec3_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50423)
- [`math\linear\glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50437)
- [`math\linear\glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50450)
- [`math\linear\glms_vec3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50463)
- [`math\linear\glms_vec3_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50476)
- [`math\linear\glms_vec3_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50489)
- [`math\linear\glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50501)
- [`math\linear\glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50515)
- [`math\linear\glms_vec3_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50529)
- [`math\linear\glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50543)
- [`math\linear\glms_vec3_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50557)
- [`math\linear\glms_vec3_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50569)
- [`math\linear\glms_vec3_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50582)
- [`math\linear\glms_vec3_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50595)
- [`math\linear\glms_vec3_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50608)
- [`math\linear\glms_vec3_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50621)
- [`math\linear\glms_vec3_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50635)
- [`math\linear\glms_vec3_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50648)
- [`math\linear\glms_vec3_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50662)
- [`math\linear\glms_vec3_unpack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50675)
- [`math\linear\glms_vec3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50689)
- [`math\linear\vec3_add`](../../docs/core_catalog/bindings/base_linmath.lm3#L1177)
- [`math\linear\vec3_dup`](../../docs/core_catalog/bindings/base_linmath.lm3#L1191)
- [`math\linear\vec3_len`](../../docs/core_catalog/bindings/base_linmath.lm3#L1204)
- [`math\linear\vec3_max`](../../docs/core_catalog/bindings/base_linmath.lm3#L1216)
- [`math\linear\vec3_min`](../../docs/core_catalog/bindings/base_linmath.lm3#L1230)
- [`math\linear\vec3_mul_cross`](../../docs/core_catalog/bindings/base_linmath.lm3#L1244)
- [`math\linear\vec3_mul_inner`](../../docs/core_catalog/bindings/base_linmath.lm3#L1258)
- [`math\linear\vec3_norm`](../../docs/core_catalog/bindings/base_linmath.lm3#L1271)
- [`math\linear\vec3_reflect`](../../docs/core_catalog/bindings/base_linmath.lm3#L1284)
- [`math\linear\vec3_scale`](../../docs/core_catalog/bindings/base_linmath.lm3#L1298)
- [`math\linear\vec3_sub`](../../docs/core_catalog/bindings/base_linmath.lm3#L1312)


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

- [`math\linear\glms_vec4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50700) — Инициализировать `vec4` из `vec3`.
- [`math\linear\glms_vec4_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50713)
- [`math\linear\glms_vec4_abs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50725)
- [`math\linear\glms_vec4_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50737)
- [`math\linear\glms_vec4_addadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50750)
- [`math\linear\glms_vec4_adds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50764)
- [`math\linear\glms_vec4_addsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50777)
- [`math\linear\glms_vec4_broadcast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50791)
- [`math\linear\glms_vec4_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50803)
- [`math\linear\glms_vec4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50817)
- [`math\linear\glms_vec4_copy3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50829)
- [`math\linear\glms_vec4_cubic`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50841)
- [`math\linear\glms_vec4_distance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50853)
- [`math\linear\glms_vec4_distance2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50866)
- [`math\linear\glms_vec4_div`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50879)
- [`math\linear\glms_vec4_divs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50892)
- [`math\linear\glms_vec4_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50905)
- [`math\linear\glms_vec4_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50918)
- [`math\linear\glms_vec4_eq_all`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50931)
- [`math\linear\glms_vec4_eq_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50943)
- [`math\linear\glms_vec4_eqv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50956)
- [`math\linear\glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50969)
- [`math\linear\glms_vec4_fill`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50982)
- [`math\linear\glms_vec4_floor`](../../docs/core_catalog/bindings/extras_cglm.lm3#L50994)
- [`math\linear\glms_vec4_fract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51006)
- [`math\linear\glms_vec4_hadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51018)
- [`math\linear\glms_vec4_isinf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51030)
- [`math\linear\glms_vec4_isnan`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51042)
- [`math\linear\glms_vec4_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51054)
- [`math\linear\glms_vec4_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51066)
- [`math\linear\glms_vec4_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51080)
- [`math\linear\glms_vec4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51094)
- [`math\linear\glms_vec4_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51106)
- [`math\linear\glms_vec4_maxadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51118)
- [`math\linear\glms_vec4_maxsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51132)
- [`math\linear\glms_vec4_maxv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51146)
- [`math\linear\glms_vec4_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51159)
- [`math\linear\glms_vec4_minadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51171)
- [`math\linear\glms_vec4_minsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51185)
- [`math\linear\glms_vec4_minv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51199)
- [`math\linear\glms_vec4_mix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51212)
- [`math\linear\glms_vec4_mixc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51226)
- [`math\linear\glms_vec4_mods`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51240)
- [`math\linear\glms_vec4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51253)
- [`math\linear\glms_vec4_muladd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51266)
- [`math\linear\glms_vec4_muladds`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51280)
- [`math\linear\glms_vec4_mulsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51294)
- [`math\linear\glms_vec4_mulsubs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51308)
- [`math\linear\glms_vec4_negate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51322)
- [`math\linear\glms_vec4_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51334)
- [`math\linear\glms_vec4_norm2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51346)
- [`math\linear\glms_vec4_norm_inf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51358)
- [`math\linear\glms_vec4_norm_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51370)
- [`math\linear\glms_vec4_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51382)
- [`math\linear\glms_vec4_one`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51394)
- [`math\linear\glms_vec4_pack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51405)
- [`math\linear\glms_vec4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51419)
- [`math\linear\glms_vec4_reflect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51432)
- [`math\linear\glms_vec4_refract`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51445)
- [`math\linear\glms_vec4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51460)
- [`math\linear\glms_vec4_scale_as`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51473)
- [`math\linear\glms_vec4_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51486)
- [`math\linear\glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51498)
- [`math\linear\glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51512)
- [`math\linear\glms_vec4_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51526)
- [`math\linear\glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51540)
- [`math\linear\glms_vec4_sqrt`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51554)
- [`math\linear\glms_vec4_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51566)
- [`math\linear\glms_vec4_stepr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51579)
- [`math\linear\glms_vec4_steps`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51592)
- [`math\linear\glms_vec4_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51605)
- [`math\linear\glms_vec4_subadd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51618)
- [`math\linear\glms_vec4_subs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51632)
- [`math\linear\glms_vec4_subsub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51645)
- [`math\linear\glms_vec4_swizzle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51659)
- [`math\linear\glms_vec4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51672)
- [`math\linear\glms_vec4_unpack`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51684)
- [`math\linear\glms_vec4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51698)
- [`math\linear\vec4_add`](../../docs/core_catalog/bindings/base_linmath.lm3#L1326)
- [`math\linear\vec4_dup`](../../docs/core_catalog/bindings/base_linmath.lm3#L1340)
- [`math\linear\vec4_len`](../../docs/core_catalog/bindings/base_linmath.lm3#L1353)
- [`math\linear\vec4_max`](../../docs/core_catalog/bindings/base_linmath.lm3#L1365)
- [`math\linear\vec4_min`](../../docs/core_catalog/bindings/base_linmath.lm3#L1379)
- [`math\linear\vec4_mul_cross`](../../docs/core_catalog/bindings/base_linmath.lm3#L1393)
- [`math\linear\vec4_mul_inner`](../../docs/core_catalog/bindings/base_linmath.lm3#L1407)
- [`math\linear\vec4_norm`](../../docs/core_catalog/bindings/base_linmath.lm3#L1420)
- [`math\linear\vec4_reflect`](../../docs/core_catalog/bindings/base_linmath.lm3#L1433)
- [`math\linear\vec4_scale`](../../docs/core_catalog/bindings/base_linmath.lm3#L1447)
- [`math\linear\vec4_sub`](../../docs/core_catalog/bindings/base_linmath.lm3#L1461)


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные векторы `v2d`/`v3d` с компонентами Q16.16; в `mul_s` и `div_s` аргумент `b` — скаляр. |
| `dest` | Место для вектора результата. |
| `angle` | Угол поворота в радианах, также в Q16.16. |

- [`math\linear\v2d_add`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L996)
- [`math\linear\v2d_div_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1010)
- [`math\linear\v2d_dot`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1024)
- [`math\linear\v2d_mul_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1037)
- [`math\linear\v2d_norm`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1051)
- [`math\linear\v2d_normalize`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1063)
- [`math\linear\v2d_rotate`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1076)
- [`math\linear\v2d_sub`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1090)
- [`math\linear\v3d_add`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1104)
- [`math\linear\v3d_cross`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1118)
- [`math\linear\v3d_div_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1132)
- [`math\linear\v3d_dot`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1146)
- [`math\linear\v3d_mul_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1159)
- [`math\linear\v3d_norm`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1173)
- [`math\linear\v3d_normalize`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1185)
- [`math\linear\v3d_sub`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L1198)

<a id="example-capi_0200870c1a405c7c"></a>
#### Пример: `math\linear\v2d_dot`

Скалярное произведение векторов (1,2) и (3,4) даёт 11 в формате Q16.16.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libfixmatrix\capi_0200870c1a405c7c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | Живой `v2d` с `x = 65536` и `y = 131072` в сырых единицах `fix16_t`. |
| `arg_b` | Живой `v2d` с `x = 196608` и `y = 262144` в сырых единицах `fix16_t`. |

Условия примера:

- Оба вектора заимствуются и остаются неизменными после `v2d_dot`.

В проверке примера ожидается: `720896`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx#L74)


<a id="family-v2"></a>
### Векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Двухкомпонентные векторы `float`; скалярные произведения и нормы возвращают число. |
| `r` | Двухкомпонентный вектор для результата. |
| `s` | Скалярный множитель для масштабирования. |
| `src` | Исходные два компонента при копировании. |

- [`math\linear\vec2_add`](../../docs/core_catalog/bindings/base_linmath.lm3#L1056)
- [`math\linear\vec2_dup`](../../docs/core_catalog/bindings/base_linmath.lm3#L1070)
- [`math\linear\vec2_len`](../../docs/core_catalog/bindings/base_linmath.lm3#L1083)
- [`math\linear\vec2_max`](../../docs/core_catalog/bindings/base_linmath.lm3#L1095)
- [`math\linear\vec2_min`](../../docs/core_catalog/bindings/base_linmath.lm3#L1109)
- [`math\linear\vec2_mul_inner`](../../docs/core_catalog/bindings/base_linmath.lm3#L1123)
- [`math\linear\vec2_norm`](../../docs/core_catalog/bindings/base_linmath.lm3#L1136)
- [`math\linear\vec2_scale`](../../docs/core_catalog/bindings/base_linmath.lm3#L1149)
- [`math\linear\vec2_sub`](../../docs/core_catalog/bindings/base_linmath.lm3#L1163)

<a id="example-capi_5c0df10b87cda4a9"></a>
#### Пример: `math\linear\vec2_len`

Вычисление евклидовой длины вектора (3,4).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_linmath\capi_5c0df10b87cda4a9(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `v` | Доступный для чтения нативный объект `vec2` ровно из двух элементов `float`: `[3.0, 4.0]`. |

В проверке примера ожидается: `5.0`.

[Пример на LMX](../../docs/core_catalog/bindings/base_linmath.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/base_linmath.help.lmx#L60)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
