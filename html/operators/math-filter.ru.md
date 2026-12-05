# Фильтры

Фильтры — библиотека libfixkalman.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\filter`.

Фильтр Kalman чередует прогноз состояния и коррекцию по измерению. Перед первым шагом задаются размеры, состояние, матрица перехода и ковариации; варианты с управляющим входом дополнительно используют его матрицу и вектор.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libfixkalman | [Справка](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L1302) | Фильтр Калмана с фиксированной точкой, матрицами вызывающего и явными размерностями состояния. |

## Содержание

- [Построение фильтра](#purpose-design)
- [Обработка сигнала](#purpose-processing)
- [Состояние и параметры](#purpose-state)

<a id="purpose-design"></a>
## Построение фильтра

| Аргументы | Назначение и использование |
| --- | --- |
| `kf`, `kfm` | Состояние фильтра и описание измерений, которые требуется инициализировать. |
| `num_states`, `num_inputs`, `num_observations` | Размеры вектора состояния, управления и измерений; они определяют размеры матриц Q16.16. |

- [`math\filter\kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1322) — Инициализировать фильтр Kalman.
- [`math\filter\kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1309) — Инициализировать фильтр Kalman.
- [`math\filter\kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1334) — Задать вектор измерений.

<a id="purpose-processing"></a>
## Обработка сигнала

Прогноз переносит состояние и ковариацию на следующий шаг. Коррекция объединяет этот прогноз с вектором наблюдения и ковариацией его ошибки.

| Аргументы | Назначение и использование |
| --- | --- |
| `kf` | Изменяемое состояние: `x` — вектор состояния, `A` — переход, `P` — ковариация, `Q` — шум процесса; управляемая форма также использует `B` и `u`. |
| `kfm` | Модель измерений: вектор `z`, матрица наблюдения `H` и ковариация шума `R`. |
| `deltaT`, `lambda` | Интервал шага для временной модели и коэффициент настройки уверенности; значения передаются в Q16.16. |

- [`math\filter\kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1468) — Выполнить шаг прогнозирования только для вектора состояния.
- [`math\filter\kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1463) — Выполнить шаг прогнозирования только для вектора состояния.
- [`math\filter\kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1458) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1382) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1377) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1453) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1372) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1367) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1448) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1443) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1356) — Выполнить шаг прогнозирования только для вектора состояния с интегрированием.
- [`math\filter\kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1351) — Выполнить шаг прогнозирования фильтра непрерывного времени с интегрированием.
- [`math\filter\kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1346) — Выполнить шаг прогнозирования непрерывного времени только для ковариационной матрицы состояния с интегрированием.
- [`math\filter\kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1484) — Выполнить шаг коррекции по измерениям.
- [`math\filter\kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1479) — Выполнить шаг коррекции по измерениям.

<a id="purpose-state"></a>
## Состояние и параметры

Методы доступа возвращают матрицы, хранящиеся внутри фильтра. Их время жизни связано с фильтром; изменение матрицы меняет данные последующих шагов.

**Аргументы:** `kf`, `kfm` — Фильтр или модель измерений, из которых получают матрицы. Возвращаемые адреса относятся к их внутренним данным: изменения этих матриц меняют модель.

- [`math\filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1438) — Получить указатель на вектор шума процесса системы.
- [`math\filter\kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1494) — Получить указатель на матрицу шума процесса `R`.
- [`math\filter\kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1393) — Получить указатель на ковариационную матрицу входа `P`.
- [`math\filter\kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1398) — Получить указатель на матрицу перехода входа `B`.
- [`math\filter\kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1403) — Получить указатель на входной вектор `u`.
- [`math\filter\kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1499) — Получить указатель на матрицу преобразования измерений `H`.
- [`math\filter\kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1504) — Получить указатель на вектор измерений `z`.
- [`math\filter\kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1408) — Получить указатель на матрицу перехода состояния `A`.
- [`math\filter\kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1413) — Получить указатель на матрицу перехода состояния `A`.
- [`math\filter\kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1418) — Получить указатель на вектор состояния `x`.
- [`math\filter\kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1423) — Получить указатель на вектор состояния `x`.
- [`math\filter\kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1428) — Получить указатель на ковариационную матрицу системы `P`.
- [`math\filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1433) — Получить указатель на ковариационную матрицу системы `P`.

<a id="example-capi_a9346de9013bf90a"></a>
### Пример: `math\filter\kalman_get_state_vector`

Получение заимствованной матрицы вектора состояния 2 × 1 инициализированного фильтра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: math\filter\fixkalman\prepared\kalman_get_state_vector(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `kf` | Живой `kalman16_t`, инициализированный для 2 состояний и 1 входа. У `x` число строк 2, столбцов 1, `errors = 0`, оба элемента с фиксированной точкой равны нулю. |

Условия примера:

- Фильтр должен оставаться живым. Возвращаемый указатель ссылается на `kf.x`, а не на выделенную копию матрицы. Требуется размещение полей `mf16`; проверьте тождество указателя и два нулевых элемента.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx#L56) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx#L102)


[Все группы операторов](../operators.ru.md)
