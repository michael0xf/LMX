# Фильтры

Фильтры — библиотека libfixkalman.

[Все группы операторов](../operators.ru.md)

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

- `math\filter\kalman_filter_initialize` — Инициализировать фильтр Kalman.
- `math\filter\kalman_filter_initialize_uc` — Инициализировать фильтр Kalman.
- `math\filter\kalman_observation_initialize` — Задать вектор измерений.

<a id="purpose-processing"></a>
## Обработка сигнала

Прогноз переносит состояние и ковариацию на следующий шаг. Коррекция объединяет этот прогноз с вектором наблюдения и ковариацией его ошибки.

- `math\filter\kalman_predict_x_uc` — Выполнить шаг прогнозирования только для вектора состояния.
- `math\filter\kalman_predict_x` — Выполнить шаг прогнозирования только для вектора состояния.
- `math\filter\kalman_predict_uc` — Выполнить шаг прогнозирования по времени.
- `math\filter\kalman_predict_tuned_uc` — Выполнить шаг прогнозирования по времени.
- `math\filter\kalman_predict_tuned` — Выполнить шаг прогнозирования по времени.
- `math\filter\kalman_predict_P_uc` — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- `math\filter\kalman_predict_P_tuned_uc` — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- `math\filter\kalman_predict_P_tuned` — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- `math\filter\kalman_predict_P` — Выполнить шаг прогнозирования только для ковариационной матрицы состояния.
- `math\filter\kalman_predict` — Выполнить шаг прогнозирования по времени.
- `math\filter\kalman_cpredict_x_uc` — Выполнить шаг прогнозирования только для вектора состояния с интегрированием.
- `math\filter\kalman_cpredict_uc` — Выполнить шаг прогнозирования фильтра непрерывного времени с интегрированием.
- `math\filter\kalman_cpredict_P_uc` — Выполнить шаг прогнозирования непрерывного времени только для ковариационной матрицы состояния с интегрированием.
- `math\filter\kalman_correct_uc` — Выполнить шаг коррекции по измерениям.
- `math\filter\kalman_correct` — Выполнить шаг коррекции по измерениям.

<a id="purpose-state"></a>
## Состояние и параметры

Методы доступа возвращают матрицы, хранящиеся внутри фильтра. Их время жизни связано с фильтром; изменение матрицы меняет данные последующих шагов.

- `math\filter\kalman_get_system_process_noise_uc` — Получить указатель на вектор шума процесса системы.
- `math\filter\kalman_get_observation_process_noise` — Получить указатель на матрицу шума процесса `R`.
- `math\filter\kalman_get_input_covariance` — Получить указатель на ковариационную матрицу входа `P`.
- `math\filter\kalman_get_input_transition` — Получить указатель на матрицу перехода входа `B`.
- `math\filter\kalman_get_input_vector` — Получить указатель на входной вектор `u`.
- `math\filter\kalman_get_observation_transformation` — Получить указатель на матрицу преобразования измерений `H`.
- `math\filter\kalman_get_observation_vector` — Получить указатель на вектор измерений `z`.
- `math\filter\kalman_get_state_transition` — Получить указатель на матрицу перехода состояния `A`.
- `math\filter\kalman_get_state_transition_uc` — Получить указатель на матрицу перехода состояния `A`.
- `math\filter\kalman_get_state_vector` — Получить указатель на вектор состояния `x`.
- `math\filter\kalman_get_state_vector_uc` — Получить указатель на вектор состояния `x`.
- `math\filter\kalman_get_system_covariance` — Получить указатель на ковариационную матрицу системы `P`.
- `math\filter\kalman_get_system_covariance_uc` — Получить указатель на ковариационную матрицу системы `P`.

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
