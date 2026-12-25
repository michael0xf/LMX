# Тензоры

Тензоры — библиотеки mint и utensil.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `tensor`.

Тензор сочетает массив значений с формой. Перед операцией проверьте размеры осей и выберите нужное действие: поэлементную арифметику, матричное умножение или свёртку по оси. Операции модели дополнительно используют параметры слоёв и промежуточное состояние.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| mint | [Справка](../../docs/core_catalog/bindings/tensors_mint.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/tensor.lm2#L4) | Компактная реализация тензоров и исполнения нейронных сетей. |
| utensil | [Справка](../../docs/core_catalog/bindings/tensors_utensil.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/tensor.lm2#L984) | Тензорные операции и утилиты нейронных сетей. |

## Содержание

- [Тензоры, память и сериализация](#purpose-storage)
- [Формы и перестановки осей](#purpose-shape)
- [Поэлементные и матричные вычисления](#purpose-arithmetic)
- [Активации](#purpose-activation)
- [Свёртки и pooling](#purpose-convolution)
- [Рекуррентные слои](#purpose-recurrent)
- [Построение и выполнение модели](#purpose-model)
- [Обучение и градиенты](#purpose-training)
- [Генерация случайных значений](#purpose-utilities)

<a id="purpose-storage"></a>
## Тензоры, память и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `t` | Тензор с формой и хранилищем; `retain` сохраняет ссылку, `clone` копирует данные, `free` освобождает ссылку. |
| `ndim`, `dim` | Число осей и массив их размеров; число элементов равно произведению размеров. |
| `dev` | Устройство хранения/вычисления CPU или GPU для создаваемого/переносимого тензора. |
| `data`, `in`, `out` | Исходные значения либо потоки чтения/записи тензора. |

- [`tensor.ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2119)

  **Форма вызова [`ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2119):**

  ```lm2
  tensor.utensil\ut_metal_ctx()
  ```

  **Реализация в заголовке — варианты исходников:** [utensil.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-887) · [LMX adapter: tensor.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2114) · [utensil.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-904) · [LMX adapter: tensor.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2114)

  Источник: [utensil.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-887) · [LMX adapter: tensor.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2114)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_91e37f5c9f132766).

  <a id="reading-method-capi_91e37f5c9f132766"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L2094)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L2094):**

  ```lm2
  tensor.utensil\ut_to_device(input_t input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-965) · [LMX adapter: tensor.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2084)

  Источник: [utensil.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-965) · [LMX adapter: tensor.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2084)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_67a6f7bf3b9345ba).

  <a id="reading-method-capi_67a6f7bf3b9345ba"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2582)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2582):**

  ```lm2
  tensor.utensil\ut_sync_gpu(input_t)
  ```

  **Реализация в заголовке:** [utensil.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-959) · [LMX adapter: tensor.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

  Источник: [utensil.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-959) · [LMX adapter: tensor.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_f86d061c889c1f2e).

  <a id="reading-method-capi_f86d061c889c1f2e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2573)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2573):**

  ```lm2
  tensor.utensil\ut_sync_cpu(input_t)
  ```

  **Реализация в заголовке:** [utensil.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-944) · [LMX adapter: tensor.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

  Источник: [utensil.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-944) · [LMX adapter: tensor.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_16a0c5871a4194d9).

  <a id="reading-method-capi_16a0c5871a4194d9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2552)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2552):**

  ```lm2
  tensor.utensil\ut_retain(input_t)
  ```

  **Реализация в заголовке:** [utensil.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1052) · [LMX adapter: tensor.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2534)

  Источник: [utensil.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1052) · [LMX adapter: tensor.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2534)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e856da260d74f016).

  <a id="reading-method-capi_e856da260d74f016"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1060)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1060):**

  ```lm2
  tensor.utensil\ut_alloc(input_ndim input_dim input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-993) · [LMX adapter: tensor.lm2:1047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1047)

  Источник: [utensil.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-993) · [LMX adapter: tensor.lm2:1047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1047)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_59c8723362d40f5e).

  <a id="reading-method-capi_59c8723362d40f5e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2543)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2543):**

  ```lm2
  tensor.utensil\ut_clone(input_t)
  ```

  <a id="worked-capi_8dbff3b9f9b59fd7"></a>
  **Пример на LMX · `ut_clone`**

  Сохраним адрес, возвращённый `ut_clone`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.utensil\ut_tensor tensor.utensil\ut_clone(t)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [utensil.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1027) · [LMX adapter: tensor.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2534)

  Источник: [utensil.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1027) · [LMX adapter: tensor.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2534)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8dbff3b9f9b59fd7).

  <a id="reading-method-capi_8dbff3b9f9b59fd7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2564)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2564):**

  ```lm2
  tensor.utensil\ut_free(input_t)
  ```

  **Реализация в заголовке:** [utensil.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1035) · [LMX adapter: tensor.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

  Источник: [utensil.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1035) · [LMX adapter: tensor.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_14e57780f153cdb9).

  <a id="reading-method-capi_14e57780f153cdb9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1042)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1042):**

  ```lm2
  tensor.utensil\ut_from_data(input_ndim input_dim input_data input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1020) · [LMX adapter: tensor.lm2:1027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1027)

  Источник: [utensil.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1020) · [LMX adapter: tensor.lm2:1027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9c43ada477b4cb96).

  <a id="reading-method-capi_9c43ada477b4cb96"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1145)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1145):**

  ```lm2
  tensor.utensil\ut_linear_alloc(input_in input_out input_bias input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1330) · [LMX adapter: tensor.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1131)

  Источник: [utensil.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1330) · [LMX adapter: tensor.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c3b73b76ae911add).

  <a id="reading-method-capi_c3b73b76ae911add"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2282)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2282):**

  ```lm2
  tensor.utensil\ut_linear_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1385) · [LMX adapter: tensor.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2274)

  Источник: [utensil.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1385) · [LMX adapter: tensor.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2274) · [utensil.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-32) · [LMX adapter: tensor.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2274)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_11f1a742d3eaf85c).

  <a id="reading-method-capi_11f1a742d3eaf85c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1022)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1022):**

  ```lm2
  tensor.utensil\ut_shape_new(input_ndim input_dim)
  ```

  **Реализация в заголовке:** [utensil.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-932) · [LMX adapter: tensor.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1011)

  Источник: [utensil.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-932) · [LMX adapter: tensor.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1011)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_dcdb4f3d7d3283e1).

  <a id="reading-method-capi_dcdb4f3d7d3283e1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Исходный тензор либо массив из `num_inputs` тензоров объединения. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Число осей и размеры новой формы; reshape сохраняет число элементов. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Выбранные оси, их число, границы и шаги среза. |
| `target_height`, `target_width`, `splits`, `n_split` | Размер изображения после resize либо длины частей и их число при split. |

- [`tensor.ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L2110)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L2110):**

  ```lm2
  tensor.utensil\ut_index(input_s input_idx)
  ```

  **Реализация в заголовке:** [utensil.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-938) · [LMX adapter: tensor.lm2:2099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2099)

  Источник: [utensil.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-938) · [LMX adapter: tensor.lm2:2099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2099)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_14388960473b2af6).

  <a id="reading-method-capi_14388960473b2af6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1892)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1892):**

  ```lm2
  tensor.utensil\ut_view(input_t input_ndim input_dim)
  ```

  **Реализация в заголовке:** [utensil.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1054) · [LMX adapter: tensor.lm2:1879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1879)

  Источник: [utensil.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1054) · [LMX adapter: tensor.lm2:1879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1879)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_28e70ff3070ea79c).

  <a id="reading-method-capi_28e70ff3070ea79c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L564)

  Объединение нескольких тензоров на определенной оси

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L564):**

  ```lm2
  tensor.mint\mt_concat(input_inputs input_num_inputs input_axis)
  ```

  **Реализация в заголовке:** [mint.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1322) · [LMX adapter: tensor.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-550)

  Источник: [mint.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-229) · [LMX adapter: tensor.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-550) · [mint.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-230) · [LMX adapter: tensor.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-550)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_cb788388ea32c9f6).

  <a id="reading-method-capi_cb788388ea32c9f6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L293)

  Изменение размера изображения до определенной цели с использованием билинейной интерполяции

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L293):**

  ```lm2
  tensor.mint\mt_image_resize(input_t input_target_height input_target_width)
  ```

  <a id="worked-capi_790bfbde82b171bc"></a>
  **Пример на LMX · `mt_image_resize`**

  Сохраним адрес, возвращённый `mt_image_resize`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.mint\mt_tensor tensor.mint\mt_image_resize(t target_height target_width)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1723) · [LMX adapter: tensor.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-279)

  Источник: [mint.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-242) · [LMX adapter: tensor.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-279) · [mint.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-243) · [LMX adapter: tensor.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-279)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_790bfbde82b171bc).

  <a id="reading-method-capi_790bfbde82b171bc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L438)

  Основная function перестановки, которая выбирает подходящую реализацию

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L438):**

  ```lm2
  tensor.mint\mt_tensor_permute_dims(input_t input_dims)
  ```

  **Реализация в заголовке:** [mint.h:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2660) · [LMX adapter: tensor.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-425)

  Источник: [mint.h:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2659) · [LMX adapter: tensor.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-425) · [mint.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-312) · [LMX adapter: tensor.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-425)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_eb0c11df479e7466).

  <a id="reading-method-capi_eb0c11df479e7466"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L457)

  Измените форму тензора на месте. Старая и новая форма должны быть совместимыми.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L457):**

  ```lm2
  tensor.mint\mt_tensor_reshape_inplace(input_t input_new_shape input_new_ndim)
  ```

  **Реализация в заголовке:** [mint.h:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3070) · [LMX adapter: tensor.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-443)

  Источник: [mint.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-315) · [LMX adapter: tensor.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-443) · [mint.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-316) · [LMX adapter: tensor.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-443)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_73d23ad378630020).

  <a id="reading-method-capi_73d23ad378630020"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L500)

  Тензорный срез

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L500):**

  ```lm2
  tensor.mint\mt_tensor_slice(input_t input_starts input_ends input_axes input_steps input_num_axes)
  ```

  **Реализация в заголовке:** [mint.h:2883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2883) · [LMX adapter: tensor.lm2:482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-482)

  Источник: [mint.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-318) · [LMX adapter: tensor.lm2:482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-482) · [mint.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-319) · [LMX adapter: tensor.lm2:482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-482)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_ad9ec8914531a3dc).

  <a id="reading-method-capi_ad9ec8914531a3dc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L402)

  Разбить тензор на части `n_split`

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L402):**

  ```lm2
  tensor.mint\mt_tensor_split(input_t input_axis input_splits input_n_split input_out)
  ```

  **Реализация в заголовке:** [mint.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3095) · [LMX adapter: tensor.lm2:384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-384)

  Источник: [mint.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-321) · [LMX adapter: tensor.lm2:384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-384) · [mint.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-322) · [LMX adapter: tensor.lm2:384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-384)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_33e9a4129d882ff6).

  <a id="reading-method-capi_33e9a4129d882ff6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L789)

  Сжать тензор по заданной оси

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L789):**

  ```lm2
  tensor.mint\mt_tensor_squeeze_inplace(input_t)
  ```

  **Реализация в заголовке:** [mint.h:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3160) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  Источник: [mint.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-326) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724) · [mint.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-327) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_62863910810296d9).

  <a id="reading-method-capi_62863910810296d9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L195)

  Разжать по заданной оси

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L195):**

  ```lm2
  tensor.mint\mt_tensor_unsqueeze_inplace(input_t input_axis)
  ```

  **Реализация в заголовке:** [mint.h:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3152) · [LMX adapter: tensor.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-183)

  Источник: [mint.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-324) · [LMX adapter: tensor.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-183) · [mint.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-325) · [LMX adapter: tensor.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_2c4717a9147186af).

  <a id="reading-method-capi_2c4717a9147186af"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L1908)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L1908):**

  ```lm2
  tensor.utensil\ut_reshape(input_t input_ndim input_dims)
  ```

  **Реализация в заголовке:** [utensil.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1067) · [LMX adapter: tensor.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1896)

  Источник: [utensil.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1067) · [LMX adapter: tensor.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1896)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_37b2071d37fb5f49).

  <a id="reading-method-capi_37b2071d37fb5f49"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L1941)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L1941):**

  ```lm2
  tensor.utensil\ut_transpose(input_t input_dim0 input_dim1)
  ```

  **Реализация в заголовке:** [utensil.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1073) · [LMX adapter: tensor.lm2:1929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1929)

  Источник: [utensil.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1073) · [LMX adapter: tensor.lm2:1929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1929)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9f400dfdb6cb70cf).

  <a id="reading-method-capi_9f400dfdb6cb70cf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.


<a id="family-nn-pointwise"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `t`, `input` | Тензоры-операнды; `mt_mul` — поэлементное произведение. |
| `out`, `n` | В низкоуровневых векторных формах — выходной буфер и число элементов. |
| `mu`, `std` | По три значения среднего и стандартного отклонения для RGB-нормализации изображения. |
| `alpha`, `beta`, `k`, `size` | Коэффициенты и размер окна local response normalization. |
| `pads`, `mode`, `x_scale`, `y_scale` | Дополнение границ/режим и коэффициенты изменения ширины/высоты изображения. |

- [`tensor.ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1824)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1824):**

  ```lm2
  tensor.utensil\ew_unary(input_a input_kern input_fn)
  ```

  **Реализация в заголовке:** [utensil.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1167) · [LMX adapter: tensor.lm2:1810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1810)

  Источник: [utensil.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1167) · [LMX adapter: tensor.lm2:1810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1810)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2b46ff4a774d494d).

  <a id="reading-method-capi_2b46ff4a774d494d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L2061)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L2061):**

  ```lm2
  tensor.utensil\ew_binary(input_a input_b input_kern input_fn)
  ```

  **Реализация в заголовке:** [utensil.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1182) · [LMX adapter: tensor.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2046)

  Источник: [utensil.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1182) · [LMX adapter: tensor.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_085c65e734954d94).

  <a id="reading-method-capi_085c65e734954d94"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1858)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1858):**

  ```lm2
  tensor.utensil\ut_scale(input_a input_s)
  ```

  **Реализация в заголовке:** [utensil.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1213) · [LMX adapter: tensor.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1847)

  Источник: [utensil.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1213) · [LMX adapter: tensor.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_baa56d9d476e3853).

  <a id="reading-method-capi_baa56d9d476e3853"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1236)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1236):**

  ```lm2
  tensor.utensil\ew_add(input_out input_a input_b input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1155) · [LMX adapter: tensor.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

  Источник: [utensil.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1155) · [LMX adapter: tensor.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e871f22b6286960e).

  <a id="reading-method-capi_e871f22b6286960e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1248)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1248):**

  ```lm2
  tensor.utensil\ew_div(input_out input_a input_b input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1164) · [LMX adapter: tensor.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

  Источник: [utensil.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1164) · [LMX adapter: tensor.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_4fd522c4c1c363b1).

  <a id="reading-method-capi_4fd522c4c1c363b1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1289)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1289):**

  ```lm2
  tensor.utensil\ew_exp(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1134) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  Источник: [utensil.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1134) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_6dd67b0735212499).

  <a id="reading-method-capi_6dd67b0735212499"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1260)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1260):**

  ```lm2
  tensor.utensil\ew_mul(input_out input_a input_b input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1161) · [LMX adapter: tensor.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

  Источник: [utensil.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1161) · [LMX adapter: tensor.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_02ce32afc8026286).

  <a id="reading-method-capi_02ce32afc8026286"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1322)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1322):**

  ```lm2
  tensor.utensil\ew_neg(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1131) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  Источник: [utensil.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1131) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_267b0ee571ca14e8).

  <a id="reading-method-capi_267b0ee571ca14e8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1272)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1272):**

  ```lm2
  tensor.utensil\ew_sub(input_out input_a input_b input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1158) · [LMX adapter: tensor.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

  Источник: [utensil.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1158) · [LMX adapter: tensor.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_6f1f2850407cd481).

  <a id="reading-method-capi_6f1f2850407cd481"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L642)

  Поэлементное сложение

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L642):**

  ```lm2
  tensor.mint\mt_add(input_a input_b)
  ```

  **Реализация в заголовке:** [mint.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1233) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  Источник: [mint.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-220) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630) · [mint.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-221) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_fc09cdc183d52517).

  <a id="reading-method-capi_fc09cdc183d52517"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L654)

  Поэлементное деление

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L654):**

  ```lm2
  tensor.mint\mt_div(input_a input_b)
  ```

  **Реализация в заголовке:** [mint.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1689) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  Источник: [mint.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-235) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630) · [mint.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-236) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_68f8dd7124abbc89).

  <a id="reading-method-capi_68f8dd7124abbc89"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L626)

  Поэлементное возведение в степень

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L626):**

  ```lm2
  tensor.mint\mt_exp(input_a)
  ```

  <a id="worked-capi_4587ad6c4485d03e"></a>
  **Пример на LMX · `mt_exp`**

  Сохраним адрес, возвращённый `mt_exp`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.mint\mt_tensor tensor.mint\mt_exp(a)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1694) · [LMX adapter: tensor.lm2:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-615)

  Источник: [mint.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-237) · [LMX adapter: tensor.lm2:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-615) · [mint.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-238) · [LMX adapter: tensor.lm2:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-615)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_4587ad6c4485d03e).

  <a id="reading-method-capi_4587ad6c4485d03e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L420)

  Стандартизируйте изображение тензора RGB. И mu, и std должны иметь элементы 3.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L420):**

  ```lm2
  tensor.mint\mt_image_standardize(input_t input_mu input_std)
  ```

  **Реализация в заголовке:** [mint.h:1798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1798) · [LMX adapter: tensor.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-407)

  Источник: [mint.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-245) · [LMX adapter: tensor.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-407) · [mint.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-246) · [LMX adapter: tensor.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_1a1fc643fdb3f324).

  <a id="reading-method-capi_1a1fc643fdb3f324"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L217)

  Местная норма реагирования, представленная в статье AlexNet.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L217):**

  ```lm2
  tensor.mint\mt_local_response_norm(input_t input_size input_alpha input_beta input_k)
  ```

  **Реализация в заголовке:** [mint.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1875) · [LMX adapter: tensor.lm2:200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-200)

  Источник: [mint.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-252) · [LMX adapter: tensor.lm2:200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-200) · [mint.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-253) · [LMX adapter: tensor.lm2:200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-200)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_b29a051fc5257f8b).

  <a id="reading-method-capi_b29a051fc5257f8b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L678)

  Поэлементное умножение

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L678):**

  ```lm2
  tensor.mint\mt_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [mint.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2453) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  Источник: [mint.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-266) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630) · [mint.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-267) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_450a7a5d21c3a3c2).

  <a id="reading-method-capi_450a7a5d21c3a3c2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L690)

  Поэлементное вычитание

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L690):**

  ```lm2
  tensor.mint\mt_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [mint.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2804) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  Источник: [mint.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-277) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630) · [mint.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-278) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_1fa233b5800a3352).

  <a id="reading-method-capi_1fa233b5800a3352"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L705)

  Клонировать тензор. Новый тензор будет управлять собственной областью memory для своих данных.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L705):**

  ```lm2
  tensor.mint\mt_tensor_clone(input_t)
  ```

  **Реализация в заголовке:** [mint.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-744) · [LMX adapter: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694)

  Источник: [mint.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-297) · [LMX adapter: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694) · [mint.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-299) · [LMX adapter: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_62bcc0a0d156c544).

  <a id="reading-method-capi_62bcc0a0d156c544"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L720)

  Получить количество элементов тензора

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L720):**

  ```lm2
  tensor.mint\mt_tensor_count_element(input_t)
  ```

  **Реализация в заголовке:** [mint.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-748) · [LMX adapter: tensor.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-709)

  Источник: [mint.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-300) · [LMX adapter: tensor.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-709) · [mint.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-301) · [LMX adapter: tensor.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-709)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_8ec8ab463f0558b0).

  <a id="reading-method-capi_8ec8ab463f0558b0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L756)

  Вспомогательная function для печати сводки тензора

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L756):**

  ```lm2
  tensor.mint\mt_tensor_debug_info(input_t)
  ```

  **Реализация в заголовке:** [mint.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3226) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  Источник: [mint.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-302) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724) · [mint.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-303) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_d3f80f258667dbd9).

  <a id="reading-method-capi_d3f80f258667dbd9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L477)

  Эта function дополняет тензор размерами до 4.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L477):**

  ```lm2
  tensor.mint\mt_tensor_pad(input_t input_pads input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  constant_val: значение постоянного заполнения (не используется в режиме отражения).

  </details>

  **Реализация в заголовке:** [mint.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2271) · [LMX adapter: tensor.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-462)

  Источник: [mint.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2264) · [LMX adapter: tensor.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-462) · [mint.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-310) · [LMX adapter: tensor.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-462)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_545a72391594ef55).

  <a id="reading-method-capi_545a72391594ef55"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L778)

  Распечатать представление тензорного содержимого

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L778):**

  ```lm2
  tensor.mint\mt_tensor_print(input_t)
  ```

  **Реализация в заголовке:** [mint.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3035) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  Источник: [mint.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-313) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724) · [mint.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-314) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_927be6f2cd9bff60).

  <a id="reading-method-capi_927be6f2cd9bff60"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L161)

  4D-тензор с повышенной дискретизацией (NCHW, пакет изображений). Режим масштабирования 0: ближайший, 1: билинейный.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L161):**

  ```lm2
  tensor.mint\mt_upsample(input_input input_x_scale input_y_scale input_mode)
  ```

  **Реализация в заголовке:** [mint.h:2813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2813) · [LMX adapter: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144)

  Источник: [mint.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-281) · [LMX adapter: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144) · [mint.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-283) · [LMX adapter: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_3836ad0fea24b776).

  <a id="reading-method-capi_3836ad0fea24b776"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2451)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2451):**

  ```lm2
  tensor.utensil\ut_add(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1209) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  Источник: [utensil.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1209) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_52be36968b5e4ae4).

  <a id="reading-method-capi_52be36968b5e4ae4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2461)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2461):**

  ```lm2
  tensor.utensil\ut_div(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1212) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  Источник: [utensil.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1212) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_45efe6caa18951e8).

  <a id="reading-method-capi_45efe6caa18951e8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2374)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2374):**

  ```lm2
  tensor.utensil\ut_exp(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1202) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  Источник: [utensil.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1202) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_f00218bf6cf6b71e).

  <a id="reading-method-capi_f00218bf6cf6b71e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2481)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2481):**

  ```lm2
  tensor.utensil\ut_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1211) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  Источник: [utensil.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1211) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c7ddaab11bb2a9e5).

  <a id="reading-method-capi_c7ddaab11bb2a9e5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2401)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2401):**

  ```lm2
  tensor.utensil\ut_neg(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1201) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  Источник: [utensil.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1201) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_09ef332fb7fb77ea).

  <a id="reading-method-capi_09ef332fb7fb77ea"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2491)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2491):**

  ```lm2
  tensor.utensil\ut_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1210) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  Источник: [utensil.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1210) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_cc64f09763cab961).

  <a id="reading-method-capi_cc64f09763cab961"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="example-capi_8ec8ab463f0558b0"></a>
#### Пример на LMX · `mt_tensor_count_element`

На CPU хранится тензор с размерами 2 × 3 × 4. Узнаем число элементов, чтобы обойти их по одному.

```lm2
TensorElements:
    samples :@tensor.mint\mt_tensor
    return: int
    run:
        return: tensor.mint\mt_tensor_count_element(samples)
```

Получим 24. При последовательном чтении нумерация идёт от 0 до 23.

[`mt_tensor_count_element`](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_8ec8ab463f0558b0) · [Исходные данные](../../docs/core_catalog/bindings/tensors_mint.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/tensors_mint.help.lm2#L64)

**Практические примеры**

- [Произведение матриц Mint](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#scenario-more_science_mint_matrix_product)

<a id="family-nn-matrix"></a>
### Матричные произведения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Две матрицы; число столбцов первой после транспонирования равно числу строк второй. |
| `ta`, `tb` | Признаки транспонирования операндов перед умножением. |
| `m`, `n`, `k`, `c` | В `gemm` результат `c` имеет размер m×n, внутренняя размерность произведения — k. |

- [`tensor.gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1006)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1006):**

  ```lm2
  tensor.utensil\gemm(input_a input_b input_c input_m input_n input_k input_ta input_tb)
  ```

  **Реализация в заголовке:** [utensil.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1235) · [LMX adapter: tensor.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-988)

  Источник: [utensil.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1235) · [LMX adapter: tensor.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-988)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0b91f3608b77d01b).

  <a id="reading-method-capi_0b91f3608b77d01b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L666)

  Умножение матриц. И a, и b должны иметь размеры 2.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L666):**

  ```lm2
  tensor.mint\mt_matmul(input_a input_b)
  ```

  <a id="worked-capi_0a4443a4477ca02f"></a>
  **Пример на LMX · `mt_matmul`**

  Сохраним адрес, возвращённый `mt_matmul`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.mint\mt_tensor tensor.mint\mt_matmul(a b)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2171) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  Источник: [mint.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-255) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630) · [mint.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-256) · [LMX adapter: tensor.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-630)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_0a4443a4477ca02f).

  <a id="reading-method-capi_0a4443a4477ca02f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

  <a id="scenario-more_science_mint_matrix_product"></a>
  **Произведение матриц Mint**

  Перемножим матрицы [[1,2],[3,4]] и [[2,0],[1,2]], обе размером 2×2. Их элементы записаны по строкам.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/tensor.lm2"

  MintMatrixProduct:
      return: int
      run:
          shape :[2]int [2, 2]
          [4]float:
              av := [1, 2, 3, 4]
              bv := [2, 0, 1, 2]
              expected := [4, 4, 10, 8]
          @tensor.mint\mt_tensor:
              a := tensor.mt_tensor_alloc_values(@shape[0] 2 @av[0])
              b := tensor.mt_tensor_alloc_values(@shape[0] 2 @bv[0])
          standard.assert(a != 0 && b != 0)
          out :@tensor.mint\mt_tensor tensor.mt_matmul(a b)
          standard.assert(out != 0)
          standard.assert(out\ndim = 2 && out\shape[0] = 2 && out\shape[1] = 2)
          i :int 0
          while: i < 4
              standard.assert(out\data[i] = expected[i])
              i := i + 1
          tensor.mt_tensor_free(out)
          tensor.mt_tensor_free(b)
          tensor.mt_tensor_free(a)
          standard.puts("matrix product = [[4, 4], [10, 8]]")
          return: 0
  ```

  Получаем [[4,4],[10,8]]. Проверим каждую координату и освободим оба входных тензора и отдельный результат.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.lm3&lang=ru&ref=main#line-1)

- [`tensor.ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2471)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2471):**

  ```lm2
  tensor.utensil\ut_matmul(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1250) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  Источник: [utensil.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1250) · [LMX adapter: tensor.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e277d14a04d4b4e4).

  <a id="reading-method-capi_e277d14a04d4b4e4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

  <a id="scenario-more_science_utensil_matrix_product"></a>
  **Произведение матриц Utensil**

  Перемножим матрицы [[1,2],[3,4]] и [[2,0],[1,2]], обе размером 2×2. Их элементы записаны по строкам.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/tensors_utensil.lm2"

  UtensilMatrixProduct:
      return: int
      run:
          shape :[2]int [2, 2]
          [4]float:
              av := [1, 2, 3, 4]
              bv := [2, 0, 1, 2]
              expected := [4, 4, 10, 8]
          @tensor.utensil\ut_tensor:
              a := tensor.ut_from_data(2 @shape[0] @av[0] tensors_utensil.cpuDevice())
              b := tensor.ut_from_data(2 @shape[0] @bv[0] tensors_utensil.cpuDevice())
          standard.assert(a != 0 && b != 0)
          out :@tensor.utensil\ut_tensor tensor.ut_matmul(a b)
          standard.assert(out != 0)
          standard.assert(out\shape\ndim = 2 && out\shape\shape[0] = 2 && out\shape\shape[1] = 2)
          i :int 0
          while: i < 4
              standard.assert(out\data[i] = expected[i])
              i := i + 1
          tensor.ut_free(out)
          tensor.ut_free(b)
          tensor.ut_free(a)
          standard.puts("matrix product = [[4, 4], [10, 8]]")
          return: 0
  ```

  Получаем [[4,4],[10,8]]. Проверим каждую координату и освободим оба входных тензора и отдельный результат.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.lm3&lang=ru&ref=main#line-1)

- [`tensor.ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L2079)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L2079):**

  ```lm2
  tensor.utensil\ut_matmul_t(input_a input_b input_ta input_tb)
  ```

  **Реализация в заголовке:** [utensil.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1301) · [LMX adapter: tensor.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2066)

  Источник: [utensil.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1301) · [LMX adapter: tensor.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2066)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_adbce6f8dc6ef61d).

  <a id="reading-method-capi_adbce6f8dc6ef61d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `model`, `name` | Модель и имя нужного входа/выхода. |
| `x`, `t`, `w`, `b` | Входной тензор, веса и bias; affine вычисляет матричное произведение и прибавляет bias по выходным координатам. |
| `l`, `cache`, `training` | Слой, сохраняемые промежуточные значения и режим обучения. |
| `callbak`, `data`, `kind` | Callback пользовательского слоя, его данные и вид операции. |

- [`tensor.mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L822)

  Аффинное преобразование, т. е. matmul(x, w) + b. Тензор b должен иметь одно измерение с длиной конечного измерения результата matmul. Операция сложения будет транслировать b по первому измерению matmul(x, w).

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L822):**

  ```lm2
  tensor.mint\mt_affine(input_x input_w input_b)
  ```

  **Реализация в заголовке:** [mint.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1249) · [LMX adapter: tensor.lm2:808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-808)

  Источник: [mint.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-222) · [LMX adapter: tensor.lm2:808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-808) · [mint.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-225) · [LMX adapter: tensor.lm2:808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-808)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_f23a2c432d8b3834).

  <a id="reading-method-capi_f23a2c432d8b3834"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L601)

  **Форма вызова [`mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L601):**

  ```lm2
  tensor.mint\mt_layer_debug_info(input_l)
  ```

  **Реализация в заголовке:** [mint.h:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4187) · [LMX adapter: tensor.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-596)

  Источник: [mint.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-392) · [LMX adapter: tensor.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-596)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_ec3cfd4dd518c4ef).

  <a id="reading-method-capi_ec3cfd4dd518c4ef"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L574)

  **Форма вызова [`mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L574):**

  ```lm2
  tensor.mint\mt_layer_kind_to_string(input_kind)
  ```

  <a id="worked-capi_6d1b16293d2ef2f6"></a>
  **Пример на LMX · `mt_layer_kind_to_string`**

  Сохраним адрес, возвращённый `mt_layer_kind_to_string`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char tensor.mint\mt_layer_kind_to_string(kind)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3621) · [LMX adapter: tensor.lm2:569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-569)

  Источник: [mint.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-391) · [LMX adapter: tensor.lm2:569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-569)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_6d1b16293d2ef2f6).

  <a id="reading-method-capi_6d1b16293d2ef2f6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L95)

  **Форма вызова [`mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L95):**

  ```lm2
  tensor.mint\mt_model_get_output(input_model input_name)
  ```

  **Реализация в заголовке:** [mint.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4105) · [LMX adapter: tensor.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-88)

  Источник: [mint.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-383) · [LMX adapter: tensor.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_8f68a748d7ba8213).

  <a id="reading-method-capi_8f68a748d7ba8213"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L122)

  **Форма вызова [`mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L122):**

  ```lm2
  tensor.mint\mt_model_run(input_model input_callbak input_data)
  ```

  **Реализация в заголовке:** [mint.h:4120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4120) · [LMX adapter: tensor.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-113)

  Источник: [mint.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-384) · [LMX adapter: tensor.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_40288704a13c54d4).

  <a id="reading-method-capi_40288704a13c54d4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L108)

  **Форма вызова [`mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L108):**

  ```lm2
  tensor.mint\mt_model_set_input(input_model input_name input_t)
  ```

  **Реализация в заголовке:** [mint.h:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4172) · [LMX adapter: tensor.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-100)

  Источник: [mint.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-388) · [LMX adapter: tensor.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_12add7468f0c2c38).

  <a id="reading-method-capi_12add7468f0c2c38"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1470)

  stats and update running_mean/running_var (EMA); training=false вместо этого нормализуется с текущей статистикой (оценка/вывод), что соответствует nn.BatchNorm2d.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1470):**

  ```lm2
  tensor.utensil\ut_batchnorm2d_forward(input_l input_x input_training input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2392) · [LMX adapter: tensor.lm2:1450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1450)

  Источник: [utensil.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2389) · [LMX adapter: tensor.lm2:1450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1450) · [utensil.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2392) · [LMX adapter: tensor.lm2:1450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1450)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_1b32303707fde3df).

  <a id="reading-method-capi_1b32303707fde3df"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `t`, `axis` | Тензор и ось сведения. |
| `keep_dims` | Сохраняет сведённую ось с размером 1. |
| `reduce_op`, `init_val` | Callback объединения двух значений и начальное значение накопителя. |

- [`tensor.mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L236)

  Найдите максимальные значения по размерам

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L236):**

  ```lm2
  tensor.mint\mt_max(input_input input_axis input_keep_dims)
  ```

  <a id="worked-capi_e14346718031e20b"></a>
  **Пример на LMX · `mt_max`**

  Сохраним адрес, возвращённый `mt_max`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.mint\mt_tensor tensor.mint\mt_max(input axis keep_dims)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2429) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222)

  Источник: [mint.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-260) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222) · [mint.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-261) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_e14346718031e20b).

  <a id="reading-method-capi_e14346718031e20b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L249)

  Найдите средние значения по измерениям

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L249):**

  ```lm2
  tensor.mint\mt_mean(input_input input_axis input_keep_dims)
  ```

  **Реализация в заголовке:** [mint.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2433) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222)

  Источник: [mint.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-262) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222) · [mint.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-263) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_51a4568d2922a976).

  <a id="reading-method-capi_51a4568d2922a976"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L262)

  Найдите минимальные значения по размерам

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L262):**

  ```lm2
  tensor.mint\mt_min(input_input input_axis input_keep_dims)
  ```

  **Реализация в заголовке:** [mint.h:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2448) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222)

  Источник: [mint.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-264) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222) · [mint.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-265) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_955e8c53bd63686b).

  <a id="reading-method-capi_955e8c53bd63686b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L379)

  Общая function сокращения

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L379):**

  ```lm2
  tensor.mint\mt_reduce(input_t input_axis input_reduce_op input_init_val input_keep_dims)
  ```

  **Реализация в заголовке:** [mint.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2675) · [LMX adapter: tensor.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-359)

  Источник: [mint.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-268) · [LMX adapter: tensor.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-359) · [mint.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-269) · [LMX adapter: tensor.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-359)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_f06cb40a7ade7d6a).

  <a id="reading-method-capi_f06cb40a7ade7d6a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L275)

  Найдите значения суммы по измерениям

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L275):**

  ```lm2
  tensor.mint\mt_sum(input_input input_axis input_keep_dims)
  ```

  **Реализация в заголовке:** [mint.h:2809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2809) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222)

  Источник: [mint.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-279) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222) · [mint.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-280) · [LMX adapter: tensor.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-222)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_abcf1e70168650a7).

  <a id="reading-method-capi_abcf1e70168650a7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `shape`, `ndim` | Массив размеров и число осей создаваемого тензора. |
| `value`, `values` | Общее значение заполнения или массив начальных элементов. |
| `t`, `model`, `l`, `c` | Тензор, модель, слой или cache, ресурсы которых освобождаются. |
| `dev` | Устройство размещения данных тензора. |

- [`tensor.mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L610)

  **Форма вызова [`mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L610):**

  ```lm2
  tensor.mint\mt_model_free(input_model)
  ```

  **Реализация в заголовке:** [mint.h:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3590) · [LMX adapter: tensor.lm2:606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-606)

  Источник: [mint.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-382) · [LMX adapter: tensor.lm2:606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-606)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_84fa6a45c30c06f6).

  <a id="reading-method-capi_84fa6a45c30c06f6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L31)

  Выделить тензор без инициализации значения

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L31):**

  ```lm2
  tensor.mint\mt_tensor_alloc(input_shape input_ndim)
  ```

  **Реализация в заголовке:** [mint.h:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3185) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

  Источник: [mint.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-289) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18) · [mint.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-290) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_7b860fe894029519).

  <a id="reading-method-capi_7b860fe894029519"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L63)

  Выделите тензор и заполните данные постоянным значением

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L63):**

  ```lm2
  tensor.mint\mt_tensor_alloc_fill(input_shape input_ndim input_value)
  ```

  **Реализация в заголовке:** [mint.h:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3199) · [LMX adapter: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48)

  Источник: [mint.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-291) · [LMX adapter: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48) · [mint.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-292) · [LMX adapter: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_3187fe68c01b575c).

  <a id="reading-method-capi_3187fe68c01b575c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L43)

  Выделите тензор и заполните данные случайными значениями в диапазоне от 0 до 1.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L43):**

  ```lm2
  tensor.mint\mt_tensor_alloc_random(input_shape input_ndim)
  ```

  **Реализация в заголовке:** [mint.h:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3217) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

  Источник: [mint.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-295) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18) · [mint.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-296) · [LMX adapter: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_5b685e55776bfcfb).

  <a id="reading-method-capi_5b685e55776bfcfb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L83)

  Выделите тензор и заполните данные указанным array значений.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L83):**

  ```lm2
  tensor.mint\mt_tensor_alloc_values(input_shape input_ndim input_values)
  ```

  **Реализация в заголовке:** [mint.h:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3208) · [LMX adapter: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68)

  Источник: [mint.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-293) · [LMX adapter: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68) · [mint.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-294) · [LMX adapter: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_3f49313fce314214).

  <a id="reading-method-capi_3f49313fce314214"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L767)

  Свободный тензор

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L767):**

  ```lm2
  tensor.mint\mt_tensor_free(input_t)
  ```

  <a id="worked-capi_71ba831c07f927f5"></a>
  **Пример на LMX · `mt_tensor_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      tensor.mint\mt_tensor_free(t)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mt_tensor_free`.

  **Реализация в заголовке:** [mint.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3272) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  Источник: [mint.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-304) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724) · [mint.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-305) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_71ba831c07f927f5).

  <a id="reading-method-capi_71ba831c07f927f5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1203)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1203):**

  ```lm2
  tensor.utensil\ut_batchnorm2d_alloc(input_c input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2373) · [LMX adapter: tensor.lm2:1192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1192)

  Источник: [utensil.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2373) · [LMX adapter: tensor.lm2:1192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1192)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9455cd4b18870b14).

  <a id="reading-method-capi_9455cd4b18870b14"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2161)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2161):**

  ```lm2
  tensor.utensil\ut_batchnorm2d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2573) · [LMX adapter: tensor.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2152)

  Источник: [utensil.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2573) · [LMX adapter: tensor.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2152) · [utensil.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-112) · [LMX adapter: tensor.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2152)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9e0f2c10238c9127).

  <a id="reading-method-capi_9e0f2c10238c9127"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2147)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2147):**

  ```lm2
  tensor.utensil\ut_batchnorm2d_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2577) · [LMX adapter: tensor.lm2:2138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2138)

  Источник: [utensil.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2577) · [LMX adapter: tensor.lm2:2138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2138) · [utensil.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-103) · [LMX adapter: tensor.lm2:2138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2138)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_92d0513e387a6138).

  <a id="reading-method-capi_92d0513e387a6138"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-data"></a>
### Данные и сериализация

**Аргументы:** `filename` — Файл сериализованной модели для чтения либо записи указанной операцией.

- [`tensor.mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13)

  **Форма вызова [`mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13):**

  ```lm2
  tensor.mint\mt_model_load(input_filename)
  ```

  **Реализация в заголовке:** [mint.h:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3570) · [LMX adapter: tensor.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-8)

  Источник: [mint.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-381) · [LMX adapter: tensor.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-8)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_a93e2069b73af6a2).

  <a id="reading-method-capi_a93e2069b73af6a2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L591)

  Загрузите изображение в виде тензора формы CxHxW. C — количество каналов, H — высота изображения, W — ширина изображения.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L591):**

  ```lm2
  tensor.mint\mt_tensor_load_image(input_filename)
  ```

  <a id="worked-capi_2e17e0f214a978b2"></a>
  **Пример на LMX · `mt_tensor_load_image`**

  Сохраним адрес, возвращённый `mt_tensor_load_image`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.mint\mt_tensor tensor.mint\mt_tensor_load_image(filename)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3281) · [LMX adapter: tensor.lm2:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-579)

  Источник: [mint.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-306) · [LMX adapter: tensor.lm2:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-579) · [mint.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-308) · [LMX adapter: tensor.lm2:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-579)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_2e17e0f214a978b2).

  <a id="reading-method-capi_2e17e0f214a978b2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `d`, `dev` | Состояние LayerNorm, размер последней оси и устройство хранения параметров. |
| `x`, `cache`, `c` | Входной тензор и cache статистики для последующего backward; `cache_free` освобождает его. |

- [`tensor.ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1218)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1218):**

  ```lm2
  tensor.utensil\ut_layernorm_alloc(input_d input_dev)
  ```

  <a id="worked-capi_8149f5151d020171"></a>
  **Пример на LMX · `ut_layernorm_alloc`**

  Соберём входные данные для `ut_layernorm_alloc` в одном описании метода.

  ```lm2
  ReadUtLayernormAlloc:
      d :int
      dev :tensor.utensil\ut_dev
      return: tensor.utensil\ut_layernorm
      run:
          return: tensor.utensil\ut_layernorm_alloc(d dev)
  ```

  При вызове `run` получим значение типа `ut_layernorm`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [utensil.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1430) · [LMX adapter: tensor.lm2:1207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1207)

  Источник: [utensil.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1430) · [LMX adapter: tensor.lm2:1207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1207)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8149f5151d020171).

  <a id="reading-method-capi_8149f5151d020171"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2269)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2269):**

  ```lm2
  tensor.utensil\ut_layernorm_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1585) · [LMX adapter: tensor.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2260)

  Источник: [utensil.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1585) · [LMX adapter: tensor.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2260) · [utensil.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-45) · [LMX adapter: tensor.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2260)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_458ae397d6beaa55).

  <a id="reading-method-capi_458ae397d6beaa55"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1632)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1632):**

  ```lm2
  tensor.utensil\ut_layernorm_forward(input_l input_x input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1446) · [LMX adapter: tensor.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1617)

  Источник: [utensil.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1445) · [LMX adapter: tensor.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1617) · [utensil.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1446) · [LMX adapter: tensor.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2fb3e217e8d528e9).

  <a id="reading-method-capi_2fb3e217e8d528e9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2255)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2255):**

  ```lm2
  tensor.utensil\ut_layernorm_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1589) · [LMX adapter: tensor.lm2:2246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2246)

  Источник: [utensil.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1589) · [LMX adapter: tensor.lm2:2246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2246) · [utensil.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-38) · [LMX adapter: tensor.lm2:2246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2246)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_57c2ad3a41a5a528).

  <a id="reading-method-capi_57c2ad3a41a5a528"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `t`, `input` | Входной тензор; формы `_inplace` изменяют его данные. |
| `out`, `n` | Выходной массив и число элементов в low-level формах. |
| `alpha` | Наклон отрицательной части LeakyReLU. |
| `axis`, `dim` | Ось нормализации softmax либо размер последнего измерения в векторной форме. |

- [`tensor.ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1300)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1300):**

  ```lm2
  tensor.utensil\ew_hardsigmoid(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1149) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  Источник: [utensil.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1149) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_865df414a4cd29bf).

  <a id="reading-method-capi_865df414a4cd29bf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1311)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1311):**

  ```lm2
  tensor.utensil\ew_hardswish(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1152) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  Источник: [utensil.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1152) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2d6ff3fb9a1a2678).

  <a id="reading-method-capi_2d6ff3fb9a1a2678"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1333)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1333):**

  ```lm2
  tensor.utensil\ew_relu(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1143) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  Источник: [utensil.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1143) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_cc68fae88512fecc).

  <a id="reading-method-capi_cc68fae88512fecc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1344)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1344):**

  ```lm2
  tensor.utensil\ew_relu6(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1146) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  Источник: [utensil.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1146) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0ad7f5b083f9a609).

  <a id="reading-method-capi_0ad7f5b083f9a609"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1355)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1355):**

  ```lm2
  tensor.utensil\ew_sigmoid(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1137) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  Источник: [utensil.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1137) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0c60b894c8c18922).

  <a id="reading-method-capi_0c60b894c8c18922"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1366)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1366):**

  ```lm2
  tensor.utensil\ew_tanh(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1140) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  Источник: [utensil.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1140) · [LMX adapter: tensor.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c105a1a0a4fdc4f8).

  <a id="reading-method-capi_c105a1a0a4fdc4f8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L139)

  Дырявое релю

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L139):**

  ```lm2
  tensor.mint\mt_leaky_relu_inplace(input_t input_alpha)
  ```

  **Реализация в заголовке:** [mint.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1869) · [LMX adapter: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127)

  Источник: [mint.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-250) · [LMX adapter: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127) · [mint.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-251) · [LMX adapter: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_9c8d1033dfe4b583).

  <a id="reading-method-capi_9c8d1033dfe4b583"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L734)

  function активации Relu, версия на месте.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L734):**

  ```lm2
  tensor.mint\mt_relu_inplace(input_t)
  ```

  <a id="worked-capi_2fee9d9ad6b51807"></a>
  **Пример на LMX · `mt_relu_inplace`**

  Посчитаем вызовы `mt_relu_inplace` при обработке очередного элемента.

  ```lm2
  if: hasItem
      tensor.mint\mt_relu_inplace(t)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [mint.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2719) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  Источник: [mint.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-271) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724) · [mint.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-272) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_2fee9d9ad6b51807).

  <a id="reading-method-capi_2fee9d9ad6b51807"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L745)

  function активации сигмовидной кишки, версия на месте.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L745):**

  ```lm2
  tensor.mint\mt_sigmoid_inplace(input_t)
  ```

  **Реализация в заголовке:** [mint.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2771) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  Источник: [mint.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-273) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724) · [mint.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-274) · [LMX adapter: tensor.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-724)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_0adfb184da699e0c).

  <a id="reading-method-capi_0adfb184da699e0c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L179)

  софтмакс

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L179):**

  ```lm2
  tensor.mint\mt_softmax(input_input input_axis)
  ```

  **Реализация в заголовке:** [mint.h:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2780) · [LMX adapter: tensor.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-166)

  Источник: [mint.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-275) · [LMX adapter: tensor.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-166) · [mint.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-276) · [LMX adapter: tensor.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_629e7060c7e095e7).

  <a id="reading-method-capi_629e7060c7e095e7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2383)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2383):**

  ```lm2
  tensor.utensil\ut_hardsigmoid(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1207) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  Источник: [utensil.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1207) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_ba790c753ff5b3f2).

  <a id="reading-method-capi_ba790c753ff5b3f2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2392)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2392):**

  ```lm2
  tensor.utensil\ut_hardswish(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1208) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  Источник: [utensil.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1208) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e65bfe2bdcff6716).

  <a id="reading-method-capi_e65bfe2bdcff6716"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2410)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2410):**

  ```lm2
  tensor.utensil\ut_relu(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1205) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  Источник: [utensil.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1205) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0311d7424c879691).

  <a id="reading-method-capi_0311d7424c879691"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2419)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2419):**

  ```lm2
  tensor.utensil\ut_relu6(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1206) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  Источник: [utensil.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1206) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_1b06f42dcac6781d).

  <a id="reading-method-capi_1b06f42dcac6781d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2428)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2428):**

  ```lm2
  tensor.utensil\ut_sigmoid(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1203) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  Источник: [utensil.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1203) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_ca8baa0b3489ccb5).

  <a id="reading-method-capi_ca8baa0b3489ccb5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1874)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1874):**

  ```lm2
  tensor.utensil\ut_softmax(input_t input_dim)
  ```

  **Реализация в заголовке:** [utensil.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2739) · [LMX adapter: tensor.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1863)

  Источник: [utensil.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2739) · [LMX adapter: tensor.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1863)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_6b31a9e74566d319).

  <a id="reading-method-capi_6b31a9e74566d319"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2437)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2437):**

  ```lm2
  tensor.utensil\ut_tanh(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1204) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  Источник: [utensil.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1204) · [LMX adapter: tensor.lm2:2365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_702e99d31a2cff30).

  <a id="reading-method-capi_702e99d31a2cff30"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `w`, `b` | Входной тензор, ядра свёртки и смещения выходных каналов. |
| `in_c`, `out_c`, `c`, `kw`, `kh`, `kernel_size` | Входные/выходные каналы и ширина/высота ядра либо квадратного окна. |
| `stride`, `pad`, `pads`, `dilations`, `group` | Шаг перемещения, дополнение границ, dilation и число групп свёртки. |
| `out_h`, `out_w` | Требуемые размеры выхода adaptive pooling. |
| `l`, `cache`, `bias`, `dev` | Состояние слоя, cache для backward, включение bias при создании и устройство хранения. |

- [`tensor.mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L312)

  Адаптивная версия среднего пула. Обычно это позволяет использовать любой произвольный входной размер для получения согласованного размера представления промежуточного уровня.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L312):**

  ```lm2
  tensor.mint\mt_adaptive_avg_pool_2d(input_x input_out_h input_out_w)
  ```

  **Реализация в заголовке:** [mint.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-765) · [LMX adapter: tensor.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-297)

  Источник: [mint.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-216) · [LMX adapter: tensor.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-297) · [mint.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-219) · [LMX adapter: tensor.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-297)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_e7e7b4bb34eabf47).

  <a id="reading-method-capi_e7e7b4bb34eabf47"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L333)

  Средний пул

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L333):**

  ```lm2
  tensor.mint\mt_avg_pool_2d(input_x input_kernel_size input_stride input_pad)
  ```

  **Реализация в заголовке:** [mint.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1269) · [LMX adapter: tensor.lm2:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-317)

  Источник: [mint.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-226) · [LMX adapter: tensor.lm2:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-317) · [mint.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-227) · [LMX adapter: tensor.lm2:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-317)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_8766bad795ecbff4).

  <a id="reading-method-capi_8766bad795ecbff4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L545)

  Свертка 2d

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L545):**

  ```lm2
  tensor.mint\mt_convolve_2d(input_x input_w input_b input_stride input_pads input_dilations input_group)
  ```

  **Реализация в заголовке:** [mint.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1520) · [LMX adapter: tensor.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-525)

  Источник: [mint.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-231) · [LMX adapter: tensor.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-525) · [mint.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-232) · [LMX adapter: tensor.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-525)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_6a205b43351af0cb).

  <a id="reading-method-capi_6a205b43351af0cb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L804)

  Объединение путем взятия среднего значения каждого канала и сведения матрицы каждого канала к одному значению, то есть к среднему значению.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L804):**

  ```lm2
  tensor.mint\mt_global_avg_pool_2d(input_x)
  ```

  **Реализация в заголовке:** [mint.h:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1696) · [LMX adapter: tensor.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-793)

  Источник: [mint.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-239) · [LMX adapter: tensor.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-793) · [mint.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-241) · [LMX adapter: tensor.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-793)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_c17d632f5a0cfc8f).

  <a id="reading-method-capi_c17d632f5a0cfc8f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L354)

  Эта function выполняет максимальное объединение 2D на входном тензоре 4D (format NCHW). Он перемещает ядро ​​по входным данным, выбирая максимальное значение в каждом окне.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L354):**

  ```lm2
  tensor.mint\mt_maxpool_2d(input_x input_kernel_size input_stride input_pads)
  ```

  **Реализация в заголовке:** [mint.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2204) · [LMX adapter: tensor.lm2:337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-337)

  Источник: [mint.h:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2195) · [LMX adapter: tensor.lm2:337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-337) · [mint.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-258) · [LMX adapter: tensor.lm2:337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-337)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_d437989e58b19361).

  <a id="reading-method-capi_d437989e58b19361"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L1961)

  (заполнение считается нулевым, что соответствует count_include_pad = True по умолчанию PyTorch)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L1961):**

  ```lm2
  tensor.utensil\ut_avgpool2d(input_x input_kh input_kw input_stride input_pad)
  ```

  **Реализация в заголовке:** [utensil.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2691) · [LMX adapter: tensor.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946)

  Источник: [utensil.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2689) · [LMX adapter: tensor.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946) · [utensil.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2691) · [LMX adapter: tensor.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_34f7cef6fb928adb).

  <a id="reading-method-capi_34f7cef6fb928adb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L1997)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L1997):**

  ```lm2
  tensor.utensil\ut_col2im(input_col input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
  ```

  **Реализация в заголовке:** [utensil.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1636) · [LMX adapter: tensor.lm2:1979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1979)

  Источник: [utensil.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1636) · [LMX adapter: tensor.lm2:1979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1979)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_ee8ebacd9ad53d8f).

  <a id="reading-method-capi_ee8ebacd9ad53d8f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1126)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1126):**

  ```lm2
  tensor.utensil\ut_conv1d_alloc(input_in_c input_out_c input_kw input_stride input_pad input_bias input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1676) · [LMX adapter: tensor.lm2:1109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1109)

  Источник: [utensil.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1676) · [LMX adapter: tensor.lm2:1109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1109)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_557e3be547b1ed3f).

  <a id="reading-method-capi_557e3be547b1ed3f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2188)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2188):**

  ```lm2
  tensor.utensil\ut_conv1d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1768) · [LMX adapter: tensor.lm2:2180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2180)

  Источник: [utensil.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1768) · [LMX adapter: tensor.lm2:2180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2180) · [utensil.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-57) · [LMX adapter: tensor.lm2:2180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2180)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0d8abb8b15a44573).

  <a id="reading-method-capi_0d8abb8b15a44573"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1510)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1510):**

  ```lm2
  tensor.utensil\ut_conv1d_forward(input_l input_x input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1685) · [LMX adapter: tensor.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1496)

  Источник: [utensil.h:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1684) · [LMX adapter: tensor.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1496) · [utensil.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1685) · [LMX adapter: tensor.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1496)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_3eddd40cbd8da0e2).

  <a id="reading-method-capi_3eddd40cbd8da0e2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2175)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2175):**

  ```lm2
  tensor.utensil\ut_conv1d_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1772) · [LMX adapter: tensor.lm2:2166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2166)

  Источник: [utensil.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1772) · [LMX adapter: tensor.lm2:2166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2166) · [utensil.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-51) · [LMX adapter: tensor.lm2:2166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2166)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_47ec9aefa7976e52).

  <a id="reading-method-capi_47ec9aefa7976e52"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1083)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1083):**

  ```lm2
  tensor.utensil\ut_conv2d_alloc(input_in_c input_out_c input_kh input_kw input_stride input_pad input_bias input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2023) · [LMX adapter: tensor.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1065)

  Источник: [utensil.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2023) · [LMX adapter: tensor.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1065)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_fe64cd1b5f868859).

  <a id="reading-method-capi_fe64cd1b5f868859"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2215)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2215):**

  ```lm2
  tensor.utensil\ut_conv2d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2196) · [LMX adapter: tensor.lm2:2207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2207)

  Источник: [utensil.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2196) · [LMX adapter: tensor.lm2:2207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2207) · [utensil.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-88) · [LMX adapter: tensor.lm2:2207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2207)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_420418002bd240ae).

  <a id="reading-method-capi_420418002bd240ae"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1550)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1550):**

  ```lm2
  tensor.utensil\ut_conv2d_forward(input_l input_x input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2033) · [LMX adapter: tensor.lm2:1536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1536)

  Источник: [utensil.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2032) · [LMX adapter: tensor.lm2:1536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1536) · [utensil.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2033) · [LMX adapter: tensor.lm2:1536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1536)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_b77568783e1ab562).

  <a id="reading-method-capi_b77568783e1ab562"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2202)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2202):**

  ```lm2
  tensor.utensil\ut_conv2d_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2201) · [LMX adapter: tensor.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2193)

  Источник: [utensil.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2201) · [LMX adapter: tensor.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2193) · [utensil.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-81) · [LMX adapter: tensor.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2193)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_7ec4c9b337a87d2c).

  <a id="reading-method-capi_7ec4c9b337a87d2c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1105)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1105):**

  ```lm2
  tensor.utensil\ut_dwconv2d_alloc(input_c input_kh input_kw input_stride input_pad input_bias input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2213) · [LMX adapter: tensor.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1088)

  Источник: [utensil.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2213) · [LMX adapter: tensor.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1088)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_118ec78122f0629f).

  <a id="reading-method-capi_118ec78122f0629f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2241)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2241):**

  ```lm2
  tensor.utensil\ut_dwconv2d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2361) · [LMX adapter: tensor.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2233)

  Источник: [utensil.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2361) · [LMX adapter: tensor.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2233) · [utensil.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-99) · [LMX adapter: tensor.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2233)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_cfc95059a5a34f0b).

  <a id="reading-method-capi_cfc95059a5a34f0b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1590)

  фильтр (без межканального смешивания) — половина по глубине разделяемого по глубине преобразования; затем введите 1x1 ut_conv2d для поточечной половины.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1590):**

  ```lm2
  tensor.utensil\ut_dwconv2d_forward(input_l input_x input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2224) · [LMX adapter: tensor.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1575)

  Источник: [utensil.h:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2221) · [LMX adapter: tensor.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1575) · [utensil.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2224) · [LMX adapter: tensor.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1575)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_fcf75e38df77fecc).

  <a id="reading-method-capi_fcf75e38df77fecc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2228)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2228):**

  ```lm2
  tensor.utensil\ut_dwconv2d_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2365) · [LMX adapter: tensor.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2220)

  Источник: [utensil.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2365) · [LMX adapter: tensor.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2220) · [utensil.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-93) · [LMX adapter: tensor.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2220)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e9fd67eabb07f27e).

  <a id="reading-method-capi_e9fd67eabb07f27e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2597)

  ===================================================== Пулинг ====================================================

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2597):**

  ```lm2
  tensor.utensil\ut_global_avgpool2d(input_x)
  ```

  <a id="worked-capi_5c1951294be48454"></a>
  **Пример на LMX · `ut_global_avgpool2d`**

  Сохраним адрес, возвращённый `ut_global_avgpool2d`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.utensil\ut_tensor tensor.utensil\ut_global_avgpool2d(x)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  нужны только H,W, которые у вызывающего объекта уже есть из собственной формы x.

  </details>

  **Реализация в заголовке:** [utensil.h:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2588) · [LMX adapter: tensor.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2586)

  Источник: [utensil.h:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2582) · [LMX adapter: tensor.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2586) · [utensil.h:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2588) · [LMX adapter: tensor.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2586)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_5c1951294be48454).

  <a id="reading-method-capi_5c1951294be48454"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L1974)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L1974):**

  ```lm2
  tensor.utensil\ut_im2col(input_x input_kh input_kw input_stride input_pad)
  ```

  **Реализация в заголовке:** [utensil.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1598) · [LMX adapter: tensor.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946)

  Источник: [utensil.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1598) · [LMX adapter: tensor.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_671ce4019116b561).

  <a id="reading-method-capi_671ce4019116b561"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2041)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2041):**

  ```lm2
  tensor.utensil\ut_maxpool2d(input_x input_kh input_kw input_stride input_pad input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:2643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2643) · [LMX adapter: tensor.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2024)

  Источник: [utensil.h:2642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2642) · [LMX adapter: tensor.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2024) · [utensil.h:2643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2643) · [LMX adapter: tensor.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2024)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e8dccb2903cea976).

  <a id="reading-method-capi_e8dccb2903cea976"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2336)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2336):**

  ```lm2
  tensor.utensil\ut_maxpool2d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2684) · [LMX adapter: tensor.lm2:2327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2327)

  Источник: [utensil.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2684) · [LMX adapter: tensor.lm2:2327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2327) · [utensil.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-117) · [LMX adapter: tensor.lm2:2327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2327)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2da7a865648580f4).

  <a id="reading-method-capi_2da7a865648580f4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | Состояние LSTM, размер входа/скрытого состояния и устройство. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Вход одного шага/последовательности и начальные либо предыдущие скрытое состояние и память. |
| `h_n`, `c_n`, `c_out` | Выходные конечные состояния последовательности либо новая память шага. |
| `cache`, `c` | Сохранённые промежуточные значения для backward; соответствующие `cache_free` освобождают их. |

- [`tensor.ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1166)

  ===================================================== LSTM ===================================================== Ванильный однослойный LSTM.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1166):**

  ```lm2
  tensor.utensil\ut_lstm_alloc(input_in input_hidden input_dev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ===================================================== LSTM ===================================================== Ванильный однослойный LSTM. Два больших matmuls на каждый шаг (x@W_ih, h@W_hh) проходят через ut_matmul, поэтому они выполняются на любом устройстве, на котором указаны веса/входы; Нелинейность стробирования и обновление состояния представляют собой простой цикл CPU, точно так же, как conv1d/conv2d завершают добавление смещения, а Layernorm/batchnorm2d вычисляют свою статистику. Укладка слоев или двунаправленная работа остается на усмотрение вызывающей стороны — соедините два instance ut_lstm вместе.

  </details>

  **Реализация в заголовке:** [utensil.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1787) · [LMX adapter: tensor.lm2:1150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1150)

  Источник: [utensil.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1777) · [LMX adapter: tensor.lm2:1150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1150) · [utensil.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1787) · [LMX adapter: tensor.lm2:1150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1150)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_59216c3c357f44e1).

  <a id="reading-method-capi_59216c3c357f44e1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2309)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2309):**

  ```lm2
  tensor.utensil\ut_lstm_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1931) · [LMX adapter: tensor.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2301)

  Источник: [utensil.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1931) · [LMX adapter: tensor.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2301) · [utensil.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-71) · [LMX adapter: tensor.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_7bc12295fea6f554).

  <a id="reading-method-capi_7bc12295fea6f554"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1772)

  cache может быть NULL для прохода только для вывода (состояние шлюза для каждого шага не сохраняется, так же, как и передача NULL в _forward любого другого уровня в этом файле). Возвращает h_seq [T,B,скрытый]; записывает конечное состояние в *h_n/*c_n , если задано (оба новых тензора, которые вызывающий абонент должен освободить).

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1772):**

  ```lm2
  tensor.utensil\ut_lstm_forward_seq(input_l input_x_seq input_h0 input_c0 input_cache input_h_n input_c_n)
  ```

  **Реализация в заголовке:** [utensil.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1946) · [LMX adapter: tensor.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1750)

  Источник: [utensil.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1941) · [LMX adapter: tensor.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1750) · [utensil.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1946) · [LMX adapter: tensor.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1750)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_a4d096f293fd92fe).

  <a id="reading-method-capi_a4d096f293fd92fe"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2296)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2296):**

  ```lm2
  tensor.utensil\ut_lstm_free(input_l)
  ```

  <a id="worked-capi_92ec5eff87bb8ad3"></a>
  **Пример на LMX · `ut_lstm_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      tensor.utensil\ut_lstm_free(l)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ut_lstm_free`.

  **Реализация в заголовке:** [utensil.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1936) · [LMX adapter: tensor.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2287)

  Источник: [utensil.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1936) · [LMX adapter: tensor.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2287) · [utensil.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-62) · [LMX adapter: tensor.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2287)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_92ec5eff87bb8ad3).

  <a id="reading-method-capi_92ec5eff87bb8ad3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2322)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2322):**

  ```lm2
  tensor.utensil\ut_lstm_seq_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2013) · [LMX adapter: tensor.lm2:2314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2314)

  Источник: [utensil.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2013) · [LMX adapter: tensor.lm2:2314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2314) · [utensil.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-76) · [LMX adapter: tensor.lm2:2314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2314)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9825136145cf75b9).

  <a id="reading-method-capi_9825136145cf75b9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1745)

  состояние в *c_out:[B,hidden] (обязательно; вызывающая сторона владеет возвращенным тензором и обычно передает его обратно как c_prev на следующем шаге).

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1745):**

  ```lm2
  tensor.utensil\ut_lstm_step(input_l input_x input_h_prev input_c_prev input_c_out input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1804) · [LMX adapter: tensor.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1725)

  Источник: [utensil.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1801) · [LMX adapter: tensor.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1725) · [utensil.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1804) · [LMX adapter: tensor.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1725)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8122b140bc2822c5).

  <a id="reading-method-capi_8122b140bc2822c5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `l` | Линейный слой с матрицей весов и bias. |
| `x` | Входной тензор с последним размером, равным числу входов слоя; результат имеет число выходов слоя. |

- [`tensor.ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1649)

  выход = x@W + смещение

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1649):**

  ```lm2
  tensor.utensil\ut_linear_forward(input_l input_x)
  ```

  <a id="worked-capi_8f9847aea7bbb0c2"></a>
  **Пример на LMX · `ut_linear_forward`**

  Сохраним адрес, возвращённый `ut_linear_forward`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.utensil\ut_tensor tensor.utensil\ut_linear_forward(l x)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [utensil.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1339) · [LMX adapter: tensor.lm2:1637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1637)

  Источник: [utensil.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1337) · [LMX adapter: tensor.lm2:1637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1637) · [utensil.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1339) · [LMX adapter: tensor.lm2:1637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1637)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8f9847aea7bbb0c2).

  <a id="reading-method-capi_8f9847aea7bbb0c2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-training"></a>
## Обучение и градиенты

Прямой проход вычисляет результат модели, функция ошибки сравнивает его с целью, а обратный проход получает градиенты. Обновление параметров использует выбранный алгоритм и его состояние.

| Аргументы | Назначение и использование |
| --- | --- |
| `grad_out`, `grad_in` | Градиент по выходу слоя и место для градиента по его входу. |
| `l`, `cache`, `fwd_input` | Слой, cache и вход, сохранённые при соответствующем forward. |
| `dW`, `db`, `dW_ih`, `dW_hh` | Выходные градиенты весов/смещений; у LSTM отдельно входные и рекуррентные веса. |
| `o`, `params`, `n`, `lr`, `clip` | Оптимизатор, массив из n параметров, шаг обучения и порог ограничения градиентов. |
| `pred`, `target`, `t`, `scale` | Предсказание, целевой тензор, изменяемый градиент и его масштаб. |

- [`tensor.ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2530)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2530):**

  ```lm2
  tensor.utensil\ut_mse(input_pred input_target input_grad_in)
  ```

  **Реализация в заголовке:** [utensil.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2808) · [LMX adapter: tensor.lm2:2519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2519)

  Источник: [utensil.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2808) · [LMX adapter: tensor.lm2:2519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2519)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_39f1c95ba963d9cb).

  <a id="reading-method-capi_39f1c95ba963d9cb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L520)

  Выполнить нормализацию instance

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L520):**

  ```lm2
  tensor.mint\mt_instance_normalize(input_t input_scale input_b input_epsilon)
  ```

  **Реализация в заголовке:** [mint.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1812) · [LMX adapter: tensor.lm2:505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-505)

  Источник: [mint.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-247) · [LMX adapter: tensor.lm2:505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-505) · [mint.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-248) · [LMX adapter: tensor.lm2:505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-505)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_5ddf7975f330e3f5).

  <a id="reading-method-capi_5ddf7975f330e3f5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1407)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1407):**

  ```lm2
  tensor.utensil\ut_adam_alloc(input_params input_n input_lr input_beta1 input_beta2 input_eps input_wd)
  ```

  **Реализация в заголовке:** [utensil.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2879) · [LMX adapter: tensor.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1390)

  Источник: [utensil.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2879) · [LMX adapter: tensor.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1390)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e73600adbdf136ec).

  <a id="reading-method-capi_e73600adbdf136ec"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2133)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2133):**

  ```lm2
  tensor.utensil\ut_adam_free(input_o)
  ```

  **Реализация в заголовке:** [utensil.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2924) · [LMX adapter: tensor.lm2:2124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2124)

  Источник: [utensil.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2924) · [LMX adapter: tensor.lm2:2124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2124)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_aa9ef598a469c5a3).

  <a id="reading-method-capi_aa9ef598a469c5a3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1423)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1423):**

  ```lm2
  tensor.utensil\ut_adam_step(input_o input_clip)
  ```

  **Реализация в заголовке:** [utensil.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2898) · [LMX adapter: tensor.lm2:1412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1412)

  Источник: [utensil.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2898) · [LMX adapter: tensor.lm2:1412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1412)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9e39a0f2c0dd62a4).

  <a id="reading-method-capi_9e39a0f2c0dd62a4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2019)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2019):**

  ```lm2
  tensor.utensil\ut_avgpool2d_backward(input_grad_out input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
  ```

  **Реализация в заголовке:** [utensil.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2713) · [LMX adapter: tensor.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2001)

  Источник: [utensil.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2713) · [LMX adapter: tensor.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2001)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_4da17210055bc61b).

  <a id="reading-method-capi_4da17210055bc61b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1445)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1445):**

  ```lm2
  tensor.utensil\ut_batchnorm2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2497) · [LMX adapter: tensor.lm2:1428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1428)

  Источник: [utensil.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2497) · [LMX adapter: tensor.lm2:1428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1428) · [utensil.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-112) · [LMX adapter: tensor.lm2:1428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1428)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_95f7ded0bddf847a).

  <a id="reading-method-capi_95f7ded0bddf847a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1491)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1491):**

  ```lm2
  tensor.utensil\ut_conv1d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1723) · [LMX adapter: tensor.lm2:1475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1475)

  Источник: [utensil.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1723) · [LMX adapter: tensor.lm2:1475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1475) · [utensil.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-57) · [LMX adapter: tensor.lm2:1475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1475)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8b44ac173c4d995f).

  <a id="reading-method-capi_8b44ac173c4d995f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1531)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1531):**

  ```lm2
  tensor.utensil\ut_conv2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2110) · [LMX adapter: tensor.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1515)

  Источник: [utensil.h:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2110) · [LMX adapter: tensor.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1515) · [utensil.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-88) · [LMX adapter: tensor.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1515)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_502e0fcc8455fd43).

  <a id="reading-method-capi_502e0fcc8455fd43"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1842)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1842):**

  ```lm2
  tensor.utensil\ut_cross_entropy(input_logits input_labels input_grad_in)
  ```

  **Реализация в заголовке:** [utensil.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2784) · [LMX adapter: tensor.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1829)

  Источник: [utensil.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2784) · [LMX adapter: tensor.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1829)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_856e80e7a2f7330e).

  <a id="reading-method-capi_856e80e7a2f7330e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1570)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1570):**

  ```lm2
  tensor.utensil\ut_dwconv2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2283) · [LMX adapter: tensor.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1555)

  Источник: [utensil.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2283) · [LMX adapter: tensor.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1555) · [utensil.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-99) · [LMX adapter: tensor.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1555)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_4d4dbabf530717a9).

  <a id="reading-method-capi_4d4dbabf530717a9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1925)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1925):**

  ```lm2
  tensor.utensil\ut_global_avgpool2d_backward(input_grad_out input_H input_W)
  ```

  **Реализация в заголовке:** [utensil.h:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2615) · [LMX adapter: tensor.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1913)

  Источник: [utensil.h:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2615) · [LMX adapter: tensor.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1913)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9c242de238dfd36b).

  <a id="reading-method-capi_9c242de238dfd36b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1612)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1612):**

  ```lm2
  tensor.utensil\ut_layernorm_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1526) · [LMX adapter: tensor.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1595)

  Источник: [utensil.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1526) · [LMX adapter: tensor.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1595) · [utensil.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-45) · [LMX adapter: tensor.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1595)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2c490674af9c2e3a).

  <a id="reading-method-capi_2c490674af9c2e3a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1668)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1668):**

  ```lm2
  tensor.utensil\ut_linear_backward(input_l input_x input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1362) · [LMX adapter: tensor.lm2:1654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1654)

  Источник: [utensil.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1362) · [LMX adapter: tensor.lm2:1654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1654) · [utensil.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-32) · [LMX adapter: tensor.lm2:1654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1654)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_6eb76c8d41b7d9f8).

  <a id="reading-method-capi_6eb76c8d41b7d9f8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1696)

  обнуленный [B,hidden] тензор на последнем шаге последовательности). Накапливается в dW_ih/dW_hh/db (аккумуляторы, принадлежащие вызывающему абоненту, как и любой другой _backward в этом файле); пишет свежее *dx/*dh_prev/*dc_prev.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1696):**

  ```lm2
  tensor.utensil\ut_lstm_backward(input_l input_c input_dh input_dc input_dW_ih input_dW_hh input_db input_dx input_dh_prev input_dc_prev)
  ```

  **Реализация в заголовке:** [utensil.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1864) · [LMX adapter: tensor.lm2:1673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1673)

  Источник: [utensil.h:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1859) · [LMX adapter: tensor.lm2:1673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1673) · [utensil.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1864) · [LMX adapter: tensor.lm2:1673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1673)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_86807652916e09e0).

  <a id="reading-method-capi_86807652916e09e0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1720)

  временной шаг (ноль везде, кроме тех случаев, где фактически используется h_t — например, заполняется только последний срез для классификатора «многие к одному», который читает h_n). Накапливается в dW_ih/dW_hh/db; возвращает dx_seq [T,B,in].

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1720):**

  ```lm2
  tensor.utensil\ut_lstm_backward_seq(input_l input_cache input_grad_h_seq input_dW_ih input_dW_hh input_db)
  ```

  **Реализация в заголовке:** [utensil.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1985) · [LMX adapter: tensor.lm2:1701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1701)

  Источник: [utensil.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1981) · [LMX adapter: tensor.lm2:1701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1701) · [utensil.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1985) · [LMX adapter: tensor.lm2:1701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1701)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_a6c1bf189d0b1acc).

  <a id="reading-method-capi_a6c1bf189d0b1acc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1789)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1789):**

  ```lm2
  tensor.utensil\ut_maxpool2d_backward(input_cache input_grad_out)
  ```

  **Реализация в заголовке:** [utensil.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2675) · [LMX adapter: tensor.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1777)

  Источник: [utensil.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2675) · [LMX adapter: tensor.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1777) · [utensil.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-117) · [LMX adapter: tensor.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1777)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_ba29f2833046dda4).

  <a id="reading-method-capi_ba29f2833046dda4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2505)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2505):**

  ```lm2
  tensor.utensil\ut_relu6_backward(input_grad_out input_fwd_input)
  ```

  **Реализация в заголовке:** [utensil.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1409) · [LMX adapter: tensor.lm2:2495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2495)

  Источник: [utensil.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1409) · [LMX adapter: tensor.lm2:2495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2495)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_7415e2194fd7b8de).

  <a id="reading-method-capi_7415e2194fd7b8de"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2515)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2515):**

  ```lm2
  tensor.utensil\ut_relu_backward(input_grad_out input_fwd_input)
  ```

  **Реализация в заголовке:** [utensil.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1390) · [LMX adapter: tensor.lm2:2495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2495)

  Источник: [utensil.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1390) · [LMX adapter: tensor.lm2:2495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2495)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_971eb252d9239dbf).

  <a id="reading-method-capi_971eb252d9239dbf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1385)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1385):**

  ```lm2
  tensor.utensil\ut_sgd_alloc(input_params input_n input_lr input_mom)
  ```

  **Реализация в заголовке:** [utensil.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2826) · [LMX adapter: tensor.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1371)

  Источник: [utensil.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2826) · [LMX adapter: tensor.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1371)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_5512d57b6417827d).

  <a id="reading-method-capi_5512d57b6417827d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2350)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2350):**

  ```lm2
  tensor.utensil\ut_sgd_free(input_o)
  ```

  <a id="worked-capi_3272f0466d3f1099"></a>
  **Пример на LMX · `ut_sgd_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      tensor.utensil\ut_sgd_free(o)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ut_sgd_free`.

  **Реализация в заголовке:** [utensil.h:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2869) · [LMX adapter: tensor.lm2:2341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2341)

  Источник: [utensil.h:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2869) · [LMX adapter: tensor.lm2:2341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2341)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_3272f0466d3f1099).

  <a id="reading-method-capi_3272f0466d3f1099"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1805)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1805):**

  ```lm2
  tensor.utensil\ut_sgd_step(input_o input_clip)
  ```

  **Реализация в заголовке:** [utensil.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2849) · [LMX adapter: tensor.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1794)

  Источник: [utensil.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2849) · [LMX adapter: tensor.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1794)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c74cadd544333d6f).

  <a id="reading-method-capi_c74cadd544333d6f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`tensor.ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2360)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2360):**

  ```lm2
  tensor.utensil\ut_sgd_zero(input_o)
  ```

  **Реализация в заголовке:** [utensil.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2844) · [LMX adapter: tensor.lm2:2341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2341)

  Источник: [utensil.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2844) · [LMX adapter: tensor.lm2:2341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2341)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c623ee54b426341b).

  <a id="reading-method-capi_c623ee54b426341b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="example-capi_39f1c95ba963d9cb"></a>
### Пример на LMX · `ut_mse`

В тензоре прогноза лежат 1 и 3, в целевом тензоре — 1 и 1. Оценим средний квадрат ошибки. Градиент не нужен, передадим для него пустой указатель.

```lm2
MeanSquareLoss:
    prediction :@tensor.utensil\ut_tensor
    target :@tensor.utensil\ut_tensor
    gradient :@tensor.utensil\ut_tensor
    return: float
    run:
        return: tensor.utensil\ut_mse(prediction target gradient)
```

Квадраты разностей равны 0 и 4. Их среднее равно 2.

[`ut_mse`](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_39f1c95ba963d9cb) · [Исходные данные](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L70)

**Практические примеры**

- [Произведение матриц Utensil](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#scenario-more_science_utensil_matrix_product)

<a id="purpose-utilities"></a>
## Генерация случайных значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ndim`, `dim` | Число осей и массив размеров создаваемого тензора. |
| `mean`, `stddev` | Среднее и стандартное отклонение нормального распределения. |
| `dev` | Устройство хранения результата. |

- [`tensor.ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1187)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1187):**

  ```lm2
  tensor.utensil\ut_randn(input_ndim input_dim input_mean input_stddev input_dev)
  ```

  <a id="worked-capi_b6beaacb0d6c64bb"></a>
  **Пример на LMX · `ut_randn`**

  Сохраним адрес, возвращённый `ut_randn`, и проверим его перед обращением к данным.

  ```lm2
  address :@tensor.utensil\ut_tensor tensor.utensil\ut_randn(ndim dim mean stddev dev)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [utensil.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1007) · [LMX adapter: tensor.lm2:1171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1171)

  Источник: [utensil.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1007) · [LMX adapter: tensor.lm2:1171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1171)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_b6beaacb0d6c64bb).

  <a id="reading-method-capi_b6beaacb0d6c64bb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
