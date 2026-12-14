# control_extra:fixkalman — справка по методам

Закреплённая версия исходников: `snapshot fda184f12e42`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `kalman_get_state_vector`

Фильтр Калмана хранит оценку двух величин, например положения и скорости. После инициализации обе оценки равны нулю.

```lm2
CurrentEstimate:
    filter :@math\filter\fixkalman\kalman16_t
    return: @math\filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16
    run:
        return: math\filter\fixkalman\kalman_get_state_vector(filter)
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

**Форма вызова [`kalman_correct`](../math.lm2#L1658):**

```lm2
math\filter\fixkalman\kalman_correct(input_kf input_kfm)
```

**Реализация C:** [fixkalman.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-680)

Источник: [fixkalman.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-675) · [fixkalman.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1649) · [fixkalman.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1649)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:268 (fixkalman: kalman_correct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:1649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1649)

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
        filter :math\filter\fixkalman\kalman16_t
        observation :math\filter\fixkalman\kalman16_observation_t
        math\filter\kalman_filter_initialize(@filter 1 0)
        math\filter\kalman_observation_initialize(@observation 1 1)
        filter\x\data[0][0] := 10 * LibFixMathNative\one()
        filter\P\data[0][0] := 4 * LibFixMathNative\one()
        observation\z\data[0][0] := 14 * LibFixMathNative\one()
        observation\H\data[0][0] := LibFixMathNative\one()
        observation\R\data[0][0] := 4 * LibFixMathNative\one()
        math\filter\kalman_correct(@filter @observation)
        Standard\assert(filter\x\errors = 0 && filter\P\errors = 0)
        Standard\assert(math\fabs(number\fixed\fix16_to_dbl(filter\x\data[0][0]) - 12) < 0.001)
        Standard\assert(math\fabs(number\fixed\fix16_to_dbl(filter\P\data[0][0]) - 2) < 0.001)
        Standard\puts("Kalman estimate = 12; variance = 2")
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

**Форма вызова [`kalman_correct_uc`](../math.lm2#L1700):**

```lm2
math\filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
```

**Реализация в заголовке:** [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [Адаптер LMX: math.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1691)

Источник: [fixkalman.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-545) · [Адаптер LMX: math.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1691) · [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [Адаптер LMX: math.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1691)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:550 (fixkalman: kalman_correct_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [Адаптер LMX: math.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1691)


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

**Форма вызова [`kalman_cpredict_P_uc`](../math.lm2#L1596):**

```lm2
math\filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

см.: kalman_predict_uc
см.: kalman_predict_P_tuned_uc

</details>

**Реализация C:** [fixkalman.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-552)

Источник: [fixkalman.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-546) · [fixkalman.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-432) · [Адаптер LMX: math.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1588) · [fixkalman.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-441) · [Адаптер LMX: math.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1588)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:441 (fixkalman: kalman_cpredict_P_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-441) · [Адаптер LMX: math.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1588)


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

**Форма вызова [`kalman_cpredict_uc`](../math.lm2#L1672):**

```lm2
math\filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P

</details>

**Реализация в заголовке:** [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1663)

Источник: [fixkalman.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-485) · [Адаптер LMX: math.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1663) · [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1663)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:496 (fixkalman: kalman_cpredict_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1663)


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

**Форма вызова [`kalman_cpredict_x_uc`](../math.lm2#L1603):**

```lm2
math\filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выполняет шаг обновления/прогнозирования времени только вектора состояния.

см.: kalman_predict_uc
см.: kalman_predict_tuned_uc

</details>

**Реализация C:** [fixkalman.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-459)

Источник: [fixkalman.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-454) · [fixkalman.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-411) · [Адаптер LMX: math.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1588) · [fixkalman.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1588)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:420 (fixkalman: kalman_cpredict_x_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1588)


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

**Форма вызова [`kalman_filter_initialize`](../math.lm2#L1583):**

```lm2
math\filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
```

**Реализация C:** [fixkalman.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-297)

Источник: [fixkalman.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:1574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1574) · [fixkalman.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:1574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1574)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:165 (fixkalman: kalman_filter_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:1574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1574)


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

**Форма вызова [`kalman_filter_initialize_uc`](../math.lm2#L1629):**

```lm2
math\filter\fixkalman\kalman_filter_initialize_uc(input_kf input_num_states)
```

<a id="worked-capi_406ef932083b3559"></a>
**Пример на LMX · `kalman_filter_initialize_uc`**

Вызовем `kalman_filter_initialize_uc` только при изменении настроек.

```lm2
if: settingsChanged
    math\filter\fixkalman\kalman_filter_initialize_uc(kf num_states)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация C:** [fixkalman.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-350)

Источник: [fixkalman.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-393) · [Адаптер LMX: math.lm2:1621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1621) · [fixkalman.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-399) · [Адаптер LMX: math.lm2:1621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1621)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:399 (fixkalman: kalman_filter_initialize_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-399) · [Адаптер LMX: math.lm2:1621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1621)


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

**Форма вызова [`kalman_get_input_covariance`](../math.lm2#L1752):**

```lm2
math\filter\fixkalman\kalman_get_input_covariance(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

Источник: [fixkalman.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-327) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745) · [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:333 (fixkalman: kalman_get_input_covariance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)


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

**Форма вызова [`kalman_get_input_transition`](../math.lm2#L1759):**

```lm2
math\filter\fixkalman\kalman_get_input_transition(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

Источник: [fixkalman.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745) · [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:322 (fixkalman: kalman_get_input_transition)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)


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

**Форма вызова [`kalman_get_input_vector`](../math.lm2#L1766):**

```lm2
math\filter\fixkalman\kalman_get_input_vector(input_kf)
```

<a id="worked-capi_dc9d63e9766d5445"></a>
**Пример на LMX · `kalman_get_input_vector`**

Сохраним адрес, возвращённый `kalman_get_input_vector`, и проверим его перед обращением к данным.

```lm2
address :@math\filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16 math\filter\fixkalman\kalman_get_input_vector(kf)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

Источник: [fixkalman.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745) · [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:311 (fixkalman: kalman_get_input_vector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)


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

**Форма вызова [`kalman_get_observation_process_noise`](../math.lm2#L1712):**

```lm2
math\filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
```

**Реализация в заголовке:** [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [Адаптер LMX: math.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1705)

Источник: [fixkalman.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1705) · [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [Адаптер LMX: math.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1705)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:382 (fixkalman: kalman_get_observation_process_noise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [Адаптер LMX: math.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1705)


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

**Форма вызова [`kalman_get_observation_transformation`](../math.lm2#L1730):**

```lm2
math\filter\fixkalman\kalman_get_observation_transformation(input_kfm)
```

**Реализация в заголовке:** [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1723)

Источник: [fixkalman.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-365) · [Адаптер LMX: math.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1723) · [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1723)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:371 (fixkalman: kalman_get_observation_transformation)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1723)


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

**Форма вызова [`kalman_get_observation_vector`](../math.lm2#L1719):**

```lm2
math\filter\fixkalman\kalman_get_observation_vector(input_kfm)
```

**Реализация в заголовке:** [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [Адаптер LMX: math.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1705)

Источник: [fixkalman.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-354) · [Адаптер LMX: math.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1705) · [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [Адаптер LMX: math.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1705)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:360 (fixkalman: kalman_get_observation_vector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [Адаптер LMX: math.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1705)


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

**Форма вызова [`kalman_get_state_transition`](../math.lm2#L1773):**

```lm2
math\filter\fixkalman\kalman_get_state_transition(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

Источник: [fixkalman.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745) · [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:289 (fixkalman: kalman_get_state_transition)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)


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

**Форма вызова [`kalman_get_state_transition_uc`](../math.lm2#L1813):**

```lm2
math\filter\fixkalman\kalman_get_state_transition_uc(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1806)

Источник: [fixkalman.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-567) · [Адаптер LMX: math.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1806) · [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1806)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:573 (fixkalman: kalman_get_state_transition_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1806)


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

**Форма вызова [`kalman_get_state_vector`](../math.lm2#L1780):**

```lm2
math\filter\fixkalman\kalman_get_state_vector(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

Источник: [fixkalman.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745) · [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:278 (fixkalman: kalman_get_state_vector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:1745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1745)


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

**Форма вызова [`kalman_get_state_vector_uc`](../math.lm2#L1820):**

```lm2
math\filter\fixkalman\kalman_get_state_vector_uc(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [Адаптер LMX: math.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1806)

Источник: [fixkalman.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-556) · [Адаптер LMX: math.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1806) · [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [Адаптер LMX: math.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1806)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:562 (fixkalman: kalman_get_state_vector_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [Адаптер LMX: math.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1806)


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

**Форма вызова [`kalman_get_system_covariance`](../math.lm2#L1791):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:1784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1784)

Источник: [fixkalman.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:1784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1784) · [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:1784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1784)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:300 (fixkalman: kalman_get_system_covariance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:1784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1784)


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

**Форма вызова [`kalman_get_system_covariance_uc`](../math.lm2#L1831):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [Адаптер LMX: math.lm2:1824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1824)

Источник: [fixkalman.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-578) · [Адаптер LMX: math.lm2:1824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1824) · [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [Адаптер LMX: math.lm2:1824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1824)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:584 (fixkalman: kalman_get_system_covariance_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [Адаптер LMX: math.lm2:1824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1824)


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

**Форма вызова [`kalman_get_system_process_noise_uc`](../math.lm2#L1838):**

```lm2
math\filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
```

**Реализация в заголовке:** [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:1824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1824)

Источник: [fixkalman.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-589) · [Адаптер LMX: math.lm2:1824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1824) · [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:1824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1824)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:595 (fixkalman: kalman_get_system_process_noise_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:1824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1824)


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

**Форма вызова [`kalman_observation_initialize`](../math.lm2#L1555):**

```lm2
math\filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
```

**Реализация C:** [fixkalman.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-381)

Источник: [fixkalman.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-344) · [Адаптер LMX: math.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1546) · [fixkalman.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-351) · [Адаптер LMX: math.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1546)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:351 (fixkalman: kalman_observation_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-351) · [Адаптер LMX: math.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1546)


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

**Форма вызова [`kalman_predict`](../math.lm2#L1741):**

```lm2
math\filter\fixkalman\kalman_predict(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P

</details>

**Реализация в заголовке:** [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:1735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1735)

Источник: [fixkalman.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:1735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1735) · [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:1735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1735)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:212 (fixkalman: kalman_predict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:1735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1735)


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

**Форма вызова [`kalman_predict_P`](../math.lm2#L1518):**

```lm2
math\filter\fixkalman\kalman_predict_P(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict
см.: kalman_predict_P_tuned

</details>

**Реализация C:** [fixkalman.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-489)

Источник: [fixkalman.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:1512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1512) · [fixkalman.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:1512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1512)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:185 (fixkalman: kalman_predict_P)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:1512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1512)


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

**Форма вызова [`kalman_predict_P_tuned`](../math.lm2#L1569):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_tuned
см.: kalman_predict_P

</details>

**Реализация C:** [fixkalman.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-580)

Источник: [fixkalman.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-575) · [fixkalman.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1560) · [fixkalman.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1560)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:197 (fixkalman: kalman_predict_P_tuned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1560)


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

**Форма вызова [`kalman_predict_P_tuned_uc`](../math.lm2#L1616):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_tuned_uc
см.: kalman_predict_P_uc

</details>

**Реализация C:** [fixkalman.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-637)

Источник: [fixkalman.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-632) · [fixkalman.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-445) · [Адаптер LMX: math.lm2:1607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1607) · [fixkalman.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-453) · [Адаптер LMX: math.lm2:1607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1607)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:453 (fixkalman: kalman_predict_P_tuned_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-453) · [Адаптер LMX: math.lm2:1607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1607)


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

**Форма вызова [`kalman_predict_P_uc`](../math.lm2#L1535):**

```lm2
math\filter\fixkalman\kalman_predict_P_uc(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_uc
см.: kalman_predict_P_tuned_uc

</details>

**Реализация C:** [fixkalman.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-529)

Источник: [fixkalman.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-422) · [Адаптер LMX: math.lm2:1529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1529) · [fixkalman.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:1529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1529)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:430 (fixkalman: kalman_predict_P_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:1529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1529)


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

**Форма вызова [`kalman_predict_tuned`](../math.lm2#L1644):**

```lm2
math\filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P_tuned

</details>

**Реализация в заголовке:** [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1634)

Источник: [fixkalman.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1634) · [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1634)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:242 (fixkalman: kalman_predict_tuned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1634)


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

**Форма вызова [`kalman_predict_tuned_uc`](../math.lm2#L1686):**

```lm2
math\filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P_tuned

</details>

**Реализация в заголовке:** [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [Адаптер LMX: math.lm2:1676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1676)

Источник: [fixkalman.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-515) · [Адаптер LMX: math.lm2:1676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1676) · [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [Адаптер LMX: math.lm2:1676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1676)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:526 (fixkalman: kalman_predict_tuned_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [Адаптер LMX: math.lm2:1676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1676)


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

**Форма вызова [`kalman_predict_uc`](../math.lm2#L1802):**

```lm2
math\filter\fixkalman\kalman_predict_uc(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_x
см.: kalman_predict_P

</details>

**Реализация в заголовке:** [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [Адаптер LMX: math.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1796)

Источник: [fixkalman.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-457) · [Адаптер LMX: math.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1796) · [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [Адаптер LMX: math.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1796)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:468 (fixkalman: kalman_predict_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [Адаптер LMX: math.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1796)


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

**Форма вызова [`kalman_predict_x`](../math.lm2#L1524):**

```lm2
math\filter\fixkalman\kalman_predict_x(input_kf)
```

<a id="worked-capi_1f78aa14d54ea612"></a>
**Пример на LMX · `kalman_predict_x`**

Посчитаем вызовы `kalman_predict_x` при обработке очередного элемента.

```lm2
if: hasItem
    math\filter\fixkalman\kalman_predict_x(kf)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict
см.: kalman_predict_tuned

</details>

**Реализация C:** [fixkalman.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-406)

Источник: [fixkalman.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:1512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1512) · [fixkalman.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:1512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1512)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:175 (fixkalman: kalman_predict_x)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:1512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1512)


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

**Форма вызова [`kalman_predict_x_uc`](../math.lm2#L1541):**

```lm2
math\filter\fixkalman\kalman_predict_x_uc(input_kf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: kalman_predict_uc
см.: kalman_predict_tuned_uc

</details>

**Реализация C:** [fixkalman.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-439)

Источник: [fixkalman.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-401) · [Адаптер LMX: math.lm2:1529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1529) · [fixkalman.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-409) · [Адаптер LMX: math.lm2:1529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1529)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:409 (fixkalman: kalman_predict_x_uc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-409) · [Адаптер LMX: math.lm2:1529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1529)
