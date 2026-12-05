# Кривые и интерполяция

Кривые и интерполяция — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Интерполяция вычисляет значение между заданными точками или состояниями. Линейные варианты используют концы отрезка; кубические кривые дополнительно используют контрольные точки или касательные. Easing меняет ход параметра интерполяции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-interpolation"></a>
## Кривые и интерполяция


<a id="family-bezier"></a>
### Кривые Bézier и Hermite

| Аргументы | Назначение и использование |
| --- | --- |
| `p0`, `p1` | Начальное и конечное значения кривой. |
| `c0`, `c1`, `t0`, `t1` | Контрольные значения Bézier либо касательные Hermite в концах кривой. |
| `s`, `prm` | Параметр вдоль кривой; значения 0 и 1 соответствуют её концам. |

- [`math\linear\glm_bezier`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21417)
- [`math\linear\glm_decasteljau`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21473) — Итерационно решить кубическое уравнение.
- [`math\linear\glm_hermite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22463)
- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20702)
- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20714)
- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20974)


<a id="family-easing"></a>
### Изменение хода параметра

**Аргументы:** `t` — Нормированный ход интерполяции от 0 до 1; функция возвращает изменённый ход с выбранным ускорением и замедлением.

- [`math\linear\glm_ease_back_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21556)
- [`math\linear\glm_ease_back_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21568)
- [`math\linear\glm_ease_back_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21580)
- [`math\linear\glm_ease_bounce_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21592)
- [`math\linear\glm_ease_bounce_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21604)
- [`math\linear\glm_ease_bounce_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21616)
- [`math\linear\glm_ease_circ_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21628)
- [`math\linear\glm_ease_circ_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21640)
- [`math\linear\glm_ease_circ_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21652)
- [`math\linear\glm_ease_cubic_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21664)
- [`math\linear\glm_ease_cubic_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21676)
- [`math\linear\glm_ease_cubic_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21688)
- [`math\linear\glm_ease_elast_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21700)
- [`math\linear\glm_ease_elast_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21712)
- [`math\linear\glm_ease_elast_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21724)
- [`math\linear\glm_ease_exp_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21736)
- [`math\linear\glm_ease_exp_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21748)
- [`math\linear\glm_ease_exp_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21760)
- [`math\linear\glm_ease_linear`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21772)
- [`math\linear\glm_ease_quad_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21784)
- [`math\linear\glm_ease_quad_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21796)
- [`math\linear\glm_ease_quad_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21808)
- [`math\linear\glm_ease_quart_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21820)
- [`math\linear\glm_ease_quart_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21832)
- [`math\linear\glm_ease_quart_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21844)
- [`math\linear\glm_ease_quint_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21856)
- [`math\linear\glm_ease_quint_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21868)
- [`math\linear\glm_ease_quint_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21880)
- [`math\linear\glm_ease_sine_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21892)
- [`math\linear\glm_ease_sine_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21904)
- [`math\linear\glm_ease_sine_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21916)
- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20726)
- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20734)
- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20742)
- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20750)
- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20758)
- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20766)
- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20774)
- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20782)
- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20790)
- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20798)
- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20806)
- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20814)
- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20822)
- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20830)
- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20838)
- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20846)
- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20854)
- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20862)
- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20870)
- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20878)
- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20886)
- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20894)
- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20902)
- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20910)
- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20918)
- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20926)
- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20934)
- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20942)
- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20950)
- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20958)
- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20966)

<a id="example-capi_849d06d403a165fa"></a>
#### Пример: `math\linear\glmc_ease_quad_in`

Вычисление quadratic ease-in в точках 0, 0.5 и 1.

```lmx
Examples:
    usage:
        float: t 0.5
        return: float
        run:
            return: C99Direct_capi_849d06d403a165fa\invoke(t := t)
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

[Пример на LMX](../../docs/core_catalog/bindings/extras_cglm.help.lmx#L42) · [Тест на LMX](../../docs/core_catalog/bindings/extras_cglm.help.lmx#L56)


<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `t` | Концы интерполяции и её параметр; 0 выбирает `from`, 1 — `to`. |
| `edge0`, `edge1`, `x` | Границы перехода и значение для `smoothstep`. |
| `s`, `m`, `c` | Параметр кубического полинома, матрица его базиса 4 × 4 и вектор из четырёх коэффициентов. |

- [`math\linear\glm_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24099) — Линейная интерполяция между двумя числами.
- [`math\linear\glm_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24113) — Линейно интерполировать между двумя числами с ограничением диапазона.
- [`math\linear\glm_smc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28655) — Вычислить произведение `S*M*C` для кривой.
- [`math\linear\glm_smooth`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28669)
- [`math\linear\glm_smoothinterp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28681) — Выполнить интерполяцию `smoothstep` между двумя числами.
- [`math\linear\glm_smoothinterpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28695) — Интерполировать между двумя числами по smoothstep с ограничением диапазона.
- [`math\linear\glm_smoothstep`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28709) — Пороговая функция с плавным переходом по спецификации OpenCL.
- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38725)
- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48375) — Вычислить произведение `S*M*C` для кривой.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
