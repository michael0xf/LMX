# Кривые и интерполяция

Кривые и интерполяция — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

Интерполяция вычисляет значение между заданными точками или состояниями. Линейные варианты используют концы отрезка; кубические кривые дополнительно используют контрольные точки или касательные. Easing меняет ход параметра интерполяции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-interpolation"></a>
## Кривые и интерполяция


<a id="family-bezier"></a>
### Кривые Bézier и Hermite

- `math\linear\glm_bezier`
- `math\linear\glm_decasteljau` — Итерационно решить кубическое уравнение.
- `math\linear\glm_hermite`
- `math\linear\glmc_bezier`
- `math\linear\glmc_decasteljau`
- `math\linear\glmc_hermite`


<a id="family-easing"></a>
### Изменение хода параметра

- `math\linear\glm_ease_back_in`
- `math\linear\glm_ease_back_inout`
- `math\linear\glm_ease_back_out`
- `math\linear\glm_ease_bounce_in`
- `math\linear\glm_ease_bounce_inout`
- `math\linear\glm_ease_bounce_out`
- `math\linear\glm_ease_circ_in`
- `math\linear\glm_ease_circ_inout`
- `math\linear\glm_ease_circ_out`
- `math\linear\glm_ease_cubic_in`
- `math\linear\glm_ease_cubic_inout`
- `math\linear\glm_ease_cubic_out`
- `math\linear\glm_ease_elast_in`
- `math\linear\glm_ease_elast_inout`
- `math\linear\glm_ease_elast_out`
- `math\linear\glm_ease_exp_in`
- `math\linear\glm_ease_exp_inout`
- `math\linear\glm_ease_exp_out`
- `math\linear\glm_ease_linear`
- `math\linear\glm_ease_quad_in`
- `math\linear\glm_ease_quad_inout`
- `math\linear\glm_ease_quad_out`
- `math\linear\glm_ease_quart_in`
- `math\linear\glm_ease_quart_inout`
- `math\linear\glm_ease_quart_out`
- `math\linear\glm_ease_quint_in`
- `math\linear\glm_ease_quint_inout`
- `math\linear\glm_ease_quint_out`
- `math\linear\glm_ease_sine_in`
- `math\linear\glm_ease_sine_inout`
- `math\linear\glm_ease_sine_out`
- `math\linear\glmc_ease_back_in`
- `math\linear\glmc_ease_back_inout`
- `math\linear\glmc_ease_back_out`
- `math\linear\glmc_ease_bounce_in`
- `math\linear\glmc_ease_bounce_inout`
- `math\linear\glmc_ease_bounce_out`
- `math\linear\glmc_ease_circ_in`
- `math\linear\glmc_ease_circ_inout`
- `math\linear\glmc_ease_circ_out`
- `math\linear\glmc_ease_cubic_in`
- `math\linear\glmc_ease_cubic_inout`
- `math\linear\glmc_ease_cubic_out`
- `math\linear\glmc_ease_elast_in`
- `math\linear\glmc_ease_elast_inout`
- `math\linear\glmc_ease_elast_out`
- `math\linear\glmc_ease_exp_in`
- `math\linear\glmc_ease_exp_inout`
- `math\linear\glmc_ease_exp_out`
- `math\linear\glmc_ease_linear`
- `math\linear\glmc_ease_quad_in`
- `math\linear\glmc_ease_quad_inout`
- `math\linear\glmc_ease_quad_out`
- `math\linear\glmc_ease_quart_in`
- `math\linear\glmc_ease_quart_inout`
- `math\linear\glmc_ease_quart_out`
- `math\linear\glmc_ease_quint_in`
- `math\linear\glmc_ease_quint_inout`
- `math\linear\glmc_ease_quint_out`
- `math\linear\glmc_ease_sine_in`
- `math\linear\glmc_ease_sine_inout`
- `math\linear\glmc_ease_sine_out`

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

- `math\linear\glm_lerp` — Линейная интерполяция между двумя числами.
- `math\linear\glm_lerpc` — Линейно интерполировать между двумя числами с ограничением диапазона.
- `math\linear\glm_smc` — Вычислить произведение `S*M*C` для кривой.
- `math\linear\glm_smooth`
- `math\linear\glm_smoothinterp` — Выполнить интерполяцию `smoothstep` между двумя числами.
- `math\linear\glm_smoothinterpc` — Интерполировать между двумя числами по smoothstep с ограничением диапазона.
- `math\linear\glm_smoothstep` — Пороговая функция с плавным переходом по спецификации OpenCL.
- `math\linear\glmc_smc`
- `math\linear\glms_smc` — Вычислить произведение `S*M*C` для кривой.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
