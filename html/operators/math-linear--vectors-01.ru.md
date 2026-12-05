# Векторы — 1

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
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\cross`](../../docs/core_catalog/bindings/math.lm2#L15045)
- [`math\linear\dot`](../../docs/core_catalog/bindings/math.lm2#L14363)
- [`math\linear\normalize`](../../docs/core_catalog/bindings/math.lm2#L20403) — Нормализовать `vec3` на месте.
- [`math\linear\normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20825) — Нормализовать `vec3` и записать результат в `dest`.
- [`math\linear\perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L18912)
- [`math\linear\vec3`](../../docs/core_catalog/bindings/math.lm2#L20669) — Инициализировать `vec3` из `vec4`.
- [`math\linear\vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20865) — Вычислить абсолютное значение каждого компонента вектора.
- [`math\linear\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L16247) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L16252) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L11489) — Прибавить скаляр к вектору: `d = v + s`.
- [`math\linear\vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L16257) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L14973) — Вычислить угол между двумя векторами.
- [`math\linear\vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L20463) — Преобразовать `vec3` в тип Apple SIMD `simd_float3`.
- [`math\linear\vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9373) — Заполнить вектор указанным значением.
- [`math\linear\vec3_center`](../../docs/core_catalog/bindings/math.lm2#L16262) — Найти середину между двумя векторами.
- [`math\linear\vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L10858) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L16493) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L16267) — Вычислить векторное произведение в правой системе координат.
- [`math\linear\vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L16272) — Вычислить векторное произведение в правой системе координат и нормализовать результат.
- [`math\linear\vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14978) — Расстояние между двумя векторами.
- [`math\linear\vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14983) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\vec3_div`](../../docs/core_catalog/bindings/math.lm2#L16277) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L11494) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14988)
- [`math\linear\vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L10795) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20468) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10800) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.
- [`math\linear\vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14993) — Проверить точное равенство двух векторов.
- [`math\linear\vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14998) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L18774) — Получить вектор, направленный так же, как другой вектор.
- [`math\linear\vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10805) — Заполнить вектор указанным значением.
- [`math\linear\vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L20870) — Округлить каждый компонент вектора вниз.
- [`math\linear\vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L20875) — Получить дробную часть каждого компонента вектора.
- [`math\linear\vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L20473) — Свести вектор суммированием компонентов.
- [`math\linear\vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L20478) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L20483) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20488) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L12538) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12543) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13722) — Создать трёхмерный вектор из данных по указателю.
- [`math\linear\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L20493) — Максимальный компонент вектора.
- [`math\linear\vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16282) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16287) — Вычесть покомпонентный максимум двух векторов из `result`/`dest`.
- [`math\linear\vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L16292) — Покомпонентные максимумы векторов.
- [`math\linear\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L20498) — Минимальный компонент вектора.
- [`math\linear\vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L16297) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L16302) — Вычесть покомпонентный минимум двух векторов из `result`/`dest`.
- [`math\linear\vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L16307) — Покомпонентные минимумы векторов.
- [`math\linear\vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L12548) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L12553) — Линейная интерполяция между двумя векторами с ограничением параметра.
- [`math\linear\vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L11499) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L16312) — Покомпонентно перемножить два вектора.
- [`math\linear\vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L16317) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L11007) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16322) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11012) — Умножить вектор на скаляр и вычесть результат из `dest`.
- [`math\linear\vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L20503)
- [`math\linear\vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20880) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L20508) — Евклидова длина вектора, или L2-норма.
- [`math\linear\vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L20513) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L20518) — Вычислить бесконечную, или максимальную, норму `vec3`.
- [`math\linear\vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L20523) — Вычислить L1-норму вектора `vec3` — манхэттенскую норму.
- [`math\linear\vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L20528) — Нормализовать `vec3` на месте.
- [`math\linear\vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20885) — Нормализовать `vec3` и записать результат в `dest`.
- [`math\linear\vec3_one`](../../docs/core_catalog/bindings/math.lm2#L20533)
- [`math\linear\vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L20890) — Получить возможный ортогональный вектор.
- [`math\linear\vec3_print`](../../docs/core_catalog/bindings/math.lm2#L13220)
- [`math\linear\vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L16327) — Спроецировать вектор a на вектор b.
- [`math\linear\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L21034) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L12733) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L11345) — Повернуть `vec3` вокруг оси на заданный угол по формуле Родрига.
- [`math\linear\vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L18466) — Применить матрицу вращения к вектору.
- [`math\linear\vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18471) — Применить матрицу вращения к вектору.
- [`math\linear\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L11504) — Масштабировать вектор `vec3` скаляром: `result = v * s`.
- [`math\linear\vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11509) — Задать длину вектора `vec3`: `result = unit(v) * s`.
- [`math\linear\vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L20895) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L12558) — Выполнить плавную интерполяцию Эрмита между двумя векторами.
- [`math\linear\vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L12563) — Выполнить плавную интерполяцию Эрмита между двумя векторами с ограничением параметра.
- [`math\linear\vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L17052) — Пороговая функция с плавным переходом.
- [`math\linear\vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L9121) — Одномерная пороговая функция с плавным переходом.
- [`math\linear\vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20900) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\vec3_step`](../../docs/core_catalog/bindings/math.lm2#L17110)
- [`math\linear\vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L11054) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L9411) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L16332) — Вычесть вектор b из вектора a и записать результат в `dest`.
- [`math\linear\vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L16337) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L11514) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - s`.
- [`math\linear\vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L16342) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L15003)
- [`math\linear\vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12173)
- [`math\linear\vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L20538)


<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\ivec2`](../../docs/core_catalog/bindings/math.lm2#L13748) — Инициализировать `ivec2` из `vec3` или `vec4`.
- [`math\linear\ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20810) — Вычислить абсолютное значение `v`.
- [`math\linear\ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L15902) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L15907) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L12039) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L12245) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L15912) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L12044) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L11836) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L16468) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14883)
- [`math\linear\ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14888) — Расстояние между двумя векторами.
- [`math\linear\ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14893) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L15917) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L12250) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14898)
- [`math\linear\ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L11674) — Проверить равенство компонентов вектора заданному значению.
- [`math\linear\ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14903) — Проверить равенство двух векторов.
- [`math\linear\ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L11679) — Заполнить вектор указанным значением.
- [`math\linear\ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L15922) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L15927) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L15932) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L15937) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L15942) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L15947) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L15952) — Покомпонентно вычислить остатки деления одного вектора на другой: `d = a % b`.
- [`math\linear\ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L15957) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L15962) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L12049) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L15967) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L12054) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L20363) — Установить все компоненты `v` в 1.
- [`math\linear\ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L13200)
- [`math\linear\ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L12255) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L15972) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L15977) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L12059) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L12260) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L15982) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L12064) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L20368) — Установить все компоненты `v` в 0.


<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\ivec3`](../../docs/core_catalog/bindings/math.lm2#L20664) — Инициализировать `ivec3` из `ivec4`.
- [`math\linear\ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L20815) — Вычислить абсолютное значение `v`.
- [`math\linear\ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L15987) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L15992) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L12069) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L12265) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L15997) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L12074) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L11841) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L16473) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L14908) — Расстояние между двумя векторами.
- [`math\linear\ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L14913) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L16002) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L12270) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L14918)
- [`math\linear\ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L11684) — Проверить равенство компонентов вектора заданному значению.
- [`math\linear\ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L14923) — Проверить равенство двух векторов.
- [`math\linear\ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L11689) — Заполнить вектор указанным значением.
- [`math\linear\ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16007) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16012) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L16017) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L16022) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L16027) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L16032) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L16037) — Вычислить поэлементный остаток от деления векторов `ivec3`: `dest = a % b`.
- [`math\linear\ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L16042) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L16047) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L12079) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16052) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L12084) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L20373) — Евклидова длина вектора, или L2-норма.
- [`math\linear\ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L20378) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L20383) — Установить все компоненты `v` в 1.
- [`math\linear\ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L13205)
- [`math\linear\ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L12275) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L16057) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L16062) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L12089) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L12280) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L16067) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L12094) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L20388) — Установить все компоненты `v` в 0.


<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\ivec4`](../../docs/core_catalog/bindings/math.lm2#L12141) — Инициализировать `ivec4` из `ivec3`.
- [`math\linear\ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20820) — Вычислить абсолютное значение `v`.
- [`math\linear\ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L16072) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L16077) — Сложить векторы `a` и `b` и прибавить результат к `dest`.
- [`math\linear\ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L12099) — Прибавить скаляр `s` к вектору `a` и прибавить результат к `dest`.
- [`math\linear\ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L12285) — Прибавить скаляр `s` к вектору `v` и сохранить в `dest`.
- [`math\linear\ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L16082) — Сложить векторы `a` и `b` и вычесть результат из `dest`.
- [`math\linear\ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L12104) — Прибавить скаляр `s` к вектору `a` и вычесть результат из `dest`.
- [`math\linear\ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L11846) — Ограничить каждый компонент `v` диапазоном `[minVal, maxVal]` включительно.
- [`math\linear\ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L16478) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14928) — Расстояние между двумя векторами.
- [`math\linear\ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14933) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16087) — Прибавить максимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16092) — Вычесть покомпонентный максимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L16097) — Записать в каждый компонент `dest` больший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L16102) — Прибавить минимум векторов `a` и `b` к вектору `dest`.
- [`math\linear\ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L16107) — Вычесть покомпонентный минимум векторов `a` и `b` из `dest`.
- [`math\linear\ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L16112) — Записать в каждый компонент `dest` меньший из соответствующих компонентов векторов a и b.
- [`math\linear\ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L16117) — Перемножить векторы `a` и `b` и записать результат в `dest`.
- [`math\linear\ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L16122) — Перемножить векторы `a` и `b`, затем прибавить результат к `dest`.
- [`math\linear\ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L12109) — Умножить вектор `a` на скаляр `s` и прибавить результат к `dest`.
- [`math\linear\ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16127) — Перемножить векторы `a` и `b`, затем вычесть результат из `dest`.
- [`math\linear\ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L12114) — Умножить вектор `a` на скаляр `s` и вычесть результат из `dest`.
- [`math\linear\ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L20393) — Установить все компоненты `v` в 1.
- [`math\linear\ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L13210)
- [`math\linear\ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L12290) — Умножить вектор `a` на скаляр `s` и записать результат в `dest`.
- [`math\linear\ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L16132) — Вычесть вектор `b` из вектора `a` и записать результат в `dest`.
- [`math\linear\ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L16137) — Вычесть вектор `a` из вектора `b` и прибавить результат к `dest`.
- [`math\linear\ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L12119) — Вычесть скаляр `s` из вектора `a` и прибавить результат к `dest`.
- [`math\linear\ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L12295) — Вычесть скаляр s из вектора `v` и записать результат в `dest`.
- [`math\linear\ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L16142) — Вычесть вектор `a` из вектора `b` и вычесть результат из `dest`.
- [`math\linear\ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L12124) — Вычесть скаляр `s` из вектора `a` и вычесть результат из `dest`.
- [`math\linear\ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L20398) — Установить все компоненты `v` в 0.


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

- [`math\linear\perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L18907)
- [`math\linear\vec2`](../../docs/core_catalog/bindings/math.lm2#L13753) — Инициализировать `vec2` из другого вектора.
- [`math\linear\vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L20830) — Вычислить абсолютное значение `v`.
- [`math\linear\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L16152) — Сложить векторы `a` и `b` и сохранить в `dest`.
- [`math\linear\vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L16157) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L11459) — Прибавить скаляр к вектору: `d = v + s`.
- [`math\linear\vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L16162) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\vec2_center`](../../docs/core_catalog/bindings/math.lm2#L16167) — Найти середину между двумя векторами.
- [`math\linear\vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L10880) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L16483) — Получить комплексно-сопряжённое значение вектора, рассматривая его как комплексное число.
- [`math\linear\vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L16172) — Разделить векторы как комплексные числа.
- [`math\linear\vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L16177) — Перемножить векторы как комплексные числа.
- [`math\linear\vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L16488) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L14938)
- [`math\linear\vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L14943) — Расстояние между двумя векторами.
- [`math\linear\vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L14948) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\vec2_div`](../../docs/core_catalog/bindings/math.lm2#L16182) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L11464) — Разделить вектор на скаляр: `d = v / s`.
- [`math\linear\vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L14953)
- [`math\linear\vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L10780) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20408) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10785) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.
- [`math\linear\vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L14958) — Проверить точное равенство двух векторов.
- [`math\linear\vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14963) — Проверить равенство двух векторов с допуском epsilon.
- [`math\linear\vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L10790) — Заполнить вектор указанным значением.
- [`math\linear\vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L20835) — Округлить каждый компонент вектора вниз.
- [`math\linear\vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L20840) — Получить дробную часть каждого компонента вектора.
- [`math\linear\vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L20413) — Проверить наличие `INFINITY` среди компонентов.
- [`math\linear\vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L20418) — Проверить наличие `NaN` среди компонентов.
- [`math\linear\vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L20423) — Проверить, что все компоненты — допустимые числа.
- [`math\linear\vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L12533) — Линейная интерполяция между двумя векторами.
- [`math\linear\vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13717) — Создать двумерный вектор из данных по указателю.
- [`math\linear\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L20428) — Максимальный компонент вектора.
- [`math\linear\vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L16187) — Прибавить максимум двух векторов к `dest`.
- [`math\linear\vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L16192) — Вычесть покомпонентный максимум двух векторов из `result`/`dest`.
- [`math\linear\vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L16197) — Покомпонентные максимумы векторов.
- [`math\linear\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L20433) — Минимальный компонент вектора.
- [`math\linear\vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L16202) — Прибавить минимум двух векторов к `dest`.
- [`math\linear\vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L16207) — Вычесть покомпонентный минимум двух векторов из `result`/`dest`.
- [`math\linear\vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L16212) — Покомпонентные минимумы векторов.
- [`math\linear\vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L11469) — Вычислить остаток для каждого компонента вектора и записать в `dest`: `dest = v % s`.
- [`math\linear\vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L16217) — Покомпонентно перемножить два вектора.
- [`math\linear\vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L16222) — Перемножить два вектора и прибавить результат к `dest`.
- [`math\linear\vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L10997) — Умножить вектор на скаляр и прибавить результат к `sum`.
- [`math\linear\vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L16227) — Перемножить два вектора и вычесть результат из `dest`.
- [`math\linear\vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L11002) — Умножить вектор на скаляр и вычесть результат из `sum`.
- [`math\linear\vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L20438)
- [`math\linear\vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L20845) — Поменять знак компонентов вектора и записать результат в `dest`.
- [`math\linear\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L21049) — Вычислить длину вектора `vec2`.
- [`math\linear\vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L20443) — Вычислить квадрат длины вектора `vec`.
- [`math\linear\vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L20448) — Нормализовать вектор на месте.
- [`math\linear\vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L20850) — Нормализовать вектор и записать результат в `dest`.
- [`math\linear\vec2_one`](../../docs/core_catalog/bindings/math.lm2#L20453)
- [`math\linear\vec2_print`](../../docs/core_catalog/bindings/math.lm2#L13215)
- [`math\linear\vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L21029) — Вычислить вектор отражения по падающему лучу и нормали поверхности.
- [`math\linear\vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L12728) — Вычислить вектор преломления по падающему вектору и нормали поверхности.
- [`math\linear\vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L11362) — Повернуть `vec2` вокруг начала координат на заданный угол против часовой стрелки.
- [`math\linear\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L11474) — Масштабировать вектор скаляром: `result = v * s`.
- [`math\linear\vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L11479) — Задать длину вектора: `result = unit(v) * s`.
- [`math\linear\vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L20855) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L20860) — Вычислить квадратный корень каждого компонента вектора.
- [`math\linear\vec2_step`](../../docs/core_catalog/bindings/math.lm2#L17105)
- [`math\linear\vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L11049) — Сравнить значение с вектором порогов: `(x < edge[i]) ? 0.0 : 1.0`.
- [`math\linear\vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L9406) — Сравнить каждый компонент вектора со скалярным порогом: `(x[i] < edge) ? 0.0 : 1.0`.
- [`math\linear\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L16232) — Вычесть вектор b из вектора a и записать результат в `dest`.
- [`math\linear\vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L16237) — Вычесть один вектор из другого и прибавить результат к `dest`.
- [`math\linear\vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L11484) — Вычесть скаляр из вектора v и записать результат в `dest`: `d = v - s`.
- [`math\linear\vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L16242) — Вычесть один вектор из другого и вычесть результат из `dest`.
- [`math\linear\vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L14968)
- [`math\linear\vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L12168)
- [`math\linear\vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L20458)


<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L18917)
- [`math\linear\plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L18867)
- [`math\linear\vec4`](../../docs/core_catalog/bindings/math.lm2#L11323) — Инициализировать `vec4` из `vec3`.
- [`math\linear\vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L20905) — Вычислить абсолютное значение каждого компонента вектора.
- [`math\linear\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L16347) — Прибавить вектор `b` к `a` и сохранить в `dest`.
- [`math\linear\vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L16352) — Сложить два вектора и прибавить результат к сумме.
- [`math\linear\vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L11519) — Прибавить скаляр к вектору: `d = v + vec(s)`.
- [`math\linear\vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L16357) — Сложить два вектора и вычесть результат из `dest`.
- [`math\linear\vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L20543) — Преобразовать `vec4` в тип Apple SIMD `simd_float4`.
- [`math\linear\vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9378) — Заполнить вектор указанным значением.
- [`math\linear\vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L10863) — Ограничить каждый компонент вектора диапазоном от минимума до максимума.
- [`math\linear\vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L20910) — Скопировать все компоненты `a` в `dest`.
- [`math\linear\vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L16498) — Скопировать первые три компонента `a` в `dest`.
- [`math\linear\vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9352) — Заполнить `vec4` значениями `[S^3, S^2, S, 1]`.
- [`math\linear\vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L15008) — Расстояние между двумя векторами.
- [`math\linear\vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L15013) — Вычислить квадрат расстояния между двумя векторами.
- [`math\linear\vec4_div`](../../docs/core_catalog/bindings/math.lm2#L16362) — Покомпонентно разделить вектор на другой вектор: `d = a / b`.
- [`math\linear\vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L11524) — Разделить вектор `vec4` на скаляр: `d = v / s`.
- [`math\linear\vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L15018)
- [`math\linear\vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L10810) — Проверить точное равенство компонентов вектора заданному значению.
- [`math\linear\vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L20548) — Проверить точное равенство компонентов вектора между собой.
- [`math\linear\vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L10815) — Проверить равенство компонентов вектора заданному значению с допуском epsilon.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
