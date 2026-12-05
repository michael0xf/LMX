# Фильтры

Фильтры — библиотека libfixkalman.

[Все группы операторов](../operators.ru.md)

Группа: `math\filter`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libfixkalman | [Справка](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3) | [Каталог](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx) |

## Содержание

- [Построение фильтра](#purpose-design)
- [Обработка сигнала](#purpose-processing)
- [Состояние и параметры](#purpose-state)

<a id="purpose-design"></a>
## Построение фильтра

- [`math\filter\kalman_filter_initialize`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L46) — Инициализировать фильтр Kalman.
- [`math\filter\kalman_filter_initialize_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L47) — Инициализировать фильтр Kalman.
- [`math\filter\kalman_observation_initialize`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L61) — Задать вектор измерений.

<a id="purpose-processing"></a>
## Обработка сигнала

- [`math\filter\kalman_get_observation_process_noise`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L51) — Получить указатель на матрицу шума процесса `R`.
- [`math\filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L60) — Получить указатель на вектор шума процесса системы.

<a id="purpose-state"></a>
## Состояние и параметры

- [`math\filter\kalman_correct`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L41) — Выполнить шаг коррекции по измерениям.
- [`math\filter\kalman_correct_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L42) — Выполнить шаг коррекции по измерениям.
- [`math\filter\kalman_cpredict_P_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L43) — Выполнить шаг прогнозирования непрерывного времени только для ковариационной матрицы состояния с интегрированием.
- [`math\filter\kalman_cpredict_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L44) — Выполнить шаг прогнозирования фильтра непрерывного времени с интегрированием.
- [`math\filter\kalman_cpredict_x_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L45) — Выполнить шаг прогнозирования только для вектора состояния с интегрированием.
- [`math\filter\kalman_get_input_covariance`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L48) — Получить указатель на ковариационную матрицу входа `P`.
- [`math\filter\kalman_get_input_transition`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L49) — Получить указатель на матрицу перехода входа `B`.
- [`math\filter\kalman_get_input_vector`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L50) — Получить указатель на входной вектор `u`.
- [`math\filter\kalman_get_observation_transformation`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L52) — Получить указатель на матрицу преобразования измерений `H`.
- [`math\filter\kalman_get_observation_vector`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L53) — Получить указатель на вектор измерений `z`.
- [`math\filter\kalman_get_state_transition`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L54) — Получить указатель на матрицу перехода состояния `A`.
- [`math\filter\kalman_get_state_transition_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L55) — Получить указатель на матрицу перехода состояния `A`.
- [`math\filter\kalman_get_state_vector`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L56) — Получить указатель на вектор состояния `x`.
- [`math\filter\kalman_get_state_vector_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L57) — Получить указатель на вектор состояния `x`.
- [`math\filter\kalman_get_system_covariance`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L58) — Получить указатель на ковариационную матрицу системы `P`.
- [`math\filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L59) — Получить указатель на ковариационную матрицу системы `P`.
- [`math\filter\kalman_predict`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L62) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_P`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L63) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P_tuned`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L64) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L65) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L66) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_tuned`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L67) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_tuned_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L68) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L69) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_x`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L70) — Выполнить шаг прогнозирования только для вектора состояния.
- [`math\filter\kalman_predict_x_uc`](../../docs/core_catalog/catalog/control_extra_fixkalman.lmx#L71) — Выполнить шаг прогнозирования только для вектора состояния.

<a id="example-capi_a9346de9013bf90a"></a>
### Пример: `math\filter\kalman_get_state_vector`

Получение заимствованной матрицы вектора состояния 2 × 1 инициализированного фильтра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_fixkalman\capi_a9346de9013bf90a(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `kf` | Живой `kalman16_t`, инициализированный для 2 состояний и 1 входа. У `x` число строк 2, столбцов 1, `errors = 0`, оба элемента с фиксированной точкой равны нулю. |

Условия примера:

- Фильтр должен оставаться живым. Возвращаемый указатель ссылается на `kf.x`, а не на выделенную копию матрицы. Требуется размещение полей `mf16`; проверьте тождество указателя и два нулевых элемента.

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx)

[Все группы операторов](../operators.ru.md)
