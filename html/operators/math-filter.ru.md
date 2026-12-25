# Фильтры

Фильтры — библиотека libfixkalman.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.filter`.

Фильтр Kalman чередует прогноз состояния и коррекцию по измерению. Перед первым шагом задаются размеры, состояние, матрица перехода и ковариации; варианты с управляющим входом дополнительно используют его матрицу и вектор.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libfixkalman | [Справка](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1417) | Фильтр Калмана с фиксированной точкой, матрицами вызывающего и явными размерностями состояния. |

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

- [`math.filter\kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1582)

  Инициализирует фильтр Калмана

  **Форма вызова [`kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1582):**

  ```lm2
  math.filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
  ```

  **Реализация C:** [fixkalman.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-297)

  Источник: [fixkalman.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-158) · [LMX adapter: math.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1573) · [fixkalman.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-165) · [LMX adapter: math.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_803c25066ae04fc5).

  <a id="reading-method-capi_803c25066ae04fc5"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1628)

  Инициализирует фильтр Калмана

  **Форма вызова [`kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1628):**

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

  **Реализация C:** [fixkalman.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-350)

  Источник: [fixkalman.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-393) · [LMX adapter: math.lm2:1620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1620) · [fixkalman.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-399) · [LMX adapter: math.lm2:1620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1620)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_406ef932083b3559).

  <a id="reading-method-capi_406ef932083b3559"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1554)

  Устанавливает вектор измерения

  **Форма вызова [`kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1554):**

  ```lm2
  math.filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
  ```

  **Реализация C:** [fixkalman.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-381)

  Источник: [fixkalman.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-344) · [LMX adapter: math.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1545) · [fixkalman.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-351) · [LMX adapter: math.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1545)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_56542ba728e14748).

  <a id="reading-method-capi_56542ba728e14748"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

<a id="purpose-processing"></a>
## Обработка сигнала

Прогноз переносит состояние и ковариацию на следующий шаг. Коррекция объединяет этот прогноз с вектором наблюдения и ковариацией его ошибки.

| Аргументы | Назначение и использование |
| --- | --- |
| `kf` | Изменяемое состояние: `x` — вектор состояния, `A` — переход, `P` — ковариация, `Q` — шум процесса; управляемая форма также использует `B` и `u`. |
| `kfm` | Модель измерений: вектор `z`, матрица наблюдения `H` и ковариация шума `R`. |
| `deltaT`, `lambda` | Интервал шага для временной модели и коэффициент настройки уверенности; значения передаются в Q16.16. |

- [`math.filter\kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1540)

  Выполняет шаг обновления/прогнозирования времени только вектора состояния.

  **Форма вызова [`kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1540):**

  ```lm2
  math.filter\fixkalman\kalman_predict_x_uc(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_uc
  см.: kalman_predict_tuned_uc

  </details>

  **Реализация C:** [fixkalman.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-439)

  Источник: [fixkalman.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-401) · [LMX adapter: math.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1528) · [fixkalman.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-409) · [LMX adapter: math.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1528)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_9b3683e32df50868).

  <a id="reading-method-capi_9b3683e32df50868"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1523)

  Выполняет шаг обновления/прогнозирования времени только вектора состояния.

  **Форма вызова [`kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1523):**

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

  **Реализация C:** [fixkalman.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-406)

  Источник: [fixkalman.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-167) · [LMX adapter: math.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1511) · [fixkalman.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-175) · [LMX adapter: math.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1511)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_1f78aa14d54ea612).

  <a id="reading-method-capi_1f78aa14d54ea612"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1801)

  Выполняет этап обновления/прогноза времени.

  **Форма вызова [`kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1801):**

  ```lm2
  math.filter\fixkalman\kalman_predict_uc(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P

  </details>

  **Реализация в заголовке:** [fixkalman.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1795)

  Источник: [fixkalman.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-457) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1795) · [fixkalman.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [LMX adapter: math.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1795)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_c4ea6901ad8e7cbc).

  <a id="reading-method-capi_c4ea6901ad8e7cbc"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1685)

  Выполняет этап обновления/прогноза времени.

  **Форма вызова [`kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1685):**

  ```lm2
  math.filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P_tuned

  </details>

  **Реализация в заголовке:** [fixkalman.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [LMX adapter: math.lm2:1675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1675)

  Источник: [fixkalman.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-515) · [LMX adapter: math.lm2:1675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1675) · [fixkalman.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [LMX adapter: math.lm2:1675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1675)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_8e2230a35053dee4).

  <a id="reading-method-capi_8e2230a35053dee4"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1643)

  Выполняет этап обновления/прогноза времени.

  **Форма вызова [`kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1643):**

  ```lm2
  math.filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P_tuned

  </details>

  **Реализация в заголовке:** [fixkalman.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [LMX adapter: math.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1633)

  Источник: [fixkalman.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-231) · [LMX adapter: math.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1633) · [fixkalman.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [LMX adapter: math.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1633)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_3a8b7361528ed6cb).

  <a id="reading-method-capi_3a8b7361528ed6cb"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1534)

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  **Форма вызова [`kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1534):**

  ```lm2
  math.filter\fixkalman\kalman_predict_P_uc(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_uc
  см.: kalman_predict_P_tuned_uc

  </details>

  **Реализация C:** [fixkalman.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-529)

  Источник: [fixkalman.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-422) · [LMX adapter: math.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1528) · [fixkalman.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-430) · [LMX adapter: math.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1528)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_6f6c1cb8184367ef).

  <a id="reading-method-capi_6f6c1cb8184367ef"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1615)

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  **Форма вызова [`kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1615):**

  ```lm2
  math.filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_tuned_uc
  см.: kalman_predict_P_uc

  </details>

  **Реализация C:** [fixkalman.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-637)

  Источник: [fixkalman.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-632) · [fixkalman.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-445) · [LMX adapter: math.lm2:1606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1606)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_cdb11c268f1cc102).

  <a id="reading-method-capi_cdb11c268f1cc102"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1568)

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  **Форма вызова [`kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1568):**

  ```lm2
  math.filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_tuned
  см.: kalman_predict_P

  </details>

  **Реализация C:** [fixkalman.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-580)

  Источник: [fixkalman.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-575) · [fixkalman.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-189) · [LMX adapter: math.lm2:1559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1559)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_d6ec0fc5b0c5f488).

  <a id="reading-method-capi_d6ec0fc5b0c5f488"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1517)

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  **Форма вызова [`kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1517):**

  ```lm2
  math.filter\fixkalman\kalman_predict_P(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict
  см.: kalman_predict_P_tuned

  </details>

  **Реализация C:** [fixkalman.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-489)

  Источник: [fixkalman.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-177) · [LMX adapter: math.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1511) · [fixkalman.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-185) · [LMX adapter: math.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1511)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_ec6b25e2fc8d4eb2).

  <a id="reading-method-capi_ec6b25e2fc8d4eb2"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1740)

  Выполняет этап обновления/прогноза времени.

  **Форма вызова [`kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1740):**

  ```lm2
  math.filter\fixkalman\kalman_predict(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P

  </details>

  **Реализация в заголовке:** [fixkalman.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [LMX adapter: math.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1734)

  Источник: [fixkalman.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-201) · [LMX adapter: math.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1734) · [fixkalman.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [LMX adapter: math.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1734)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_22b5f42230814278).

  <a id="reading-method-capi_22b5f42230814278"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1602)

  Выполняет этап обновления/прогнозирования времени только вектора состояния с интегрированием.

  **Форма вызова [`kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1602):**

  ```lm2
  math.filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполняет шаг обновления/прогнозирования времени только вектора состояния.

  см.: kalman_predict_uc
  см.: kalman_predict_tuned_uc

  </details>

  **Реализация C:** [fixkalman.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-459)

  Источник: [fixkalman.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-454) · [fixkalman.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-411) · [LMX adapter: math.lm2:1587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1587)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_faeecec4531fbf91).

  <a id="reading-method-capi_faeecec4531fbf91"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1671)

  Выполняет этап обновления/прогнозирования времени непрерывного фильтра с интеграцией.

  **Форма вызова [`kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1671):**

  ```lm2
  math.filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P

  </details>

  **Реализация в заголовке:** [fixkalman.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [LMX adapter: math.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1662)

  Источник: [fixkalman.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-485) · [LMX adapter: math.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1662) · [fixkalman.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [LMX adapter: math.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1662)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_e595a5d704518d8c).

  <a id="reading-method-capi_e595a5d704518d8c"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1595)

  Выполняет этап обновления/прогнозирования в непрерывном времени только для ковариационной матрицы состояния с интегрированием.

  **Форма вызова [`kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1595):**

  ```lm2
  math.filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  см.: kalman_predict_uc
  см.: kalman_predict_P_tuned_uc

  </details>

  **Реализация C:** [fixkalman.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-552)

  Источник: [fixkalman.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-546) · [fixkalman.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-432) · [LMX adapter: math.lm2:1587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1587)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_01542b26020b10d1).

  <a id="reading-method-capi_01542b26020b10d1"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1699)

  Выполняет этап обновления измерений.

  **Форма вызова [`kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1699):**

  ```lm2
  math.filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
  ```

  **Реализация в заголовке:** [fixkalman.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [LMX adapter: math.lm2:1690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1690)

  Источник: [fixkalman.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-545) · [LMX adapter: math.lm2:1690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1690) · [fixkalman.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [LMX adapter: math.lm2:1690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1690)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_76a11ec9c25b371d).

  <a id="reading-method-capi_76a11ec9c25b371d"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1657)

  Выполняет этап обновления измерений.

  **Форма вызова [`kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1657):**

  ```lm2
  math.filter\fixkalman\kalman_correct(input_kf input_kfm)
  ```

  **Реализация C:** [fixkalman.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-680)

  Источник: [fixkalman.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-675) · [fixkalman.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-263) · [LMX adapter: math.lm2:1648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1648)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_8740c90190cacdde).

  <a id="reading-method-capi_8740c90190cacdde"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.lm3&lang=ru&ref=main#line-1)

<a id="purpose-state"></a>
## Состояние и параметры

Методы доступа возвращают матрицы, хранящиеся внутри фильтра. Их время жизни связано с фильтром; изменение матрицы меняет данные последующих шагов.

**Аргументы:** `kf`, `kfm` — Фильтр или модель измерений, из которых получают матрицы. Возвращаемые адреса относятся к их внутренним данным: изменения этих матриц меняют модель.

- [`math.filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1837)

  Получает pointer на вектор шума системного процесса.

  **Результат:** Вектор шума процесса.

  **Форма вызова [`kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1837):**

  ```lm2
  math.filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [LMX adapter: math.lm2:1823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823)

  Источник: [fixkalman.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-589) · [LMX adapter: math.lm2:1823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823) · [fixkalman.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [LMX adapter: math.lm2:1823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_be261444cb0a1ffa).

  <a id="reading-method-capi_be261444cb0a1ffa"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1711)

  Получает pointer на матрицу шума процесса R.

  **Результат:** Матрица шума процесса R.

  **Форма вызова [`kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1711):**

  ```lm2
  math.filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
  ```

  **Реализация в заголовке:** [fixkalman.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [LMX adapter: math.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704)

  Источник: [fixkalman.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-376) · [LMX adapter: math.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704) · [fixkalman.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [LMX adapter: math.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_eb3263a178f10571).

  <a id="reading-method-capi_eb3263a178f10571"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1751)

  Получает pointer на входную ковариационную матрицу P.

  **Результат:** Входная ковариационная матрица.

  **Форма вызова [`kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1751):**

  ```lm2
  math.filter\fixkalman\kalman_get_input_covariance(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  Источник: [fixkalman.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-327) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_5cac032959d295bc).

  <a id="reading-method-capi_5cac032959d295bc"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1758)

  Получает pointer на входную матрицу перехода B.

  **Результат:** Входная матрица перехода B.

  **Форма вызова [`kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1758):**

  ```lm2
  math.filter\fixkalman\kalman_get_input_transition(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  Источник: [fixkalman.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-316) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_0be482e1702e9ed3).

  <a id="reading-method-capi_0be482e1702e9ed3"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1765)

  Получает pointer на входной вектор u.

  **Результат:** Входной вектор u.

  **Форма вызова [`kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1765):**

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

  **Реализация в заголовке:** [fixkalman.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  Источник: [fixkalman.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-305) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_dc9d63e9766d5445).

  <a id="reading-method-capi_dc9d63e9766d5445"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1729)

  Получает pointer на матрицу преобразования измерений H.

  **Результат:** Матрица преобразования измерений H.

  **Форма вызова [`kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1729):**

  ```lm2
  math.filter\fixkalman\kalman_get_observation_transformation(input_kfm)
  ```

  **Реализация в заголовке:** [fixkalman.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [LMX adapter: math.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1722)

  Источник: [fixkalman.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-365) · [LMX adapter: math.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1722) · [fixkalman.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [LMX adapter: math.lm2:1722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1722)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_5db71cdc219d6f46).

  <a id="reading-method-capi_5db71cdc219d6f46"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1718)

  Получает pointer на вектор измерения z.

  **Результат:** Вектор измерения z.

  **Форма вызова [`kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1718):**

  ```lm2
  math.filter\fixkalman\kalman_get_observation_vector(input_kfm)
  ```

  **Реализация в заголовке:** [fixkalman.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [LMX adapter: math.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704)

  Источник: [fixkalman.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-354) · [LMX adapter: math.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704) · [fixkalman.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [LMX adapter: math.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1704)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_50c7ac983bcc3772).

  <a id="reading-method-capi_50c7ac983bcc3772"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1772)

  Получает pointer на матрицу перехода состояний A.

  **Результат:** Матрица перехода состояний А.

  **Форма вызова [`kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1772):**

  ```lm2
  math.filter\fixkalman\kalman_get_state_transition(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  Источник: [fixkalman.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-283) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_91cfaad17e702608).

  <a id="reading-method-capi_91cfaad17e702608"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1812)

  Получает pointer на матрицу перехода состояний A.

  **Результат:** Матрица перехода состояний А.

  **Форма вызова [`kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1812):**

  ```lm2
  math.filter\fixkalman\kalman_get_state_transition_uc(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [LMX adapter: math.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805)

  Источник: [fixkalman.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-567) · [LMX adapter: math.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805) · [fixkalman.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [LMX adapter: math.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_9bd284fa14da9058).

  <a id="reading-method-capi_9bd284fa14da9058"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1779)

  Получает pointer на вектор состояния x.

  **Результат:** Вектор состояния x.

  **Форма вызова [`kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1779):**

  ```lm2
  math.filter\fixkalman\kalman_get_state_vector(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  Источник: [fixkalman.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-272) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [LMX adapter: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_a9346de9013bf90a).

  <a id="reading-method-capi_a9346de9013bf90a"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1819)

  Получает pointer на вектор состояния x.

  **Результат:** Вектор состояния x.

  **Форма вызова [`kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1819):**

  ```lm2
  math.filter\fixkalman\kalman_get_state_vector_uc(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [LMX adapter: math.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805)

  Источник: [fixkalman.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-556) · [LMX adapter: math.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805) · [fixkalman.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [LMX adapter: math.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1805)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_5a3c64675543ae11).

  <a id="reading-method-capi_5a3c64675543ae11"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1790)

  Получает pointer на ковариационную матрицу системы P.

  **Результат:** Ковариационная матрица системы.

  **Форма вызова [`kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1790):**

  ```lm2
  math.filter\fixkalman\kalman_get_system_covariance(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [LMX adapter: math.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1783)

  Источник: [fixkalman.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-294) · [LMX adapter: math.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1783) · [fixkalman.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [LMX adapter: math.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1783)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_d2e869bc22b8ffa1).

  <a id="reading-method-capi_d2e869bc22b8ffa1"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

- [`math.filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1830)

  Получает pointer на ковариационную матрицу системы P.

  **Результат:** Ковариационная матрица системы.

  **Форма вызова [`kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1830):**

  ```lm2
  math.filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [LMX adapter: math.lm2:1823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823)

  Источник: [fixkalman.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-578) · [LMX adapter: math.lm2:1823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823) · [fixkalman.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [LMX adapter: math.lm2:1823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1823)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_479e4bfcdc8e514b).

  <a id="reading-method-capi_479e4bfcdc8e514b"></a>

  [По теме: Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)

<a id="example-capi_a9346de9013bf90a"></a>
### Пример на LMX · `kalman_get_state_vector`

Фильтр Калмана хранит оценку двух величин, например положения и скорости. После инициализации обе оценки равны нулю.

```lm2
CurrentEstimate:
    filter :@math.filter\fixkalman\kalman16_t
    return: @math.filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16
    run:
        return: math.filter\fixkalman\kalman_get_state_vector(filter)
```

Получаем указатель на столбец из двух чисел внутри фильтра. Он действителен, пока существует фильтр. Для сохранения старой оценки скопируйте значения.

[`kalman_get_state_vector`](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_a9346de9013bf90a) · [Исходные данные](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2#L106)

**Практические примеры**

- [Уточнение скалярной оценки Калманом](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#scenario-more_science_scalar_measurement_update)
