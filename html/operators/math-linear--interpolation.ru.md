# Кривые и интерполяция

Кривые и интерполяция — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Интерполяция вычисляет значение между заданными точками или состояниями. Линейные варианты используют концы отрезка; кубические кривые дополнительно используют контрольные точки или касательные. Easing меняет ход параметра интерполяции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-interpolation"></a>
## Кривые и интерполяция


<a id="family-bezier"></a>
### Кривые Bézier и Hermite

| Аргументы | Назначение и использование |
| --- | --- |
| `p0`, `p1` | Начальное и конечное значения кривой. |
| `c0`, `c1`, `t0`, `t1` | Контрольные значения Bézier либо касательные Hermite в концах кривой. |
| `s`, `prm` | Параметр вдоль кривой; значения 0 и 1 соответствуют её концам. |

- [`math\linear\bezier`](../../docs/core_catalog/bindings/math.lm2#L47804)
- [`math\linear\decasteljau`](../../docs/core_catalog/bindings/math.lm2#L47808) — Итерационно решить кубическое уравнение.
- [`math\linear\hermite`](../../docs/core_catalog/bindings/math.lm2#L49378)
- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L47917)
- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L47918)
- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L47978)


<a id="family-easing"></a>
### Изменение хода параметра

**Аргументы:** `t` — Нормированный ход интерполяции от 0 до 1; функция возвращает изменённый ход с выбранным ускорением и замедлением.

- [`math\linear\ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L47814)
- [`math\linear\ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L47815)
- [`math\linear\ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L47816)
- [`math\linear\ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L47817)
- [`math\linear\ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L47818)
- [`math\linear\ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L47819)
- [`math\linear\ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L47820)
- [`math\linear\ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L47821)
- [`math\linear\ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L47822)
- [`math\linear\ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L47823)
- [`math\linear\ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L47824)
- [`math\linear\ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L47825)
- [`math\linear\ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L47826)
- [`math\linear\ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L47827)
- [`math\linear\ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L47828)
- [`math\linear\ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L47829)
- [`math\linear\ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L47830)
- [`math\linear\ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L47831)
- [`math\linear\ease_linear`](../../docs/core_catalog/bindings/math.lm2#L47832)
- [`math\linear\ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L47833)
- [`math\linear\ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L47834)
- [`math\linear\ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L47835)
- [`math\linear\ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L47836)
- [`math\linear\ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L47837)
- [`math\linear\ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L47838)
- [`math\linear\ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L47839)
- [`math\linear\ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L47840)
- [`math\linear\ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L47841)
- [`math\linear\ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L47842)
- [`math\linear\ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L47843)
- [`math\linear\ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L47844)
- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L47922)
- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L47923)
- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L47924)
- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L47925)
- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L47926)
- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L47927)
- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L47928)
- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L47929)
- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L47930)
- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L47931)
- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L47932)
- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L47933)
- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L47934)
- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L47935)
- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L47936)
- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L47937)
- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L47938)
- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L47939)
- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L47940)
- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L47941)
- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L47942)
- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L47943)
- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L47944)
- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L47945)
- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L47946)
- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L47947)
- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L47948)
- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L47949)
- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L47950)
- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L47951)
- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L47952)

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

- [`math\linear\lerp`](../../docs/core_catalog/bindings/math.lm2#L49498) — Линейная интерполяция между двумя числами.
- [`math\linear\lerpc`](../../docs/core_catalog/bindings/math.lm2#L49499) — Линейно интерполировать между двумя числами с ограничением диапазона.
- [`math\linear\smc`](../../docs/core_catalog/bindings/math.lm2#L49897) — Вычислить произведение `S*M*C` для кривой.
- [`math\linear\smooth`](../../docs/core_catalog/bindings/math.lm2#L49898)
- [`math\linear\smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L49899) — Выполнить интерполяцию `smoothstep` между двумя числами.
- [`math\linear\smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L49900) — Интерполировать между двумя числами по smoothstep с ограничением диапазона.
- [`math\linear\smoothstep`](../../docs/core_catalog/bindings/math.lm2#L49901) — Пороговая функция с плавным переходом по спецификации OpenCL.
- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L48390)
- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/math.lm2#L49120) — Вычислить произведение `S*M*C` для кривой.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
