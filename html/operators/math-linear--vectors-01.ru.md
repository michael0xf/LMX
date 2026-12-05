# Векторы — 1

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
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\cross`](../../docs/core_catalog/bindings/math.lm2#L47807)
- [`math\linear\dot`](../../docs/core_catalog/bindings/math.lm2#L47813)
- [`math\linear\normalize`](../../docs/core_catalog/bindings/math.lm2#L49677) — Нормализовать `vec3` на месте.
- [`math\linear\normalize_to`](../../docs/core_catalog/bindings/math.lm2#L49678) — Нормализовать `vec3` и записать результат в `dest`.
- [`math\linear\perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L49712)
- [`math\linear\vec3`](../../docs/core_catalog/bindings/math.lm2#L50024) — Инициализировать `vec3` из `vec4`.
- [`math\linear\vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L50025) — Вычислить абсолютное значение каждого компонента вектора.
- [`math\linear\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L50026) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L50027) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L50028) — Прибавить скаляр к вектору: `d = v + s`.
- [`math\linear\vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L50029) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L50030) — Вычислить угол между двумя векторами.
- [`math\linear\vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L50031) — Преобразовать `vec3` в тип Apple SIMD `simd_float3`.
- [`math\linear\vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L50032) — Заполнить вектор указанным значением.
- [`math\linear\vec3_center`](../../docs/core_catalog/bindings/math.lm2#L50033) — Найти середину между двумя векторами.
- [`math\linear\vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L50034) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L50035) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L50036) — Вычислить векторное произведение в правой системе координат.
- [`math\linear\vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L50037) — Вычислить векторное произведение в правой системе координат и нормализовать результат.
- [`math\linear\vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L50038) — Расстояние между двумя векторами.
- [`math\linear\vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L50039) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\vec3_div`](../../docs/core_catalog/bindings/math.lm2#L50040) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L50041) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L50042)
- [`math\linear\vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L50044) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L50045) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L50046) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.
- [`math\linear\vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L50047) — Проверить точное равенство двух векторов.
- [`math\linear\vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L50048) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L50049) — Получить вектор, направленный так же, как другой вектор.
- [`math\linear\vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L50050) — Заполнить вектор указанным значением.
- [`math\linear\vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L50051) — Округлить каждый компонент вектора вниз.
- [`math\linear\vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L50052) — Получить дробную часть каждого компонента вектора.
- [`math\linear\vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L50053) — Свести вектор суммированием компонентов.
- [`math\linear\vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L50054) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L50055) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L50056) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L50058) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L50059) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\vec3_make`](../../docs/core_catalog/bindings/math.lm2#L50060) — Создать трёхмерный вектор из данных по указателю.
- [`math\linear\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L50061) — Максимальный компонент вектора.
- [`math\linear\vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L50062) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L50063) — Вычесть покомпонентный максимум двух векторов из `result`/`dest`.
- [`math\linear\vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L50064) — Покомпонентные максимумы векторов.
- [`math\linear\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L50065) — Минимальный компонент вектора.
- [`math\linear\vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L50066) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L50067) — Вычесть покомпонентный минимум двух векторов из `result`/`dest`.
- [`math\linear\vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L50068) — Покомпонентные минимумы векторов.
- [`math\linear\vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L50069) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L50070) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L50071) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L50072) — Покомпонентно перемножить два вектора.
- [`math\linear\vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L50075) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L50076) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L50077) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L50078) — Умножить вектор на скаляр и вычесть результат из `dest`.
- [`math\linear\vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L50079)
- [`math\linear\vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L50080) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L50081) — Евклидова длина вектора, или L2-норма.
- [`math\linear\vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L50082) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L50083) — Вычислить бесконечную, или максимальную, норму `vec3`.
- [`math\linear\vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L50084) — Вычислить L1-норму вектора `vec3` — манхэттенскую норму.
- [`math\linear\vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L50085) — Нормализовать `vec3` на месте.
- [`math\linear\vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L50086) — Нормализовать `vec3` и записать результат в `dest`.
- [`math\linear\vec3_one`](../../docs/core_catalog/bindings/math.lm2#L50087)
- [`math\linear\vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L50088) — Получить возможный ортогональный вектор.
- [`math\linear\vec3_print`](../../docs/core_catalog/bindings/math.lm2#L50089)
- [`math\linear\vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L50090) — Спроецировать вектор a на вектор b.
- [`math\linear\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L50091) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L50092) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L50093) — Повернуть `vec3` вокруг оси на заданный угол по формуле Родрига.
- [`math\linear\vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L50094) — Применить матрицу вращения к вектору.
- [`math\linear\vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L50095) — Применить матрицу вращения к вектору.
- [`math\linear\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L50096) — Масштабировать вектор `vec3` скаляром: `result = v * s`.
- [`math\linear\vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L50097) — Задать длину вектора `vec3`: `result = unit(v) * s`.
- [`math\linear\vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L50098) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L50099) — Выполнить плавную интерполяцию Эрмита между двумя векторами.
- [`math\linear\vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L50100) — Выполнить плавную интерполяцию Эрмита между двумя векторами с ограничением параметра.
- [`math\linear\vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L50101) — Пороговая функция с плавным переходом.
- [`math\linear\vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L50102) — Одномерная пороговая функция с плавным переходом.
- [`math\linear\vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L50103) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\vec3_step`](../../docs/core_catalog/bindings/math.lm2#L50104)
- [`math\linear\vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L50105) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L50106) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L50107) — Вычесть вектор b из вектора a и записать результат в `dest`.
- [`math\linear\vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L50108) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L50109) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - s`.
- [`math\linear\vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L50110) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L50111)
- [`math\linear\vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L50112)
- [`math\linear\vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L50113)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\ivec2`](../../docs/core_catalog/bindings/math.lm2#L49382) — Инициализировать `ivec2` из `vec3` или `vec4`.
- [`math\linear\ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L49383) — Вычислить абсолютное значение `v`.
- [`math\linear\ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L49384) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L49385) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L49386) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L49387) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L49388) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L49389) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L49390) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L49391) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L49392)
- [`math\linear\ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L49393) — Расстояние между двумя векторами.
- [`math\linear\ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L49394) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L49395) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L49396) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L49397)
- [`math\linear\ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L49398) — Проверить равенство компонентов вектора заданному значению.
- [`math\linear\ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L49399) — Проверить равенство двух векторов.
- [`math\linear\ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L49400) — Заполнить вектор указанным значением.
- [`math\linear\ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49401) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49402) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L49403) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L49404) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L49405) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L49406) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L49407) — Покомпонентно вычислить остатки деления одного вектора на другой: `d = a % b`.
- [`math\linear\ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L49408) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L49409) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L49410) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49411) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49412) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L49413) — Установить все компоненты `v` в 1.
- [`math\linear\ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L49414)
- [`math\linear\ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L49415) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L49416) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L49417) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L49418) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L49419) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L49420) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L49421) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L49422) — Установить все компоненты `v` в 0.


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\ivec3`](../../docs/core_catalog/bindings/math.lm2#L49423) — Инициализировать `ivec3` из `ivec4`.
- [`math\linear\ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L49424) — Вычислить абсолютное значение `v`.
- [`math\linear\ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L49425) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L49426) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L49427) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L49428) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L49429) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L49430) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L49431) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L49432) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L49433) — Расстояние между двумя векторами.
- [`math\linear\ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L49434) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L49435) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L49436) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L49437)
- [`math\linear\ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L49438) — Проверить равенство компонентов вектора заданному значению.
- [`math\linear\ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L49439) — Проверить равенство двух векторов.
- [`math\linear\ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L49440) — Заполнить вектор указанным значением.
- [`math\linear\ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49441) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49442) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L49443) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L49444) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L49445) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L49446) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L49447) — Вычислить поэлементный остаток от деления векторов `ivec3`: `dest = a % b`.
- [`math\linear\ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L49448) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L49449) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L49450) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49451) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49452) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L49453) — Евклидова длина вектора, или L2-норма.
- [`math\linear\ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L49454) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L49455) — Установить все компоненты `v` в 1.
- [`math\linear\ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L49456)
- [`math\linear\ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L49457) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L49458) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L49459) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L49460) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L49461) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L49462) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L49463) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L49464) — Установить все компоненты `v` в 0.


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\ivec4`](../../docs/core_catalog/bindings/math.lm2#L49465) — Инициализировать `ivec4` из `ivec3`.
- [`math\linear\ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L49466) — Вычислить абсолютное значение `v`.
- [`math\linear\ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L49467) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L49468) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L49469) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L49470) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L49471) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L49472) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L49473) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L49474) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L49475) — Расстояние между двумя векторами.
- [`math\linear\ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L49476) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49477) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49478) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L49479) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L49480) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L49481) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L49482) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L49483) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L49484) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L49485) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49486) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49487) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L49488) — Установить все компоненты `v` в 1.
- [`math\linear\ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L49489)
- [`math\linear\ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L49490) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L49491) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L49492) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L49493) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L49494) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L49495) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L49496) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L49497) — Установить все компоненты `v` в 0.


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

- [`math\linear\perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L49711)
- [`math\linear\vec2`](../../docs/core_catalog/bindings/math.lm2#L49951) — Инициализировать `vec2` из другого вектора.
- [`math\linear\vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L49952) — Вычислить абсолютное значение `v`.
- [`math\linear\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L49953) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L49954) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L49955) — Прибавить скаляр к вектору: `d = v + s`.
- [`math\linear\vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L49956) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\vec2_center`](../../docs/core_catalog/bindings/math.lm2#L49957) — Найти середину между двумя векторами.
- [`math\linear\vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L49958) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L49959) — Получить комплексно-сопряжённое значение вектора, рассматривая его как комплексное число.
- [`math\linear\vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L49960) — Разделить векторы как комплексные числа.
- [`math\linear\vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L49961) — Перемножить векторы как комплексные числа.
- [`math\linear\vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L49962) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L49963)
- [`math\linear\vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L49964) — Расстояние между двумя векторами.
- [`math\linear\vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L49965) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\vec2_div`](../../docs/core_catalog/bindings/math.lm2#L49966) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L49967) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L49968)
- [`math\linear\vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L49970) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L49971) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L49972) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.
- [`math\linear\vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L49973) — Проверить точное равенство двух векторов.
- [`math\linear\vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L49974) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L49975) — Заполнить вектор указанным значением.
- [`math\linear\vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L49976) — Округлить каждый компонент вектора вниз.
- [`math\linear\vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L49977) — Получить дробную часть каждого компонента вектора.
- [`math\linear\vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L49978) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L49979) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L49980) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L49982) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec2_make`](../../docs/core_catalog/bindings/math.lm2#L49983) — Создать двумерный вектор из данных по указателю.
- [`math\linear\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L49984) — Максимальный компонент вектора.
- [`math\linear\vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L49985) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L49986) — Вычесть покомпонентный максимум двух векторов из `result`/`dest`.
- [`math\linear\vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L49987) — Покомпонентные максимумы векторов.
- [`math\linear\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L49988) — Минимальный компонент вектора.
- [`math\linear\vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L49989) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L49990) — Вычесть покомпонентный минимум двух векторов из `result`/`dest`.
- [`math\linear\vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L49991) — Покомпонентные минимумы векторов.
- [`math\linear\vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L49992) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L49993) — Покомпонентно перемножить два вектора.
- [`math\linear\vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L49995) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L49996) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L49997) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L49998) — Умножить вектор на скаляр и вычесть результат из `sum`.
- [`math\linear\vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L49999)
- [`math\linear\vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L50000) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L50001) — Вычислить длину вектора `vec2`.
- [`math\linear\vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L50002) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L50003) — Нормализовать вектор на месте.
- [`math\linear\vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L50004) — Нормализовать вектор и записать результат в `dest`.
- [`math\linear\vec2_one`](../../docs/core_catalog/bindings/math.lm2#L50005)
- [`math\linear\vec2_print`](../../docs/core_catalog/bindings/math.lm2#L50006)
- [`math\linear\vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L50007) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L50008) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L50009) — Повернуть `vec2` вокруг начала координат на заданный угол против часовой стрелки.
- [`math\linear\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L50010) — Масштабировать вектор скаляром: `result = v * s`.
- [`math\linear\vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L50011) — Задать длину вектора: `result = unit(v) * s`.
- [`math\linear\vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L50012) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L50013) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\vec2_step`](../../docs/core_catalog/bindings/math.lm2#L50014)
- [`math\linear\vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L50015) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L50016) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L50017) — Вычесть вектор b из вектора a и записать результат в `dest`.
- [`math\linear\vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L50018) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L50019) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - s`.
- [`math\linear\vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L50020) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L50021)
- [`math\linear\vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L50022)
- [`math\linear\vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L50023)


<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L49713)
- [`math\linear\plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L49795)
- [`math\linear\vec4`](../../docs/core_catalog/bindings/math.lm2#L50114) — Инициализировать `vec4` из `vec3`.
- [`math\linear\vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L50115) — Вычислить абсолютное значение каждого компонента вектора.
- [`math\linear\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L50116) — Прибавить вектор `b` к `a` и сохранить в `dest`.
- [`math\linear\vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L50117) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L50118) — Прибавить скаляр к вектору: `d = v + vec(s)`.
- [`math\linear\vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L50119) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L50120) — Преобразовать `vec4` в тип Apple SIMD `simd_float4`.
- [`math\linear\vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L50121) — Заполнить вектор указанным значением.
- [`math\linear\vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L50122) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L50123) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L50124) — Скопировать первые три компонента `a` в `dest`.
- [`math\linear\vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L50125) — Заполнить `vec4` значениями `[S^3, S^2, S, 1]`.
- [`math\linear\vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L50126) — Расстояние между двумя векторами.
- [`math\linear\vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L50127) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\vec4_div`](../../docs/core_catalog/bindings/math.lm2#L50128) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L50129) — Разделить вектор `vec4` на скаляр: `d = v / s`.
- [`math\linear\vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L50130)
- [`math\linear\vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L50132) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L50133) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L50134) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
