# control_extra:fixkalman — справка по методам

Закреплённая версия исходников: `snapshot fda184f12e42`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_8740c90190cacdde"></a>
## `kalman_correct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] Исправляемая structure фильтра Калмана. |
| `kfm` | `@kalman16_observation_t` | Модель измерений: вектор наблюдений z, матрица наблюдения H и ковариация шума измерений R. † |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_correct ( kalman16_t * kf , kalman16_observation_t * kfm )
```

Выполняет этап обновления измерений.

**Нативный результат:** `HOT NONNULL void`.

**Форма вызова [`kalman_correct`](../math.lm2#L1750):**

```lm2
math\filter\fixkalman\kalman_correct(input_kf input_kfm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-680)

Источник: [fixkalman.c:675](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L675) · [fixkalman.h:263](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L263) · [fixkalman.h:268](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L268)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_correct](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L268)


<a id="method-capi_76a11ec9c25b371d"></a>
## `kalman_correct_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] Исправляемая structure фильтра Калмана. |
| `kfm` | `@kalman16_observation_t` | Модель измерений: вектор наблюдений z, матрица наблюдения H и ковариация шума измерений R. † |

**Тип результата LMX:** `HOT_NONNULL_STATIC_INLINE_void`.

```c
HOT NONNULL STATIC_INLINE void kalman_correct_uc ( kalman16_uc_t * kf , kalman16_observation_t * kfm )
```

Выполняет этап обновления измерений.

**Нативный результат:** `HOT NONNULL STATIC_INLINE void`.

**Форма вызова [`kalman_correct_uc`](../math.lm2#L1791):**

```lm2
math\filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550)

Источник: [fixkalman.h:545](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L545) · [fixkalman.h:550](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_correct_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L550)


<a id="method-capi_01542b26020b10d1"></a>
## `kalman_cpredict_P_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] structure фильтра Калмана для прогнозирования. |
| `deltaT` | `fix16_t` | [in] Разница во времени (секунды) |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_P_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

Выполняет этап обновления/прогнозирования в непрерывном времени только для ковариационной матрицы состояния с интегрированием.

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

**Нативный результат:** `HOT NONNULL void`.

см.: kalman_predict_uc
см.: kalman_predict_P_tuned_uc

**Форма вызова [`kalman_cpredict_P_uc`](../math.lm2#L1690):**

```lm2
math\filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-552)

Источник: [fixkalman.c:546](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L546) · [fixkalman.h:432](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L432) · [fixkalman.h:441](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L441)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_cpredict_P_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L441)


<a id="method-capi_e595a5d704518d8c"></a>
## `kalman_cpredict_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |
| `deltaT` | `fix16_t` | [in] Разница во времени (секунды)  Этот вызов предполагает, что входная ковариация и переменные уже установлены в structure фильтра. |

**Тип результата LMX:** `NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_cpredict_uc ( kalman16_uc_t * kf , register fix16_t deltaT )
```

Выполняет этап обновления/прогнозирования времени непрерывного фильтра с интеграцией.

**Нативный результат:** `NONNULL EXTERN_INLINE_KALMAN void`.

см.: kalman_predict_x
см.: kalman_predict_P

**Форма вызова [`kalman_cpredict_uc`](../math.lm2#L1764):**

```lm2
math\filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496)

Источник: [fixkalman.h:485](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L485) · [fixkalman.h:496](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_cpredict_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L496)


<a id="method-capi_faeecec4531fbf91"></a>
## `kalman_cpredict_x_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] structure фильтра Калмана для прогнозирования. |
| `deltaT` | `fix16_t` | [in] Разница во времени (секунды) |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_cpredict_x_uc ( register kalman16_uc_t * const kf , register fix16_t deltaT )
```

Выполняет этап обновления/прогнозирования времени только вектора состояния с интегрированием.

Выполняет шаг обновления/прогнозирования времени только вектора состояния.

**Нативный результат:** `HOT NONNULL void`.

см.: kalman_predict_uc
см.: kalman_predict_tuned_uc

**Форма вызова [`kalman_cpredict_x_uc`](../math.lm2#L1697):**

```lm2
math\filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-459)

Источник: [fixkalman.c:454](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L454) · [fixkalman.h:411](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L411) · [fixkalman.h:420](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L420)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_cpredict_x_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L420)


<a id="method-capi_803c25066ae04fc5"></a>
## `kalman_filter_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] structure фильтра Калмана для инициализации. |
| `num_states` | `uint_fast8_t` | [in] Количество переменных состояния |
| `num_inputs` | `uint_fast8_t` | [in] Количество входных переменных |

**Тип результата LMX:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize ( kalman16_t * const kf , uint_fast8_t num_states , uint_fast8_t num_inputs )
```

Инициализирует фильтр Калмана

**Нативный результат:** `COLD NONNULL void`.

**Форма вызова [`kalman_filter_initialize`](../math.lm2#L1677):**

```lm2
math\filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-297)

Источник: [fixkalman.h:158](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L158) · [fixkalman.h:165](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_filter_initialize](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L165)


<a id="method-capi_406ef932083b3559"></a>
## `kalman_filter_initialize_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] structure фильтра Калмана для инициализации. |
| `num_states` | `uint_fast8_t` | [in] Количество переменных состояния |

**Тип результата LMX:** `COLD_NONNULL_void`.

```c
COLD NONNULL void kalman_filter_initialize_uc ( kalman16_uc_t * const kf , uint_fast8_t num_states )
```

Инициализирует фильтр Калмана

**Нативный результат:** `COLD NONNULL void`.

**Форма вызова [`kalman_filter_initialize_uc`](../math.lm2#L1722):**

```lm2
math\filter\fixkalman\kalman_filter_initialize_uc(input_kf input_num_states)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-350)

Источник: [fixkalman.h:393](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L393) · [fixkalman.h:399](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_filter_initialize_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L399)


<a id="method-capi_5cac032959d295bc"></a>
## `kalman_get_input_covariance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_covariance ( kalman16_t * kf )
```

Получает pointer на входную ковариационную матрицу P.

**Результат:** Входная ковариационная матрица.

**Форма вызова [`kalman_get_input_covariance`](../math.lm2#L1843):**

```lm2
math\filter\fixkalman\kalman_get_input_covariance(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333)

Источник: [fixkalman.h:327](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L327) · [fixkalman.h:333](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_input_covariance](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L333)


<a id="method-capi_0be482e1702e9ed3"></a>
## `kalman_get_input_transition`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_transition ( kalman16_t * kf )
```

Получает pointer на входную матрицу перехода B.

**Результат:** Входная матрица перехода B.

**Форма вызова [`kalman_get_input_transition`](../math.lm2#L1850):**

```lm2
math\filter\fixkalman\kalman_get_input_transition(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322)

Источник: [fixkalman.h:316](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L316) · [fixkalman.h:322](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_input_transition](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L322)


<a id="method-capi_dc9d63e9766d5445"></a>
## `kalman_get_input_vector`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_input_vector ( kalman16_t * kf )
```

Получает pointer на входной вектор u.

**Результат:** Входной вектор u.

**Форма вызова [`kalman_get_input_vector`](../math.lm2#L1857):**

```lm2
math\filter\fixkalman\kalman_get_input_vector(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311)

Источник: [fixkalman.h:305](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L305) · [fixkalman.h:311](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_input_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L311)


<a id="method-capi_eb3263a178f10571"></a>
## `kalman_get_observation_process_noise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] Измерительная structure фильтра Калмана. |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_process_noise ( kalman16_observation_t * kfm )
```

Получает pointer на матрицу шума процесса R.

**Результат:** Матрица шума процесса R.

**Форма вызова [`kalman_get_observation_process_noise`](../math.lm2#L1803):**

```lm2
math\filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382)

Источник: [fixkalman.h:376](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L376) · [fixkalman.h:382](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_observation_process_noise](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L382)


<a id="method-capi_5db71cdc219d6f46"></a>
## `kalman_get_observation_transformation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] Измерительная structure фильтра Калмана. |

**Тип результата LMX:** `@RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_transformation ( kalman16_observation_t * kfm )
```

Получает pointer на матрицу преобразования измерений H.

**Результат:** Матрица преобразования измерений H.

**Форма вызова [`kalman_get_observation_transformation`](../math.lm2#L1821):**

```lm2
math\filter\fixkalman\kalman_get_observation_transformation(input_kfm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371)

Источник: [fixkalman.h:365](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L365) · [fixkalman.h:371](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_observation_transformation](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L371)


<a id="method-capi_50c7ac983bcc3772"></a>
## `kalman_get_observation_vector`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kfm` | `@kalman16_observation_t` | [in] Измерительная structure фильтра Калмана. |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_observation_vector ( kalman16_observation_t * kfm )
```

Получает pointer на вектор измерения z.

**Результат:** Вектор измерения z.

**Форма вызова [`kalman_get_observation_vector`](../math.lm2#L1810):**

```lm2
math\filter\fixkalman\kalman_get_observation_vector(input_kfm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360)

Источник: [fixkalman.h:354](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L354) · [fixkalman.h:360](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_observation_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L360)


<a id="method-capi_91cfaad17e702608"></a>
## `kalman_get_state_transition`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition ( kalman16_t * kf )
```

Получает pointer на матрицу перехода состояний A.

**Результат:** Матрица перехода состояний А.

**Форма вызова [`kalman_get_state_transition`](../math.lm2#L1864):**

```lm2
math\filter\fixkalman\kalman_get_state_transition(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289)

Источник: [fixkalman.h:283](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L283) · [fixkalman.h:289](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_state_transition](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L289)


<a id="method-capi_9bd284fa14da9058"></a>
## `kalman_get_state_transition_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_transition_uc ( kalman16_uc_t * kf )
```

Получает pointer на матрицу перехода состояний A.

**Результат:** Матрица перехода состояний А.

**Форма вызова [`kalman_get_state_transition_uc`](../math.lm2#L1904):**

```lm2
math\filter\fixkalman\kalman_get_state_transition_uc(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573)

Источник: [fixkalman.h:567](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L567) · [fixkalman.h:573](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_state_transition_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L573)


<a id="method-capi_a9346de9013bf90a"></a>
## `kalman_get_state_vector`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector ( kalman16_t * kf )
```

Получает pointer на вектор состояния x.

**Результат:** Вектор состояния x.

**Форма вызова [`kalman_get_state_vector`](../math.lm2#L1871):**

```lm2
math\filter\fixkalman\kalman_get_state_vector(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278)

Источник: [fixkalman.h:272](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L272) · [fixkalman.h:278](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_state_vector](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L278)


<a id="method-capi_5a3c64675543ae11"></a>
## `kalman_get_state_vector_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL HOT PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_state_vector_uc ( kalman16_uc_t * kf )
```

Получает pointer на вектор состояния x.

**Результат:** Вектор состояния x.

**Форма вызова [`kalman_get_state_vector_uc`](../math.lm2#L1911):**

```lm2
math\filter\fixkalman\kalman_get_state_vector_uc(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562)

Источник: [fixkalman.h:556](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L556) · [fixkalman.h:562](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_state_vector_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L562)


<a id="method-capi_d2e869bc22b8ffa1"></a>
## `kalman_get_system_covariance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance ( kalman16_t * kf )
```

Получает pointer на ковариационную матрицу системы P.

**Результат:** Ковариационная матрица системы.

**Форма вызова [`kalman_get_system_covariance`](../math.lm2#L1882):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300)

Источник: [fixkalman.h:294](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L294) · [fixkalman.h:300](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_system_covariance](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L300)


<a id="method-capi_479e4bfcdc8e514b"></a>
## `kalman_get_system_covariance_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_covariance_uc ( kalman16_uc_t * kf )
```

Получает pointer на ковариационную матрицу системы P.

**Результат:** Ковариационная матрица системы.

**Форма вызова [`kalman_get_system_covariance_uc`](../math.lm2#L1922):**

```lm2
math\filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584)

Источник: [fixkalman.h:578](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L578) · [fixkalman.h:584](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_system_covariance_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L584)


<a id="method-capi_be261444cb0a1ffa"></a>
## `kalman_get_system_process_noise_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана |

**Тип результата LMX:** `@LEAF_RETURNS_NONNULL_NONNULL_PURE_EXTERN_INLINE_KALMAN_mf16`.

```c
LEAF RETURNS_NONNULL NONNULL PURE EXTERN_INLINE_KALMAN mf16 * kalman_get_system_process_noise_uc ( kalman16_uc_t * kf )
```

Получает pointer на вектор шума системного процесса.

**Результат:** Вектор шума процесса.

**Форма вызова [`kalman_get_system_process_noise_uc`](../math.lm2#L1929):**

```lm2
math\filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595)

Источник: [fixkalman.h:589](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L589) · [fixkalman.h:595](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_get_system_process_noise_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L595)


<a id="method-capi_56542ba728e14748"></a>
## `kalman_observation_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kfm` | `kalman16_observation_t_ptr_const` | [in] structure измерения фильтра Калмана для инициализации |
| `num_states` | `uint_fast8_t` | [in] Количество состояний |
| `num_observations` | `uint_fast8_t` | [in] Количество наблюдений |

**Тип результата LMX:** `COLD_LEAF_NONNULL_void`.

```c
COLD LEAF NONNULL void kalman_observation_initialize ( kalman16_observation_t * const kfm , uint_fast8_t num_states , uint_fast8_t num_observations )
```

Устанавливает вектор измерения

**Нативный результат:** `COLD LEAF NONNULL void`.

**Форма вызова [`kalman_observation_initialize`](../math.lm2#L1649):**

```lm2
math\filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-381)

Источник: [fixkalman.h:344](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L344) · [fixkalman.h:351](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_observation_initialize](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L351)


<a id="method-capi_22b5f42230814278"></a>
## `kalman_predict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict ( kalman16_t * kf )
```

Выполняет этап обновления/прогноза времени.

**Нативный результат:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

см.: kalman_predict_x
см.: kalman_predict_P

**Форма вызова [`kalman_predict`](../math.lm2#L1832):**

```lm2
math\filter\fixkalman\kalman_predict(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212)

Источник: [fixkalman.h:201](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L201) · [fixkalman.h:212](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L212)


<a id="method-capi_ec6b25e2fc8d4eb2"></a>
## `kalman_predict_P`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P ( register kalman16_t * const kf )
```

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

**Нативный результат:** `HOT NONNULL void`.

см.: kalman_predict
см.: kalman_predict_P_tuned

**Форма вызова [`kalman_predict_P`](../math.lm2#L1591):**

```lm2
math\filter\fixkalman\kalman_predict_P(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-489)

Источник: [fixkalman.h:177](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L177) · [fixkalman.h:185](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_P](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L185)


<a id="method-capi_d6ec0fc5b0c5f488"></a>
## `kalman_predict_P_tuned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] structure фильтра Калмана для прогнозирования. |
| `lambda` | `fix16_t` | Коэффициент настройки неопределённости в (0, 1]; прогноз делит распространённую ковариацию на квадрат lambda. † |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned ( register kalman16_t * const kf , fix16_t lambda )
```

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

**Нативный результат:** `HOT NONNULL void`.

см.: kalman_predict_tuned
см.: kalman_predict_P

**Форма вызова [`kalman_predict_P_tuned`](../math.lm2#L1662):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-580)

Источник: [fixkalman.c:575](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L575) · [fixkalman.h:189](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L189) · [fixkalman.h:197](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L197)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_P_tuned](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L197)


<a id="method-capi_cdb11c268f1cc102"></a>
## `kalman_predict_P_tuned_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] structure фильтра Калмана для прогнозирования. |
| `lambda` | `fix16_t` | Коэффициент настройки неопределённости в (0, 1]; прогноз делит распространённую ковариацию на квадрат lambda. † |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_tuned_uc ( register kalman16_uc_t * const kf , fix16_t lambda )
```

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

**Нативный результат:** `HOT NONNULL void`.

см.: kalman_predict_tuned_uc
см.: kalman_predict_P_uc

**Форма вызова [`kalman_predict_P_tuned_uc`](../math.lm2#L1709):**

```lm2
math\filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-637)

Источник: [fixkalman.c:632](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.c#L632) · [fixkalman.h:445](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L445) · [fixkalman.h:453](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L453)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_P_tuned_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L453)


<a id="method-capi_6f6c1cb8184367ef"></a>
## `kalman_predict_P_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_P_uc ( register kalman16_uc_t * const kf )
```

Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

**Нативный результат:** `HOT NONNULL void`.

см.: kalman_predict_uc
см.: kalman_predict_P_tuned_uc

**Форма вызова [`kalman_predict_P_uc`](../math.lm2#L1628):**

```lm2
math\filter\fixkalman\kalman_predict_P_uc(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-529)

Источник: [fixkalman.h:422](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L422) · [fixkalman.h:430](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_P_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L430)


<a id="method-capi_3a8b7361528ed6cb"></a>
## `kalman_predict_tuned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_t` | [in] structure фильтра Калмана для прогнозирования. |
| `lambda` | `fix16_t` | [in] Лямбда-фактор (`0` < {`lambda`} <= `1`) для принудительного снижения достоверности прогноза. Меньшие значения означают большую неопределенность.  Этот вызов предполагает, что входная ковариация и переменные уже установлены в structure фильтра. |

**Тип результата LMX:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned ( kalman16_t * kf , fix16_t lambda )
```

Выполняет этап обновления/прогноза времени.

**Нативный результат:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

см.: kalman_predict_x
см.: kalman_predict_P_tuned

**Форма вызова [`kalman_predict_tuned`](../math.lm2#L1737):**

```lm2
math\filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242)

Источник: [fixkalman.h:231](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L231) · [fixkalman.h:242](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_tuned](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L242)


<a id="method-capi_8e2230a35053dee4"></a>
## `kalman_predict_tuned_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |
| `lambda` | `fix16_t` | [in] Лямбда-фактор (`0` < {`lambda`} <= `1`) для принудительного снижения достоверности прогноза. Меньшие значения означают большую неопределенность.  Этот вызов предполагает, что входная ковариация и переменные уже установлены в structure фильтра. |

**Тип результата LMX:** `HOT_NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
HOT NONNULL EXTERN_INLINE_KALMAN void kalman_predict_tuned_uc ( kalman16_uc_t * kf , fix16_t lambda )
```

Выполняет этап обновления/прогноза времени.

**Нативный результат:** `HOT NONNULL EXTERN_INLINE_KALMAN void`.

см.: kalman_predict_x
см.: kalman_predict_P_tuned

**Форма вызова [`kalman_predict_tuned_uc`](../math.lm2#L1778):**

```lm2
math\filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526)

Источник: [fixkalman.h:515](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L515) · [fixkalman.h:526](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_tuned_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L526)


<a id="method-capi_c4ea6901ad8e7cbc"></a>
## `kalman_predict_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `@kalman16_uc_t` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `NONNULL_EXTERN_INLINE_KALMAN_void`.

```c
NONNULL EXTERN_INLINE_KALMAN void kalman_predict_uc ( kalman16_uc_t * kf )
```

Выполняет этап обновления/прогноза времени.

**Нативный результат:** `NONNULL EXTERN_INLINE_KALMAN void`.

см.: kalman_predict_x
см.: kalman_predict_P

**Форма вызова [`kalman_predict_uc`](../math.lm2#L1893):**

```lm2
math\filter\fixkalman\kalman_predict_uc(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixkalman.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468)

Источник: [fixkalman.h:457](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L457) · [fixkalman.h:468](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L468)


<a id="method-capi_1f78aa14d54ea612"></a>
## `kalman_predict_x`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_t_ptr_const` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x ( register kalman16_t * const kf )
```

Выполняет шаг обновления/прогнозирования времени только вектора состояния.

**Нативный результат:** `HOT NONNULL void`.

см.: kalman_predict
см.: kalman_predict_tuned

**Форма вызова [`kalman_predict_x`](../math.lm2#L1597):**

```lm2
math\filter\fixkalman\kalman_predict_x(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-406)

Источник: [fixkalman.h:167](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L167) · [fixkalman.h:175](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_x](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L175)


<a id="method-capi_9b3683e32df50868"></a>
## `kalman_predict_x_uc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kf` | `kalman16_uc_t_ptr_const` | [in] structure фильтра Калмана для прогнозирования. |

**Тип результата LMX:** `HOT_NONNULL_void`.

```c
HOT NONNULL void kalman_predict_x_uc ( register kalman16_uc_t * const kf )
```

Выполняет шаг обновления/прогнозирования времени только вектора состояния.

**Нативный результат:** `HOT NONNULL void`.

см.: kalman_predict_uc
см.: kalman_predict_tuned_uc

**Форма вызова [`kalman_predict_x_uc`](../math.lm2#L1634):**

```lm2
math\filter\fixkalman\kalman_predict_x_uc(input_kf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixkalman.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-439)

Источник: [fixkalman.h:401](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L401) · [fixkalman.h:409](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Репозиторий: fixkalman: kalman_predict_x_uc](https://github.com/sunsided/libfixkalman/blob/fda184f12e4207efbdf8cea2a5deb7a5e4884b2b/fixkalman.h#L409)
