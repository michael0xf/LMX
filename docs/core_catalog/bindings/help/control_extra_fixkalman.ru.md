# control_extra:fixkalman — справка по методам

Закреплённая версия исходников: `snapshot fda184f12e42`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `kalman_get_state_vector`

Фильтр Калмана хранит оценку двух величин, например положения и скорости. После инициализации обе оценки равны нулю.

```lm2
CurrentEstimate:
    filter :@math.filter\fixkalman\kalman16_t
    return: @math.filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16
    run:
        return: math.filter\fixkalman\kalman_get_state_vector(filter)
```

Получаем указатель на столбец из двух чисел внутри фильтра. Он действителен, пока существует фильтр. Для сохранения старой оценки скопируйте значения.

[`kalman_get_state_vector`](#method-capi_a9346de9013bf90a)

## Практические примеры

- [Уточнение скалярной оценки Калманом](#scenario-more_science_scalar_measurement_update)

## Примеры вызовов

[`kalman_filter_initialize_uc`](#worked-capi_406ef932083b3559) · [`kalman_get_input_vector`](#worked-capi_dc9d63e9766d5445) · [`kalman_predict_x`](#worked-capi_1f78aa14d54ea612)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_8740c90190cacdde"></a>
## `kalman_correct`

Выполняет этап обновления измерений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] Исправляемая structure фильтра Калмана. |
| `kfm` | `@kalman16_observation_t` | Модель измерений: вектор наблюдений z, матрица наблюдения H и ковариация шума измерений R. † |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_correct ( kalman16_t * kf , kalman16_observation_t * kfm )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_correct`](../math.lm2#L1657):**

```lm2
math.filter\fixkalman\kalman_correct(input_kf input_kfm)
```

**Реализация C:** [fixkalman.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-680)

Источник: [fixkalman.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-675) · [fixkalman.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-263) · [LMX adapter: math.lm2:1648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1648) · [fixkalman.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-268) · [LMX adapter: math.lm2:1648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1648)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

<a id="scenario-more_science_scalar_measurement_update"></a>
**Уточнение скалярной оценки Калманом**

Начальная оценка равна 10 с дисперсией 4, новое измерение — 14 с такой же дисперсией. Матрица наблюдения равна 1, поэтому равная уверенность даёт коэффициент Калмана 1/2.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"
include: "../bindings/extensions/numeric_extra_libfixmath.lm2"

ScalarMeasurementUpdate:
    return: int
    run:
        filter :math.filter\fixkalman\kalman16_t
        observation :math.filter\fixkalman\kalman16_observation_t
        math.filter\kalman_filter_initialize(@filter 1 0)
        math.filter\kalman_observation_initialize(@observation 1 1)
        filter\x\data[0][0] := 10 * numeric_extra_libfixmath.one()
        filter\P\data[0][0] := 4 * numeric_extra_libfixmath.one()
        observation\z\data[0][0] := 14 * numeric_extra_libfixmath.one()
        observation\H\data[0][0] := numeric_extra_libfixmath.one()
        observation\R\data[0][0] := 4 * numeric_extra_libfixmath.one()
        math.filter\kalman_correct(@filter @observation)
        standard.assert(filter\x\errors = 0 && filter\P\errors = 0)
        standard.assert(math.fabs(number.fixed\fix16_to_dbl(filter\x\data[0][0]) - 12) < 0.001)
        standard.assert(math.fabs(number.fixed\fix16_to_dbl(filter\P\data[0][0]) - 2) < 0.001)
        standard.puts("Kalman estimate = 12; variance = 2")
        return: 0
```

После коррекции оценка равна 12, дисперсия — 2 с допуском 0,001 в Q16.16. Проверим также отсутствие ошибок матричных операций.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_76a11ec9c25b371d"></a>
## `kalman_correct_uc`

Выполняет этап обновления измерений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] Исправляемая structure фильтра Калмана. |
| `kfm` | `@kalman16_observation_t` | Модель измерений: вектор наблюдений z, матрица наблюдения H и ковариация шума измерений R. † |

**Тип результата LMX:** `HOT_NONNULL_STATIC_INLINE_void`.

```c
HOT NONNULL STATIC_INLINE void kalman_correct_uc ( kalman16_uc_t * kf , kalman16_observation_t * kfm )
```

**Нативный результат:** `HOT NONNULL STATIC_INLINE void`.

**Форма вызова [`kalman_correct_uc`](../math.lm2#L1699):**

```lm2
math.filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
```

**Реализация в заголовке:** [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [LMX adapter: math.lm2:1690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1690)

Источник: [fixkalman.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-545) · [LMX adapter: math.lm2:1690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1690) · [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [LMX adapter: math.lm2:1690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1690)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_01542b26020b10d1"></a>
## `kalman_cpredict_P_uc`

Выполняет этап обновления/прогнозирования в непрерывном времени только для ковариационной матрицы состояния с интегрированием.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |
| `deltaT` | `fix16_t` | [in] Разница во времени (секунды) |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_P_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_cpredict_P_uc`](../math.lm2#L1595):**

```lm2
math.filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

см.: kalman_predict_uc
см.: kalman_predict_P_tuned_uc

</details>

**Реализация C:** [fixkalman.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-552)

Источник: [fixkalman.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-546) · [fixkalman.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-432) · [LMX adapter: math.lm2:1587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1587) · [fixkalman.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-441) · [LMX adapter: math.lm2:1587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1587)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_e595a5d704518d8c"></a>
## `kalman_cpredict_uc`

Выполняет этап обновления/прогнозирования времени непрерывного фильтра с интеграцией.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |
| `deltaT` | `fix16_t` | [in] Разница во времени (секунды)  Этот вызов предполагает, что входная ковариация и переменные уже установлены в structure фильтра. |

**Тип результата LMX:** `NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_cpredict_uc ( kalman16_uc_t * kf , register fix16_t deltaT )
```

**Нативный результат:** `NONNULL EXTERN_INLINE_KALMAN void`.

**Форма вызова [`kalman_cpredict_uc`](../math.lm2#L1671):**

```lm2
math.filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P

</details>

**Реализация в заголовке:** [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [LMX adapter: math.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1662)

Источник: [fixkalman.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-485) · [LMX adapter: math.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1662) · [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [LMX adapter: math.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1662)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_faeecec4531fbf91"></a>
## `kalman_cpredict_x_uc`

Выполняет этап обновления/прогнозирования времени только вектора состояния с интегрированием.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |
| `deltaT` | `fix16_t` | [in] Разница во времени (секунды) |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_x_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_cpredict_x_uc`](../math.lm2#L1602):**

```lm2
math.filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выполняет шаг обновления/прогнозирования времени только вектора состояния.

см.: kalman_predict_uc
см.: kalman_predict_tuned_uc

</details>

**Реализация C:** [fixkalman.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-459)

Источник: [fixkalman.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-454) · [fixkalman.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-411) · [LMX adapter: math.lm2:1587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1587) · [fixkalman.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-420) · [LMX adapter: math.lm2:1587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1587)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_803c25066ae04fc5"></a>
## `kalman_filter_initialize`

Инициализирует фильтр Калмана

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_t` | [in] structure фильтра Калмана для инициализации. |
| `num_states` | `uint_fast8_t` | [in] Количество переменных состояния |
| `num_inputs` | `uint_fast8_t` | [in] Количество входных переменных |

**Тип результата LMX:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize ( kalman16_t * const kf , uint_fast8_t num_states , uint_fast8_t num_inputs )
```

**Нативный результат:** `COLD NONNULL void`.

**Форма вызова [`kalman_filter_initialize`](../math.lm2#L1582):**

```lm2
math.filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
```

**Реализация C:** [fixkalman.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-297)

Источник: [fixkalman.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-158) · [LMX adapter: math.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1573) · [fixkalman.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-165) · [LMX adapter: math.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1573)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_406ef932083b3559"></a>
## `kalman_filter_initialize_uc`

Инициализирует фильтр Калмана

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] structure фильтра Калмана для инициализации. |
| `num_states` | `uint_fast8_t` | [in] Количество переменных состояния |

**Тип результата LMX:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize_uc ( kalman16_uc_t * const kf , uint_fast8_t num_states )
```

**Нативный результат:** `COLD NONNULL void`.

**Форма вызова [`kalman_filter_initialize_uc`](../math.lm2#L1628):**

```lm2
math.filter\fixkalman\kalman_filter_initialize_uc(input_kf input_num_states)
```

<a id="worked-capi_406ef932083b3559"></a>
**Пример на LMX · `kalman_filter_initialize_uc`**

Вызовем `kalman_filter_initialize_uc` только при изменении настроек.

```lm2
if: settingsChanged
    math.filter\fixkalman\kalman_filter_initialize_uc(kf num_states)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация C:** [fixkalman.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-350)

Источник: [fixkalman.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-393) · [LMX adapter: math.lm2:1620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1620) · [fixkalman.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-399) · [LMX adapter: math.lm2:1620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1620)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_5cac032959d295bc"></a>
## `kalman_get_input_covariance`

Получает pointer на входную ковариационную матрицу P.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_covariance ( kalman16_t * kf )
```

**Результат:** Входная ковариационная матрица.

**Форма вызова [`kalman_get_input_covariance`](../math.lm2#L1751):**

```lm2
math.filter\fixkalman\kalman_get_input_covariance(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

Источник: [fixkalman.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-327) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_0be482e1702e9ed3"></a>
## `kalman_get_input_transition`

Получает pointer на входную матрицу перехода B.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_transition ( kalman16_t * kf )
```

**Результат:** Входная матрица перехода B.

**Форма вызова [`kalman_get_input_transition`](../math.lm2#L1758):**

```lm2
math.filter\fixkalman\kalman_get_input_transition(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

Источник: [fixkalman.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-316) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_dc9d63e9766d5445"></a>
## `kalman_get_input_vector`

Получает pointer на входной вектор u.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_vector ( kalman16_t * kf )
```

**Результат:** Входной вектор u.

**Форма вызова [`kalman_get_input_vector`](../math.lm2#L1765):**

```lm2
math.filter\fixkalman\kalman_get_input_vector(input_kf)
```

<a id="worked-capi_dc9d63e9766d5445"></a>
**Пример на LMX · `kalman_get_input_vector`**

Сохраним адрес, возвращённый `kalman_get_input_vector`, и проверим его перед обращением к данным.

```lm2
address :@math.filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16 math.filter\fixkalman\kalman_get_input_vector(kf)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

Источник: [fixkalman.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-305) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_eb3263a178f10571"></a>
## `kalman_get_observation_process_noise`

Получает pointer на матрицу шума процесса R.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] Измерительная structure фильтра Калмана. |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_process_noise ( kalman16_observation_t * kfm )
```

**Результат:** Матрица шума процесса R.

**Форма вызова [`kalman_get_observation_process_noise`](../math.lm2#L1711):**

```lm2
math.filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
```

**Реализация в заголовке:** [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [LMX adapter: math.lm2:1704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704)

Источник: [fixkalman.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-376) · [LMX adapter: math.lm2:1704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704) · [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [LMX adapter: math.lm2:1704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_5db71cdc219d6f46"></a>
## `kalman_get_observation_transformation`

Получает pointer на матрицу преобразования измерений H.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] Измерительная structure фильтра Калмана. |

**Тип результата LMX:** `@RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_transformation ( kalman16_observation_t * kfm )
```

**Результат:** Матрица преобразования измерений H.

**Форма вызова [`kalman_get_observation_transformation`](../math.lm2#L1729):**

```lm2
math.filter\fixkalman\kalman_get_observation_transformation(input_kfm)
```

**Реализация в заголовке:** [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [LMX adapter: math.lm2:1722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1722)

Источник: [fixkalman.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-365) · [LMX adapter: math.lm2:1722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1722) · [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [LMX adapter: math.lm2:1722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1722)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_50c7ac983bcc3772"></a>
## `kalman_get_observation_vector`

Получает pointer на вектор измерения z.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] Измерительная structure фильтра Калмана. |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_vector ( kalman16_observation_t * kfm )
```

**Результат:** Вектор измерения z.

**Форма вызова [`kalman_get_observation_vector`](../math.lm2#L1718):**

```lm2
math.filter\fixkalman\kalman_get_observation_vector(input_kfm)
```

**Реализация в заголовке:** [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [LMX adapter: math.lm2:1704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704)

Источник: [fixkalman.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-354) · [LMX adapter: math.lm2:1704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704) · [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [LMX adapter: math.lm2:1704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_91cfaad17e702608"></a>
## `kalman_get_state_transition`

Получает pointer на матрицу перехода состояний A.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition ( kalman16_t * kf )
```

**Результат:** Матрица перехода состояний А.

**Форма вызова [`kalman_get_state_transition`](../math.lm2#L1772):**

```lm2
math.filter\fixkalman\kalman_get_state_transition(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

Источник: [fixkalman.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-283) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_9bd284fa14da9058"></a>
## `kalman_get_state_transition_uc`

Получает pointer на матрицу перехода состояний A.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition_uc ( kalman16_uc_t * kf )
```

**Результат:** Матрица перехода состояний А.

**Форма вызова [`kalman_get_state_transition_uc`](../math.lm2#L1812):**

```lm2
math.filter\fixkalman\kalman_get_state_transition_uc(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [LMX adapter: math.lm2:1805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805)

Источник: [fixkalman.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-567) · [LMX adapter: math.lm2:1805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805) · [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [LMX adapter: math.lm2:1805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_a9346de9013bf90a"></a>
## `kalman_get_state_vector`

Получает pointer на вектор состояния x.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector ( kalman16_t * kf )
```

**Результат:** Вектор состояния x.

**Форма вызова [`kalman_get_state_vector`](../math.lm2#L1779):**

```lm2
math.filter\fixkalman\kalman_get_state_vector(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

Источник: [fixkalman.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-272) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [LMX adapter: math.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_5a3c64675543ae11"></a>
## `kalman_get_state_vector_uc`

Получает pointer на вектор состояния x.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector_uc ( kalman16_uc_t * kf )
```

**Результат:** Вектор состояния x.

**Форма вызова [`kalman_get_state_vector_uc`](../math.lm2#L1819):**

```lm2
math.filter\fixkalman\kalman_get_state_vector_uc(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [LMX adapter: math.lm2:1805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805)

Источник: [fixkalman.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-556) · [LMX adapter: math.lm2:1805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805) · [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [LMX adapter: math.lm2:1805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_d2e869bc22b8ffa1"></a>
## `kalman_get_system_covariance`

Получает pointer на ковариационную матрицу системы P.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance ( kalman16_t * kf )
```

**Результат:** Ковариационная матрица системы.

**Форма вызова [`kalman_get_system_covariance`](../math.lm2#L1790):**

```lm2
math.filter\fixkalman\kalman_get_system_covariance(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [LMX adapter: math.lm2:1783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1783)

Источник: [fixkalman.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-294) · [LMX adapter: math.lm2:1783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1783) · [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [LMX adapter: math.lm2:1783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1783)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_479e4bfcdc8e514b"></a>
## `kalman_get_system_covariance_uc`

Получает pointer на ковариационную матрицу системы P.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance_uc ( kalman16_uc_t * kf )
```

**Результат:** Ковариационная матрица системы.

**Форма вызова [`kalman_get_system_covariance_uc`](../math.lm2#L1830):**

```lm2
math.filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [LMX adapter: math.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823)

Источник: [fixkalman.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-578) · [LMX adapter: math.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823) · [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [LMX adapter: math.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_be261444cb0a1ffa"></a>
## `kalman_get_system_process_noise_uc`

Получает pointer на вектор шума системного процесса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_process_noise_uc ( kalman16_uc_t * kf )
```

**Результат:** Вектор шума процесса.

**Форма вызова [`kalman_get_system_process_noise_uc`](../math.lm2#L1837):**

```lm2
math.filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [LMX adapter: math.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823)

Источник: [fixkalman.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-589) · [LMX adapter: math.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823) · [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [LMX adapter: math.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_56542ba728e14748"></a>
## `kalman_observation_initialize`

Устанавливает вектор измерения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kfm` | `const: @kalman16_observation_t` | [in] structure измерения фильтра Калмана для инициализации |
| `num_states` | `uint_fast8_t` | [in] Количество состояний |
| `num_observations` | `uint_fast8_t` | [in] Количество наблюдений |

**Тип результата LMX:** `COLD_LEAF_NONNULL_void`.

```c
COLD LEAF NONNULL void kalman_observation_initialize ( kalman16_observation_t * const kfm , uint_fast8_t num_states , uint_fast8_t num_observations )
```

**Нативный результат:** `COLD LEAF NONNULL void`.

**Форма вызова [`kalman_observation_initialize`](../math.lm2#L1554):**

```lm2
math.filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
```

**Реализация C:** [fixkalman.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-381)

Источник: [fixkalman.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-344) · [LMX adapter: math.lm2:1545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1545) · [fixkalman.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-351) · [LMX adapter: math.lm2:1545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1545)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_22b5f42230814278"></a>
## `kalman_predict`

Выполняет этап обновления/прогноза времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict ( kalman16_t * kf )
```

**Нативный результат:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

**Форма вызова [`kalman_predict`](../math.lm2#L1740):**

```lm2
math.filter\fixkalman\kalman_predict(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P

</details>

**Реализация в заголовке:** [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [LMX adapter: math.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1734)

Источник: [fixkalman.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-201) · [LMX adapter: math.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1734) · [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [LMX adapter: math.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1734)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_ec6b25e2fc8d4eb2"></a>
## `kalman_predict_P`

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_t` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P ( register kalman16_t * const kf )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_predict_P`](../math.lm2#L1517):**

```lm2
math.filter\fixkalman\kalman_predict_P(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict
см.: kalman_predict_P_tuned

</details>

**Реализация C:** [fixkalman.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-489)

Источник: [fixkalman.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-177) · [LMX adapter: math.lm2:1511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1511) · [fixkalman.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-185) · [LMX adapter: math.lm2:1511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1511)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_d6ec0fc5b0c5f488"></a>
## `kalman_predict_P_tuned`

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_t` | [in] structure фильтра Калмана для прогнозирования. |
| `lambda` | `fix16_t` | Коэффициент настройки неопределённости в (0, 1]; прогноз делит распространённую ковариацию на квадрат lambda. † |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned ( register kalman16_t * const kf , fix16_t lambda )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_predict_P_tuned`](../math.lm2#L1568):**

```lm2
math.filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_tuned
см.: kalman_predict_P

</details>

**Реализация C:** [fixkalman.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-580)

Источник: [fixkalman.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-575) · [fixkalman.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-189) · [LMX adapter: math.lm2:1559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1559) · [fixkalman.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-197) · [LMX adapter: math.lm2:1559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1559)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_cdb11c268f1cc102"></a>
## `kalman_predict_P_tuned_uc`

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |
| `lambda` | `fix16_t` | Коэффициент настройки неопределённости в (0, 1]; прогноз делит распространённую ковариацию на квадрат lambda. † |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned_uc ( register kalman16_uc_t * const kf , fix16_t lambda )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_predict_P_tuned_uc`](../math.lm2#L1615):**

```lm2
math.filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_tuned_uc
см.: kalman_predict_P_uc

</details>

**Реализация C:** [fixkalman.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-637)

Источник: [fixkalman.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-632) · [fixkalman.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-445) · [LMX adapter: math.lm2:1606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1606) · [fixkalman.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-453) · [LMX adapter: math.lm2:1606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1606)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_6f6c1cb8184367ef"></a>
## `kalman_predict_P_uc`

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_uc ( register kalman16_uc_t * const kf )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_predict_P_uc`](../math.lm2#L1534):**

```lm2
math.filter\fixkalman\kalman_predict_P_uc(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_uc
см.: kalman_predict_P_tuned_uc

</details>

**Реализация C:** [fixkalman.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-529)

Источник: [fixkalman.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-422) · [LMX adapter: math.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1528) · [fixkalman.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-430) · [LMX adapter: math.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1528)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_3a8b7361528ed6cb"></a>
## `kalman_predict_tuned`

Выполняет этап обновления/прогноза времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана для прогнозирования. |
| `lambda` | `fix16_t` | [in] Лямбда-фактор (`0` < {`lambda`} <= `1`) для принудительного снижения достоверности прогноза. Меньшие значения означают большую неопределенность.  Этот вызов предполагает, что входная ковариация и переменные уже установлены в structure фильтра. |

**Тип результата LMX:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned ( kalman16_t * kf , fix16_t lambda )
```

**Нативный результат:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

**Форма вызова [`kalman_predict_tuned`](../math.lm2#L1643):**

```lm2
math.filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P_tuned

</details>

**Реализация в заголовке:** [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [LMX adapter: math.lm2:1633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1633)

Источник: [fixkalman.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-231) · [LMX adapter: math.lm2:1633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1633) · [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [LMX adapter: math.lm2:1633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1633)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_8e2230a35053dee4"></a>
## `kalman_predict_tuned_uc`

Выполняет этап обновления/прогноза времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |
| `lambda` | `fix16_t` | [in] Лямбда-фактор (`0` < {`lambda`} <= `1`) для принудительного снижения достоверности прогноза. Меньшие значения означают большую неопределенность.  Этот вызов предполагает, что входная ковариация и переменные уже установлены в structure фильтра. |

**Тип результата LMX:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned_uc ( kalman16_uc_t * kf , fix16_t lambda )
```

**Нативный результат:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

**Форма вызова [`kalman_predict_tuned_uc`](../math.lm2#L1685):**

```lm2
math.filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P_tuned

</details>

**Реализация в заголовке:** [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [LMX adapter: math.lm2:1675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1675)

Источник: [fixkalman.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-515) · [LMX adapter: math.lm2:1675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1675) · [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [LMX adapter: math.lm2:1675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1675)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_c4ea6901ad8e7cbc"></a>
## `kalman_predict_uc`

Выполняет этап обновления/прогноза времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_predict_uc ( kalman16_uc_t * kf )
```

**Нативный результат:** `NONNULL EXTERN_INLINE_KALMAN void`.

**Форма вызова [`kalman_predict_uc`](../math.lm2#L1801):**

```lm2
math.filter\fixkalman\kalman_predict_uc(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P

</details>

**Реализация в заголовке:** [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [LMX adapter: math.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1795)

Источник: [fixkalman.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-457) · [LMX adapter: math.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1795) · [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [LMX adapter: math.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1795)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_1f78aa14d54ea612"></a>
## `kalman_predict_x`

Выполняет шаг обновления/прогнозирования времени только вектора состояния.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_t` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x ( register kalman16_t * const kf )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_predict_x`](../math.lm2#L1523):**

```lm2
math.filter\fixkalman\kalman_predict_x(input_kf)
```

<a id="worked-capi_1f78aa14d54ea612"></a>
**Пример на LMX · `kalman_predict_x`**

Посчитаем вызовы `kalman_predict_x` при обработке очередного элемента.

```lm2
if: hasItem
    math.filter\fixkalman\kalman_predict_x(kf)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict
см.: kalman_predict_tuned

</details>

**Реализация C:** [fixkalman.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-406)

Источник: [fixkalman.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-167) · [LMX adapter: math.lm2:1511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1511) · [fixkalman.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-175) · [LMX adapter: math.lm2:1511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1511)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)


<a id="method-capi_9b3683e32df50868"></a>
## `kalman_predict_x_uc`

Выполняет шаг обновления/прогнозирования времени только вектора состояния.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `const: @kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x_uc ( register kalman16_uc_t * const kf )
```

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_predict_x_uc`](../math.lm2#L1540):**

```lm2
math.filter\fixkalman\kalman_predict_x_uc(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_uc
см.: kalman_predict_tuned_uc

</details>

**Реализация C:** [fixkalman.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-439)

Источник: [fixkalman.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-401) · [LMX adapter: math.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1528) · [fixkalman.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-409) · [LMX adapter: math.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1528)

[По теме: Как sensor fusion объединяет измерения в оценку состояния](../../../../html/read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)
