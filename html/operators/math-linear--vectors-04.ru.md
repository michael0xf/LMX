# Векторы — 4

Векторы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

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

- `math\linear\glms_vec3_add`
- `math\linear\glms_vec3_addadd`
- `math\linear\glms_vec3_adds`
- `math\linear\glms_vec3_addsub`
- `math\linear\glms_vec3_angle`
- `math\linear\glms_vec3_broadcast`
- `math\linear\glms_vec3_center`
- `math\linear\glms_vec3_clamp`
- `math\linear\glms_vec3_cross`
- `math\linear\glms_vec3_crossn`
- `math\linear\glms_vec3_distance`
- `math\linear\glms_vec3_distance2`
- `math\linear\glms_vec3_div`
- `math\linear\glms_vec3_divs`
- `math\linear\glms_vec3_dot`
- `math\linear\glms_vec3_eq`
- `math\linear\glms_vec3_eq_all`
- `math\linear\glms_vec3_eq_eps`
- `math\linear\glms_vec3_eqv`
- `math\linear\glms_vec3_eqv_eps`
- `math\linear\glms_vec3_faceforward`
- `math\linear\glms_vec3_fill`
- `math\linear\glms_vec3_flipsign`
- `math\linear\glms_vec3_floor`
- `math\linear\glms_vec3_fract`
- `math\linear\glms_vec3_hadd`
- `math\linear\glms_vec3_isinf`
- `math\linear\glms_vec3_isnan`
- `math\linear\glms_vec3_isvalid`
- `math\linear\glms_vec3_lerp`
- `math\linear\glms_vec3_lerpc`
- `math\linear\glms_vec3_make`
- `math\linear\glms_vec3_max`
- `math\linear\glms_vec3_maxadd`
- `math\linear\glms_vec3_maxsub`
- `math\linear\glms_vec3_maxv`
- `math\linear\glms_vec3_min`
- `math\linear\glms_vec3_minadd`
- `math\linear\glms_vec3_minsub`
- `math\linear\glms_vec3_minv`
- `math\linear\glms_vec3_mix`
- `math\linear\glms_vec3_mixc`
- `math\linear\glms_vec3_mods`
- `math\linear\glms_vec3_mul`
- `math\linear\glms_vec3_muladd`
- `math\linear\glms_vec3_muladds`
- `math\linear\glms_vec3_mulsub`
- `math\linear\glms_vec3_mulsubs`
- `math\linear\glms_vec3_negate`
- `math\linear\glms_vec3_norm`
- `math\linear\glms_vec3_norm2`
- `math\linear\glms_vec3_norm_inf`
- `math\linear\glms_vec3_norm_one`
- `math\linear\glms_vec3_normalize`
- `math\linear\glms_vec3_one`
- `math\linear\glms_vec3_ortho`
- `math\linear\glms_vec3_pack`
- `math\linear\glms_vec3_print`
- `math\linear\glms_vec3_proj`
- `math\linear\glms_vec3_reflect`
- `math\linear\glms_vec3_refract`
- `math\linear\glms_vec3_rotate`
- `math\linear\glms_vec3_rotate_m3`
- `math\linear\glms_vec3_rotate_m4`
- `math\linear\glms_vec3_scale`
- `math\linear\glms_vec3_scale_as`
- `math\linear\glms_vec3_sign`
- `math\linear\glms_vec3_smoothinterp`
- `math\linear\glms_vec3_smoothinterpc`
- `math\linear\glms_vec3_smoothstep`
- `math\linear\glms_vec3_smoothstep_uni`
- `math\linear\glms_vec3_sqrt`
- `math\linear\glms_vec3_step`
- `math\linear\glms_vec3_stepr`
- `math\linear\glms_vec3_steps`
- `math\linear\glms_vec3_sub`
- `math\linear\glms_vec3_subadd`
- `math\linear\glms_vec3_subs`
- `math\linear\glms_vec3_subsub`
- `math\linear\glms_vec3_swizzle`
- `math\linear\glms_vec3_unpack`
- `math\linear\glms_vec3_zero`
- `math\linear\vec3_add`
- `math\linear\vec3_dup`
- `math\linear\vec3_len`
- `math\linear\vec3_max`
- `math\linear\vec3_min`
- `math\linear\vec3_mul_cross`
- `math\linear\vec3_mul_inner`
- `math\linear\vec3_norm`
- `math\linear\vec3_reflect`
- `math\linear\vec3_scale`
- `math\linear\vec3_sub`


<a id="family-v4"></a>
### Векторы из четырёх компонентов

- `math\linear\glms_vec4` — Инициализировать `vec4` из `vec3`.
- `math\linear\glms_vec4_`
- `math\linear\glms_vec4_abs`
- `math\linear\glms_vec4_add`
- `math\linear\glms_vec4_addadd`
- `math\linear\glms_vec4_adds`
- `math\linear\glms_vec4_addsub`
- `math\linear\glms_vec4_broadcast`
- `math\linear\glms_vec4_clamp`
- `math\linear\glms_vec4_copy`
- `math\linear\glms_vec4_copy3`
- `math\linear\glms_vec4_cubic`
- `math\linear\glms_vec4_distance`
- `math\linear\glms_vec4_distance2`
- `math\linear\glms_vec4_div`
- `math\linear\glms_vec4_divs`
- `math\linear\glms_vec4_dot`
- `math\linear\glms_vec4_eq`
- `math\linear\glms_vec4_eq_all`
- `math\linear\glms_vec4_eq_eps`
- `math\linear\glms_vec4_eqv`
- `math\linear\glms_vec4_eqv_eps`
- `math\linear\glms_vec4_fill`
- `math\linear\glms_vec4_floor`
- `math\linear\glms_vec4_fract`
- `math\linear\glms_vec4_hadd`
- `math\linear\glms_vec4_isinf`
- `math\linear\glms_vec4_isnan`
- `math\linear\glms_vec4_isvalid`
- `math\linear\glms_vec4_lerp`
- `math\linear\glms_vec4_lerpc`
- `math\linear\glms_vec4_make`
- `math\linear\glms_vec4_max`
- `math\linear\glms_vec4_maxadd`
- `math\linear\glms_vec4_maxsub`
- `math\linear\glms_vec4_maxv`
- `math\linear\glms_vec4_min`
- `math\linear\glms_vec4_minadd`
- `math\linear\glms_vec4_minsub`
- `math\linear\glms_vec4_minv`
- `math\linear\glms_vec4_mix`
- `math\linear\glms_vec4_mixc`
- `math\linear\glms_vec4_mods`
- `math\linear\glms_vec4_mul`
- `math\linear\glms_vec4_muladd`
- `math\linear\glms_vec4_muladds`
- `math\linear\glms_vec4_mulsub`
- `math\linear\glms_vec4_mulsubs`
- `math\linear\glms_vec4_negate`
- `math\linear\glms_vec4_norm`
- `math\linear\glms_vec4_norm2`
- `math\linear\glms_vec4_norm_inf`
- `math\linear\glms_vec4_norm_one`
- `math\linear\glms_vec4_normalize`
- `math\linear\glms_vec4_one`
- `math\linear\glms_vec4_pack`
- `math\linear\glms_vec4_print`
- `math\linear\glms_vec4_reflect`
- `math\linear\glms_vec4_refract`
- `math\linear\glms_vec4_scale`
- `math\linear\glms_vec4_scale_as`
- `math\linear\glms_vec4_sign`
- `math\linear\glms_vec4_smoothinterp`
- `math\linear\glms_vec4_smoothinterpc`
- `math\linear\glms_vec4_smoothstep`
- `math\linear\glms_vec4_smoothstep_uni`
- `math\linear\glms_vec4_sqrt`
- `math\linear\glms_vec4_step`
- `math\linear\glms_vec4_stepr`
- `math\linear\glms_vec4_steps`
- `math\linear\glms_vec4_sub`
- `math\linear\glms_vec4_subadd`
- `math\linear\glms_vec4_subs`
- `math\linear\glms_vec4_subsub`
- `math\linear\glms_vec4_swizzle`
- `math\linear\glms_vec4_ucopy`
- `math\linear\glms_vec4_unpack`
- `math\linear\glms_vec4_zero`
- `math\linear\vec4_add`
- `math\linear\vec4_dup`
- `math\linear\vec4_len`
- `math\linear\vec4_max`
- `math\linear\vec4_min`
- `math\linear\vec4_mul_cross`
- `math\linear\vec4_mul_inner`
- `math\linear\vec4_norm`
- `math\linear\vec4_reflect`
- `math\linear\vec4_scale`
- `math\linear\vec4_sub`


<a id="family-fixed"></a>
### Вычисления с Q16.16

- `math\linear\v2d_add`
- `math\linear\v2d_div_s`
- `math\linear\v2d_dot`
- `math\linear\v2d_mul_s`
- `math\linear\v2d_norm`
- `math\linear\v2d_normalize`
- `math\linear\v2d_rotate`
- `math\linear\v2d_sub`
- `math\linear\v3d_add`
- `math\linear\v3d_cross`
- `math\linear\v3d_div_s`
- `math\linear\v3d_dot`
- `math\linear\v3d_mul_s`
- `math\linear\v3d_norm`
- `math\linear\v3d_normalize`
- `math\linear\v3d_sub`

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

- `math\linear\vec2_add`
- `math\linear\vec2_dup`
- `math\linear\vec2_len`
- `math\linear\vec2_max`
- `math\linear\vec2_min`
- `math\linear\vec2_mul_inner`
- `math\linear\vec2_norm`
- `math\linear\vec2_scale`
- `math\linear\vec2_sub`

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
