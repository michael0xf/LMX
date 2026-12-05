# Фильтры

Фильтры — библиотека libfixkalman.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\filter`.

Фильтр Kalman чередует прогноз состояния и коррекцию по измерению. Перед первым шагом задаются размеры, состояние, матрица перехода и ковариации; варианты с управляющим входом дополнительно используют его матрицу и вектор.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libfixkalman | [Справка](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3) | Фильтр Калмана с фиксированной точкой, матрицами вызывающего и явными размерностями состояния. |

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

- [`math\filter\kalman_filter_initialize`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L353) — Инициализировать фильтр Kalman.
- [`math\filter\kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L367) — Инициализировать фильтр Kalman.
- [`math\filter\kalman_observation_initialize`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L536) — Задать вектор измерений.

<a id="purpose-processing"></a>
## Обработка сигнала

Прогноз переносит состояние и ковариацию на следующий шаг. Коррекция объединяет этот прогноз с вектором наблюдения и ковариацией его ошибки.

| Аргументы | Назначение и использование |
| --- | --- |
| `kf` | Изменяемое состояние: `x` — вектор состояния, `A` — переход, `P` — ковариация, `Q` — шум процесса; управляемая форма также использует `B` и `u`. |
| `kfm` | Модель измерений: вектор `z`, матрица наблюдения `H` и ковариация шума `R`. |
| `deltaT`, `lambda` | Интервал шага для временной модели и коэффициент настройки уверенности; значения передаются в Q16.16. |

- [`math\filter\kalman_predict_x_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L662) — Выполнить шаг прогнозирования только для вектора состояния.
- [`math\filter\kalman_predict_x`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L650) — Выполнить шаг прогнозирования только для вектора состояния.
- [`math\filter\kalman_predict_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L638) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L625) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_tuned`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L612) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_predict_P_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L600) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L587) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P_tuned`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L574) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict_P`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L562) — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- [`math\filter\kalman_predict`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L550) — Выполнить шаг прогнозирования по времени.
- [`math\filter\kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L340) — Выполнить шаг прогнозирования только для вектора состояния с интегрированием.
- [`math\filter\kalman_cpredict_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L327) — Выполнить шаг прогнозирования фильтра непрерывного времени с интегрированием.
- [`math\filter\kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L314) — Выполнить шаг прогнозирования непрерывного времени только для ковариационной матрицы состояния с интегрированием.
- [`math\filter\kalman_correct_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L301) — Выполнить шаг коррекции по измерениям.
- [`math\filter\kalman_correct`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L288) — Выполнить шаг коррекции по измерениям.

<a id="purpose-state"></a>
## Состояние и параметры

Методы доступа возвращают матрицы, хранящиеся внутри фильтра. Их время жизни связано с фильтром; изменение матрицы меняет данные последующих шагов.

**Аргументы:** `kf`, `kfm` — Фильтр или модель измерений, из которых получают матрицы. Возвращаемые адреса относятся к их внутренним данным: изменения этих матриц меняют модель.

- [`math\filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L524) — Получить указатель на вектор шума процесса системы.
- [`math\filter\kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L416) — Получить указатель на матрицу шума процесса `R`.
- [`math\filter\kalman_get_input_covariance`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L380) — Получить указатель на ковариационную матрицу входа `P`.
- [`math\filter\kalman_get_input_transition`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L392) — Получить указатель на матрицу перехода входа `B`.
- [`math\filter\kalman_get_input_vector`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L404) — Получить указатель на входной вектор `u`.
- [`math\filter\kalman_get_observation_transformation`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L428) — Получить указатель на матрицу преобразования измерений `H`.
- [`math\filter\kalman_get_observation_vector`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L440) — Получить указатель на вектор измерений `z`.
- [`math\filter\kalman_get_state_transition`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L452) — Получить указатель на матрицу перехода состояния `A`.
- [`math\filter\kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L464) — Получить указатель на матрицу перехода состояния `A`.
- [`math\filter\kalman_get_state_vector`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L476) — Получить указатель на вектор состояния `x`.
- [`math\filter\kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L488) — Получить указатель на вектор состояния `x`.
- [`math\filter\kalman_get_system_covariance`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L500) — Получить указатель на ковариационную матрицу системы `P`.
- [`math\filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/control_extra_fixkalman.lm3#L512) — Получить указатель на ковариационную матрицу системы `P`.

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

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lmx#L101)


[Все группы операторов](../operators.ru.md)
