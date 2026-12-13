# Фильтры

Фильтры — библиотека libfixkalman.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\filter`.

Фильтр Kalman чередует прогноз состояния и коррекцию по измерению. Перед первым шагом задаются размеры, состояние, матрица перехода и ковариации; варианты с управляющим входом дополнительно используют его матрицу и вектор.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libfixkalman | [Справка](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L1458) | Фильтр Калмана с фиксированной точкой, матрицами вызывающего и явными размерностями состояния. |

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

- [`math\filter\kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1664)

  Инициализирует фильтр Калмана

  **Форма вызова [`kalman_filter_initialize`](../../docs/core_catalog/bindings/math.lm2#L1664):**

  ```lm2
  math\filter\fixkalman\kalman_filter_initialize(input_kf input_num_states input_num_inputs)
  ```

  **Реализация C:** [fixkalman.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-297)

  Источник: [fixkalman.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:1654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1654) · [fixkalman.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:1654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1654)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_803c25066ae04fc5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:165 (fixkalman: kalman_filter_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:1654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1654)

- [`math\filter\kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1710)

  Инициализирует фильтр Калмана

  **Форма вызова [`kalman_filter_initialize_uc`](../../docs/core_catalog/bindings/math.lm2#L1710):**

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

  **Реализация C:** [fixkalman.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-350)

  Источник: [fixkalman.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-393) · [Адаптер LMX: math.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1702) · [fixkalman.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-399) · [Адаптер LMX: math.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1702)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_406ef932083b3559).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:399 (fixkalman: kalman_filter_initialize_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-399) · [Адаптер LMX: math.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1702)

- [`math\filter\kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1635)

  Устанавливает вектор измерения

  **Форма вызова [`kalman_observation_initialize`](../../docs/core_catalog/bindings/math.lm2#L1635):**

  ```lm2
  math\filter\fixkalman\kalman_observation_initialize(input_kfm input_num_states input_num_observations)
  ```

  **Реализация C:** [fixkalman.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-381)

  Источник: [fixkalman.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-344) · [Адаптер LMX: math.lm2:1625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1625) · [fixkalman.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-351) · [Адаптер LMX: math.lm2:1625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1625)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_56542ba728e14748).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:351 (fixkalman: kalman_observation_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-351) · [Адаптер LMX: math.lm2:1625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1625)

<a id="purpose-processing"></a>
## Обработка сигнала

Прогноз переносит состояние и ковариацию на следующий шаг. Коррекция объединяет этот прогноз с вектором наблюдения и ковариацией его ошибки.

| Аргументы | Назначение и использование |
| --- | --- |
| `kf` | Изменяемое состояние: `x` — вектор состояния, `A` — переход, `P` — ковариация, `Q` — шум процесса; управляемая форма также использует `B` и `u`. |
| `kfm` | Модель измерений: вектор `z`, матрица наблюдения `H` и ковариация шума `R`. |
| `deltaT`, `lambda` | Интервал шага для временной модели и коэффициент настройки уверенности; значения передаются в Q16.16. |

- [`math\filter\kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1620)

  Выполняет шаг обновления/прогнозирования времени только вектора состояния.

  **Форма вызова [`kalman_predict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1620):**

  ```lm2
  math\filter\fixkalman\kalman_predict_x_uc(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_uc
  см.: kalman_predict_tuned_uc

  </details>

  **Реализация C:** [fixkalman.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-439)

  Источник: [fixkalman.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-401) · [Адаптер LMX: math.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1608) · [fixkalman.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-409) · [Адаптер LMX: math.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1608)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_9b3683e32df50868).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:409 (fixkalman: kalman_predict_x_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-409) · [Адаптер LMX: math.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1608)

- [`math\filter\kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1593)

  Выполняет шаг обновления/прогнозирования времени только вектора состояния.

  **Форма вызова [`kalman_predict_x`](../../docs/core_catalog/bindings/math.lm2#L1593):**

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

  **Реализация C:** [fixkalman.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-406)

  Источник: [fixkalman.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1581) · [fixkalman.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1581)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_1f78aa14d54ea612).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:175 (fixkalman: kalman_predict_x)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1581)

- [`math\filter\kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1883)

  Выполняет этап обновления/прогноза времени.

  **Форма вызова [`kalman_predict_uc`](../../docs/core_catalog/bindings/math.lm2#L1883):**

  ```lm2
  math\filter\fixkalman\kalman_predict_uc(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P

  </details>

  **Реализация в заголовке:** [fixkalman.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [Адаптер LMX: math.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1877)

  Источник: [fixkalman.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-457) · [Адаптер LMX: math.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1877) · [fixkalman.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [Адаптер LMX: math.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1877)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_c4ea6901ad8e7cbc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:468 (fixkalman: kalman_predict_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-468) · [Адаптер LMX: math.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1877)

- [`math\filter\kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1767)

  Выполняет этап обновления/прогноза времени.

  **Форма вызова [`kalman_predict_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1767):**

  ```lm2
  math\filter\fixkalman\kalman_predict_tuned_uc(input_kf input_lambda)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P_tuned

  </details>

  **Реализация в заголовке:** [fixkalman.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [Адаптер LMX: math.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1757)

  Источник: [fixkalman.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-515) · [Адаптер LMX: math.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1757) · [fixkalman.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [Адаптер LMX: math.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1757)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_8e2230a35053dee4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:526 (fixkalman: kalman_predict_tuned_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-526) · [Адаптер LMX: math.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1757)

- [`math\filter\kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1725)

  Выполняет этап обновления/прогноза времени.

  **Форма вызова [`kalman_predict_tuned`](../../docs/core_catalog/bindings/math.lm2#L1725):**

  ```lm2
  math\filter\fixkalman\kalman_predict_tuned(input_kf input_lambda)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P_tuned

  </details>

  **Реализация в заголовке:** [fixkalman.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1715)

  Источник: [fixkalman.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1715) · [fixkalman.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1715)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_3a8b7361528ed6cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:242 (fixkalman: kalman_predict_tuned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1715)

- [`math\filter\kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1614)

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  **Форма вызова [`kalman_predict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1614):**

  ```lm2
  math\filter\fixkalman\kalman_predict_P_uc(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_uc
  см.: kalman_predict_P_tuned_uc

  </details>

  **Реализация C:** [fixkalman.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-529)

  Источник: [fixkalman.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-422) · [Адаптер LMX: math.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1608) · [fixkalman.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1608)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_6f6c1cb8184367ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:430 (fixkalman: kalman_predict_P_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1608)

- [`math\filter\kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1697)

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  **Форма вызова [`kalman_predict_P_tuned_uc`](../../docs/core_catalog/bindings/math.lm2#L1697):**

  ```lm2
  math\filter\fixkalman\kalman_predict_P_tuned_uc(input_kf input_lambda)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_tuned_uc
  см.: kalman_predict_P_uc

  </details>

  **Реализация C:** [fixkalman.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-637)

  Источник: [fixkalman.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-632) · [fixkalman.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-445) · [Адаптер LMX: math.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1688)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_cdb11c268f1cc102).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:453 (fixkalman: kalman_predict_P_tuned_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-453) · [Адаптер LMX: math.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1688)

- [`math\filter\kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1649)

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  **Форма вызова [`kalman_predict_P_tuned`](../../docs/core_catalog/bindings/math.lm2#L1649):**

  ```lm2
  math\filter\fixkalman\kalman_predict_P_tuned(input_kf input_lambda)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_tuned
  см.: kalman_predict_P

  </details>

  **Реализация C:** [fixkalman.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-580)

  Источник: [fixkalman.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-575) · [fixkalman.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:1640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1640)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_d6ec0fc5b0c5f488).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:197 (fixkalman: kalman_predict_P_tuned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:1640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1640)

- [`math\filter\kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1587)

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  **Форма вызова [`kalman_predict_P`](../../docs/core_catalog/bindings/math.lm2#L1587):**

  ```lm2
  math\filter\fixkalman\kalman_predict_P(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict
  см.: kalman_predict_P_tuned

  </details>

  **Реализация C:** [fixkalman.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-489)

  Источник: [fixkalman.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1581) · [fixkalman.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1581)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_ec6b25e2fc8d4eb2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:185 (fixkalman: kalman_predict_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1581)

- [`math\filter\kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1822)

  Выполняет этап обновления/прогноза времени.

  **Форма вызова [`kalman_predict`](../../docs/core_catalog/bindings/math.lm2#L1822):**

  ```lm2
  math\filter\fixkalman\kalman_predict(input_kf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P

  </details>

  **Реализация в заголовке:** [fixkalman.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1816)

  Источник: [fixkalman.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1816) · [fixkalman.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1816)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_22b5f42230814278).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:212 (fixkalman: kalman_predict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1816)

- [`math\filter\kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1684)

  Выполняет этап обновления/прогнозирования времени только вектора состояния с интегрированием.

  **Форма вызова [`kalman_cpredict_x_uc`](../../docs/core_catalog/bindings/math.lm2#L1684):**

  ```lm2
  math\filter\fixkalman\kalman_cpredict_x_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполняет шаг обновления/прогнозирования времени только вектора состояния.

  см.: kalman_predict_uc
  см.: kalman_predict_tuned_uc

  </details>

  **Реализация C:** [fixkalman.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-459)

  Источник: [fixkalman.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-454) · [fixkalman.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-411) · [Адаптер LMX: math.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1669)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_faeecec4531fbf91).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:420 (fixkalman: kalman_cpredict_x_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1669)

- [`math\filter\kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1753)

  Выполняет этап обновления/прогнозирования времени непрерывного фильтра с интеграцией.

  **Форма вызова [`kalman_cpredict_uc`](../../docs/core_catalog/bindings/math.lm2#L1753):**

  ```lm2
  math\filter\fixkalman\kalman_cpredict_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: kalman_predict_x
  см.: kalman_predict_P

  </details>

  **Реализация в заголовке:** [fixkalman.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  Источник: [fixkalman.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-485) · [Адаптер LMX: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744) · [fixkalman.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_e595a5d704518d8c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:496 (fixkalman: kalman_cpredict_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1744)

- [`math\filter\kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1677)

  Выполняет этап обновления/прогнозирования в непрерывном времени только для ковариационной матрицы состояния с интегрированием.

  **Форма вызова [`kalman_cpredict_P_uc`](../../docs/core_catalog/bindings/math.lm2#L1677):**

  ```lm2
  math\filter\fixkalman\kalman_cpredict_P_uc(input_kf input_deltaT)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполняет этап обновления/прогнозирования времени только ковариационной матрицы состояния.

  см.: kalman_predict_uc
  см.: kalman_predict_P_tuned_uc

  </details>

  **Реализация C:** [fixkalman.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-552)

  Источник: [fixkalman.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-546) · [fixkalman.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-432) · [Адаптер LMX: math.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1669)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_01542b26020b10d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:441 (fixkalman: kalman_cpredict_P_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-441) · [Адаптер LMX: math.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1669)

- [`math\filter\kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1781)

  Выполняет этап обновления измерений.

  **Форма вызова [`kalman_correct_uc`](../../docs/core_catalog/bindings/math.lm2#L1781):**

  ```lm2
  math\filter\fixkalman\kalman_correct_uc(input_kf input_kfm)
  ```

  **Реализация в заголовке:** [fixkalman.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [Адаптер LMX: math.lm2:1772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1772)

  Источник: [fixkalman.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-545) · [Адаптер LMX: math.lm2:1772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1772) · [fixkalman.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [Адаптер LMX: math.lm2:1772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1772)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_76a11ec9c25b371d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:550 (fixkalman: kalman_correct_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-550) · [Адаптер LMX: math.lm2:1772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1772)

- [`math\filter\kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1739)

  Выполняет этап обновления измерений.

  **Форма вызова [`kalman_correct`](../../docs/core_catalog/bindings/math.lm2#L1739):**

  ```lm2
  math\filter\fixkalman\kalman_correct(input_kf input_kfm)
  ```

  **Реализация C:** [fixkalman.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-680)

  Источник: [fixkalman.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.c&lang=ru#line-675) · [fixkalman.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1730)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_8740c90190cacdde).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:268 (fixkalman: kalman_correct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1730)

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
          math\filter\fixkalman\kalman16_t: filter
          math\filter\fixkalman\kalman16_observation_t: observation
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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_scalar_measurement_update.lm3&lang=ru&ref=main#line-1)

<a id="purpose-state"></a>
## Состояние и параметры

Методы доступа возвращают матрицы, хранящиеся внутри фильтра. Их время жизни связано с фильтром; изменение матрицы меняет данные последующих шагов.

**Аргументы:** `kf`, `kfm` — Фильтр или модель измерений, из которых получают матрицы. Возвращаемые адреса относятся к их внутренним данным: изменения этих матриц меняют модель.

- [`math\filter\kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1919)

  Получает pointer на вектор шума системного процесса.

  **Результат:** Вектор шума процесса.

  **Форма вызова [`kalman_get_system_process_noise_uc`](../../docs/core_catalog/bindings/math.lm2#L1919):**

  ```lm2
  math\filter\fixkalman\kalman_get_system_process_noise_uc(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:1905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1905)

  Источник: [fixkalman.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-589) · [Адаптер LMX: math.lm2:1905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1905) · [fixkalman.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:1905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1905)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_be261444cb0a1ffa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:595 (fixkalman: kalman_get_system_process_noise_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:1905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1905)

- [`math\filter\kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1793)

  Получает pointer на матрицу шума процесса R.

  **Результат:** Матрица шума процесса R.

  **Форма вызова [`kalman_get_observation_process_noise`](../../docs/core_catalog/bindings/math.lm2#L1793):**

  ```lm2
  math\filter\fixkalman\kalman_get_observation_process_noise(input_kfm)
  ```

  **Реализация в заголовке:** [fixkalman.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [Адаптер LMX: math.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1786)

  Источник: [fixkalman.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1786) · [fixkalman.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [Адаптер LMX: math.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_eb3263a178f10571).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:382 (fixkalman: kalman_get_observation_process_noise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-382) · [Адаптер LMX: math.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1786)

- [`math\filter\kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1833)

  Получает pointer на входную ковариационную матрицу P.

  **Результат:** Входная ковариационная матрица.

  **Форма вызова [`kalman_get_input_covariance`](../../docs/core_catalog/bindings/math.lm2#L1833):**

  ```lm2
  math\filter\fixkalman\kalman_get_input_covariance(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  Источник: [fixkalman.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-327) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826) · [fixkalman.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_5cac032959d295bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:333 (fixkalman: kalman_get_input_covariance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

- [`math\filter\kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1840)

  Получает pointer на входную матрицу перехода B.

  **Результат:** Входная матрица перехода B.

  **Форма вызова [`kalman_get_input_transition`](../../docs/core_catalog/bindings/math.lm2#L1840):**

  ```lm2
  math\filter\fixkalman\kalman_get_input_transition(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  Источник: [fixkalman.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826) · [fixkalman.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_0be482e1702e9ed3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:322 (fixkalman: kalman_get_input_transition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-322) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

- [`math\filter\kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1847)

  Получает pointer на входной вектор u.

  **Результат:** Входной вектор u.

  **Форма вызова [`kalman_get_input_vector`](../../docs/core_catalog/bindings/math.lm2#L1847):**

  ```lm2
  math\filter\fixkalman\kalman_get_input_vector(input_kf)
  ```

  <a id="worked-capi_dc9d63e9766d5445"></a>
  **Пример на LMX · `kalman_get_input_vector`**

  Сохраним адрес, возвращённый `kalman_get_input_vector`, и проверим его перед обращением к данным.

  ```lm2
  @math\filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16: address := math\filter\fixkalman\kalman_get_input_vector(kf)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [fixkalman.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  Источник: [fixkalman.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826) · [fixkalman.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_dc9d63e9766d5445).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:311 (fixkalman: kalman_get_input_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

- [`math\filter\kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1811)

  Получает pointer на матрицу преобразования измерений H.

  **Результат:** Матрица преобразования измерений H.

  **Форма вызова [`kalman_get_observation_transformation`](../../docs/core_catalog/bindings/math.lm2#L1811):**

  ```lm2
  math\filter\fixkalman\kalman_get_observation_transformation(input_kfm)
  ```

  **Реализация в заголовке:** [fixkalman.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1804)

  Источник: [fixkalman.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-365) · [Адаптер LMX: math.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1804) · [fixkalman.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1804)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_5db71cdc219d6f46).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:371 (fixkalman: kalman_get_observation_transformation)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1804)

- [`math\filter\kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1800)

  Получает pointer на вектор измерения z.

  **Результат:** Вектор измерения z.

  **Форма вызова [`kalman_get_observation_vector`](../../docs/core_catalog/bindings/math.lm2#L1800):**

  ```lm2
  math\filter\fixkalman\kalman_get_observation_vector(input_kfm)
  ```

  **Реализация в заголовке:** [fixkalman.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [Адаптер LMX: math.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1786)

  Источник: [fixkalman.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-354) · [Адаптер LMX: math.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1786) · [fixkalman.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [Адаптер LMX: math.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_50c7ac983bcc3772).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:360 (fixkalman: kalman_get_observation_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-360) · [Адаптер LMX: math.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1786)

- [`math\filter\kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1854)

  Получает pointer на матрицу перехода состояний A.

  **Результат:** Матрица перехода состояний А.

  **Форма вызова [`kalman_get_state_transition`](../../docs/core_catalog/bindings/math.lm2#L1854):**

  ```lm2
  math\filter\fixkalman\kalman_get_state_transition(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  Источник: [fixkalman.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826) · [fixkalman.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_91cfaad17e702608).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:289 (fixkalman: kalman_get_state_transition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

- [`math\filter\kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1894)

  Получает pointer на матрицу перехода состояний A.

  **Результат:** Матрица перехода состояний А.

  **Форма вызова [`kalman_get_state_transition_uc`](../../docs/core_catalog/bindings/math.lm2#L1894):**

  ```lm2
  math\filter\fixkalman\kalman_get_state_transition_uc(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1887)

  Источник: [fixkalman.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-567) · [Адаптер LMX: math.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1887) · [fixkalman.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1887)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_9bd284fa14da9058).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:573 (fixkalman: kalman_get_state_transition_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1887)

- [`math\filter\kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1861)

  Получает pointer на вектор состояния x.

  **Результат:** Вектор состояния x.

  **Форма вызова [`kalman_get_state_vector`](../../docs/core_catalog/bindings/math.lm2#L1861):**

  ```lm2
  math\filter\fixkalman\kalman_get_state_vector(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  Источник: [fixkalman.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826) · [fixkalman.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_a9346de9013bf90a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:278 (fixkalman: kalman_get_state_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1826)

- [`math\filter\kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1901)

  Получает pointer на вектор состояния x.

  **Результат:** Вектор состояния x.

  **Форма вызова [`kalman_get_state_vector_uc`](../../docs/core_catalog/bindings/math.lm2#L1901):**

  ```lm2
  math\filter\fixkalman\kalman_get_state_vector_uc(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [Адаптер LMX: math.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1887)

  Источник: [fixkalman.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-556) · [Адаптер LMX: math.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1887) · [fixkalman.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [Адаптер LMX: math.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1887)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_5a3c64675543ae11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:562 (fixkalman: kalman_get_state_vector_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-562) · [Адаптер LMX: math.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1887)

- [`math\filter\kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1872)

  Получает pointer на ковариационную матрицу системы P.

  **Результат:** Ковариационная матрица системы.

  **Форма вызова [`kalman_get_system_covariance`](../../docs/core_catalog/bindings/math.lm2#L1872):**

  ```lm2
  math\filter\fixkalman\kalman_get_system_covariance(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1865)

  Источник: [fixkalman.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1865) · [fixkalman.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1865)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_d2e869bc22b8ffa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:300 (fixkalman: kalman_get_system_covariance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1865)

- [`math\filter\kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1912)

  Получает pointer на ковариационную матрицу системы P.

  **Результат:** Ковариационная матрица системы.

  **Форма вызова [`kalman_get_system_covariance_uc`](../../docs/core_catalog/bindings/math.lm2#L1912):**

  ```lm2
  math\filter\fixkalman\kalman_get_system_covariance_uc(input_kf)
  ```

  **Реализация в заголовке:** [fixkalman.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [Адаптер LMX: math.lm2:1905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1905)

  Источник: [fixkalman.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-578) · [Адаптер LMX: math.lm2:1905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1905) · [fixkalman.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [Адаптер LMX: math.lm2:1905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1905)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_479e4bfcdc8e514b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Фильтр Калмана](https://ru.wikipedia.org/wiki/%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80_%D0%9A%D0%B0%D0%BB%D0%BC%D0%B0%D0%BD%D0%B0) · [Исходник C: fixkalman.h:584 (fixkalman: kalman_get_system_covariance_uc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffixkalman%2Ffixkalman.h&lang=ru#line-584) · [Адаптер LMX: math.lm2:1905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1905)

<a id="example-capi_a9346de9013bf90a"></a>
### Пример на LMX · `kalman_get_state_vector`

Фильтр Калмана хранит оценку двух величин, например положения и скорости. После инициализации обе оценки равны нулю.

```lm2
CurrentEstimate:
    @math\filter\fixkalman\kalman16_t: filter
    return: @math\filter\fixkalman\LEAF_RETURNS_NONNULL_NONNULL_HOT_PURE_EXTERN_INLINE_KALMAN_mf16
    run:
        return: math\filter\fixkalman\kalman_get_state_vector(filter)
```

Получаем указатель на столбец из двух чисел внутри фильтра. Он действителен, пока существует фильтр. Для сохранения старой оценки скопируйте значения.

[`kalman_get_state_vector`](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#method-capi_a9346de9013bf90a) · [Исходные данные](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/control_extra_fixkalman.help.lm2#L106)

**Практические примеры**

- [Уточнение скалярной оценки Калманом](../../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#scenario-more_science_scalar_measurement_update)
