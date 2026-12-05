# Кривые и интерполяция

Кривые и интерполяция — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Интерполяция вычисляет значение между заданными точками или состояниями. Линейные варианты используют концы отрезка; кубические кривые дополнительно используют контрольные точки или касательные. Easing меняет ход параметра интерполяции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-interpolation"></a>
## Кривые и интерполяция


<a id="family-bezier"></a>
### Кривые Bézier и Hermite

| Аргументы | Назначение и использование |
| --- | --- |
| `p0`, `p1` | Начальное и конечное значения кривой. |
| `c0`, `c1`, `t0`, `t1` | Контрольные значения Bézier либо касательные Hermite в концах кривой. |
| `s`, `prm` | Параметр вдоль кривой; значения 0 и 1 соответствуют её концам. |

- [`math\linear\bezier`](../../docs/core_catalog/bindings/math.lm2#L8461)
- [`math\linear\decasteljau`](../../docs/core_catalog/bindings/math.lm2#L8427) — Итерационно решить кубическое уравнение.
- [`math\linear\hermite`](../../docs/core_catalog/bindings/math.lm2#L8475)
- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L21200)
- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L21190)
- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L21210)


<a id="family-easing"></a>
### Изменение хода параметра

**Аргументы:** `t` — Нормированный ход интерполяции от 0 до 1; функция возвращает изменённый ход с выбранным ускорением и замедлением.

- [`math\linear\ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L8504)
- [`math\linear\ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L8509)
- [`math\linear\ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L8514)
- [`math\linear\ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L8519)
- [`math\linear\ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L8524)
- [`math\linear\ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L8529)
- [`math\linear\ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L8534)
- [`math\linear\ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L8539)
- [`math\linear\ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L8544)
- [`math\linear\ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L8549)
- [`math\linear\ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L8554)
- [`math\linear\ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L8559)
- [`math\linear\ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L8564)
- [`math\linear\ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L8569)
- [`math\linear\ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L8574)
- [`math\linear\ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L8579)
- [`math\linear\ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L8584)
- [`math\linear\ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L8589)
- [`math\linear\ease_linear`](../../docs/core_catalog/bindings/math.lm2#L8594)
- [`math\linear\ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L8599)
- [`math\linear\ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L8604)
- [`math\linear\ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L8609)
- [`math\linear\ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L8614)
- [`math\linear\ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L8619)
- [`math\linear\ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L8624)
- [`math\linear\ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L8629)
- [`math\linear\ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L8634)
- [`math\linear\ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L8639)
- [`math\linear\ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L8644)
- [`math\linear\ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L8649)
- [`math\linear\ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L8654)
- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L21216)
- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L21218)
- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L21220)
- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L21222)
- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L21224)
- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L21226)
- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L21228)
- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L21230)
- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L21232)
- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L21234)
- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L21236)
- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L21238)
- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L21240)
- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L21242)
- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L21244)
- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L21246)
- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L21248)
- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L21250)
- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L21252)
- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L21254)
- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L21256)
- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L21258)
- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L21260)
- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L21262)
- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L21264)
- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L21266)
- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L21268)
- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L21270)
- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L21272)
- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L21274)
- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L21276)

<a id="example-capi_849d06d403a165fa"></a>
#### Пример: `math\linear\glmc_ease_quad_in`

Вычисление quadratic ease-in в точках 0, 0.5 и 1.

```lmx
Examples:
    usage:
        float: t 0.5
        return: float
        run:
            return: math\linear\glmc_ease_quad_in(t := t)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_extras_cglm\Examples\usage\run(0.0)
C99Help_extras_cglm\Examples\usage\run(0.5)
C99Help_extras_cglm\Examples\usage\run(1.0)
```

Результаты по порядку: `0.0`, `0.25`, `1.0`.


Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `t` | `0.5` — Вход интерполяции. |

В проверке примера ожидается: `0.25`.

[Пример на LMX](../../docs/core_catalog/bindings/extras_cglm.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/extras_cglm.help.lmx#L58)


<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `t` | Концы интерполяции и её параметр; 0 выбирает `from`, 1 — `to`. |
| `edge0`, `edge1`, `x` | Границы перехода и значение для `smoothstep`. |
| `s`, `m`, `c` | Параметр кубического полинома, матрица его базиса 4 × 4 и вектор из четырёх коэффициентов. |

- [`math\linear\lerp`](../../docs/core_catalog/bindings/math.lm2#L8338) — Линейная интерполяция между двумя числами.
- [`math\linear\lerpc`](../../docs/core_catalog/bindings/math.lm2#L8343) — Линейно интерполировать между двумя числами с ограничением диапазона.
- [`math\linear\smc`](../../docs/core_catalog/bindings/math.lm2#L9438) — Вычислить произведение `S*M*C` для кривой.
- [`math\linear\smooth`](../../docs/core_catalog/bindings/math.lm2#L8659)
- [`math\linear\smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L8348) — Выполнить интерполяцию `smoothstep` между двумя числами.
- [`math\linear\smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L8353) — Интерполировать между двумя числами по smoothstep с ограничением диапазона.
- [`math\linear\smoothstep`](../../docs/core_catalog/bindings/math.lm2#L8265) — Пороговая функция с плавным переходом по спецификации OpenCL.
- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L9428)
- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/math.lm2#L9433) — Вычислить произведение `S*M*C` для кривой.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
