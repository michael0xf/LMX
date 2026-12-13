# Тензоры

Тензоры — библиотеки mint и utensil.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `tensor`.

Тензор сочетает массив значений с формой. Перед операцией проверьте размеры осей и выберите нужное действие: поэлементную арифметику, матричное умножение или свёртку по оси. Операции модели дополнительно используют параметры слоёв и промежуточное состояние.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| mint | [Справка](../../docs/core_catalog/bindings/tensors_mint.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/tensor.lm2#L5) | Компактная реализация тензоров и исполнения нейронных сетей. |
| utensil | [Справка](../../docs/core_catalog/bindings/tensors_utensil.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/tensor.lm2#L1005) | Тензорные операции и утилиты нейронных сетей. |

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

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2237)

  **Форма вызова [`ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2237):**

  ```lm2
  tensor\utensil\ut_metal_ctx()
  ```

  **Реализация в заголовке — варианты исходников:** [utensil.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-887) · [Адаптер LMX: tensor.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2232) · [utensil.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-904) · [Адаптер LMX: tensor.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2232)

  Источник: [utensil.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-887) · [Адаптер LMX: tensor.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2232)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_91e37f5c9f132766).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:887 (utensil: ut_metal_ctx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-887) · [Адаптер LMX: tensor.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2232)

- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L2212)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L2212):**

  ```lm2
  tensor\utensil\ut_to_device(input_t input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-965) · [Адаптер LMX: tensor.lm2:2202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2202)

  Источник: [utensil.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-965) · [Адаптер LMX: tensor.lm2:2202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2202)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_67a6f7bf3b9345ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:965 (utensil: ut_to_device)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-965) · [Адаптер LMX: tensor.lm2:2202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2202)

- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2704)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2704):**

  ```lm2
  tensor\utensil\ut_sync_gpu(input_t)
  ```

  **Реализация в заголовке:** [utensil.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-959) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

  Источник: [utensil.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-959) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_f86d061c889c1f2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:959 (utensil: ut_sync_gpu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-959) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2695)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2695):**

  ```lm2
  tensor\utensil\ut_sync_cpu(input_t)
  ```

  **Реализация в заголовке:** [utensil.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-944) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

  Источник: [utensil.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-944) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_16a0c5871a4194d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:944 (utensil: ut_sync_cpu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-944) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2674)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2674):**

  ```lm2
  tensor\utensil\ut_retain(input_t)
  ```

  **Реализация в заголовке:** [utensil.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1052) · [Адаптер LMX: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2656)

  Источник: [utensil.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1052) · [Адаптер LMX: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2656)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e856da260d74f016).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1052 (utensil: ut_retain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1052) · [Адаптер LMX: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2656)

- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1104)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1104):**

  ```lm2
  tensor\utensil\ut_alloc(input_ndim input_dim input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-993) · [Адаптер LMX: tensor.lm2:1091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1091)

  Источник: [utensil.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-993) · [Адаптер LMX: tensor.lm2:1091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1091)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_59c8723362d40f5e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:993 (utensil: ut_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-993) · [Адаптер LMX: tensor.lm2:1091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1091)

- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2665)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2665):**

  ```lm2
  tensor\utensil\ut_clone(input_t)
  ```

  <a id="worked-capi_8dbff3b9f9b59fd7"></a>
  **Пример на LMX · `ut_clone`**

  Сохраним адрес, возвращённый `ut_clone`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\utensil\ut_tensor: address := tensor\utensil\ut_clone(t)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [utensil.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1027) · [Адаптер LMX: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2656)

  Источник: [utensil.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1027) · [Адаптер LMX: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2656)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8dbff3b9f9b59fd7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1027 (utensil: ut_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1027) · [Адаптер LMX: tensor.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2656)

- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2686)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2686):**

  ```lm2
  tensor\utensil\ut_free(input_t)
  ```

  **Реализация в заголовке:** [utensil.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1035) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

  Источник: [utensil.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1035) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_14e57780f153cdb9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1035 (utensil: ut_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1035) · [Адаптер LMX: tensor.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2678)

- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1086)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1086):**

  ```lm2
  tensor\utensil\ut_from_data(input_ndim input_dim input_data input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1020) · [Адаптер LMX: tensor.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1071)

  Источник: [utensil.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1020) · [Адаптер LMX: tensor.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1071)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9c43ada477b4cb96).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1020 (utensil: ut_from_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1020) · [Адаптер LMX: tensor.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1071)

- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1203)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1203):**

  ```lm2
  tensor\utensil\ut_linear_alloc(input_in input_out input_bias input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1330) · [Адаптер LMX: tensor.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1188)

  Источник: [utensil.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1330) · [Адаптер LMX: tensor.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1188)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c3b73b76ae911add).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1330 (utensil: ut_linear_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1330) · [Адаптер LMX: tensor.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1188)

- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2400)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2400):**

  ```lm2
  tensor\utensil\ut_linear_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1385) · [Адаптер LMX: tensor.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2392)

  Источник: [utensil.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1385) · [Адаптер LMX: tensor.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2392) · [utensil.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-32) · [Адаптер LMX: tensor.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_11f1a742d3eaf85c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1385 (utensil: ut_linear_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1385) · [Адаптер LMX: tensor.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2392)

- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1066)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1066):**

  ```lm2
  tensor\utensil\ut_shape_new(input_ndim input_dim)
  ```

  **Реализация в заголовке:** [utensil.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-932) · [Адаптер LMX: tensor.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1055)

  Источник: [utensil.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-932) · [Адаптер LMX: tensor.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_dcdb4f3d7d3283e1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:932 (utensil: ut_shape_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-932) · [Адаптер LMX: tensor.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1055)

<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Исходный тензор либо массив из `num_inputs` тензоров объединения. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Число осей и размеры новой формы; reshape сохраняет число элементов. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Выбранные оси, их число, границы и шаги среза. |
| `target_height`, `target_width`, `splits`, `n_split` | Размер изображения после resize либо длины частей и их число при split. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L2228)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L2228):**

  ```lm2
  tensor\utensil\ut_index(input_s input_idx)
  ```

  **Реализация в заголовке:** [utensil.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-938) · [Адаптер LMX: tensor.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2217)

  Источник: [utensil.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-938) · [Адаптер LMX: tensor.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2217)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_14388960473b2af6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:938 (utensil: ut_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-938) · [Адаптер LMX: tensor.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2217)

- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1985)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1985):**

  ```lm2
  tensor\utensil\ut_view(input_t input_ndim input_dim)
  ```

  **Реализация в заголовке:** [utensil.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1054) · [Адаптер LMX: tensor.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1972)

  Источник: [utensil.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1054) · [Адаптер LMX: tensor.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1972)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_28e70ff3070ea79c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1054 (utensil: ut_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1054) · [Адаптер LMX: tensor.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1972)

- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L582)

  Объединение нескольких тензоров на определенной оси

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L582):**

  ```lm2
  tensor\mint\mt_concat(input_inputs input_num_inputs input_axis)
  ```

  **Реализация в заголовке:** [mint.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1322) · [Адаптер LMX: tensor.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567)

  Источник: [mint.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-229) · [Адаптер LMX: tensor.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567) · [mint.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-230) · [Адаптер LMX: tensor.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_cb788388ea32c9f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:230 (mint: mt_concat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-230) · [Адаптер LMX: tensor.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567)

- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L298)

  Изменение размера изображения до определенной цели с использованием билинейной интерполяции

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L298):**

  ```lm2
  tensor\mint\mt_image_resize(input_t input_target_height input_target_width)
  ```

  <a id="worked-capi_790bfbde82b171bc"></a>
  **Пример на LMX · `mt_image_resize`**

  Сохраним адрес, возвращённый `mt_image_resize`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_image_resize(t target_height target_width)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1723) · [Адаптер LMX: tensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283)

  Источник: [mint.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-242) · [Адаптер LMX: tensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283) · [mint.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-243) · [Адаптер LMX: tensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_790bfbde82b171bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:243 (mint: mt_image_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-243) · [Адаптер LMX: tensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283)

- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L447)

  Основная function перестановки, которая выбирает подходящую реализацию

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L447):**

  ```lm2
  tensor\mint\mt_tensor_permute_dims(input_t input_dims)
  ```

  **Реализация в заголовке:** [mint.h:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2660) · [Адаптер LMX: tensor.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434)

  Источник: [mint.h:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2659) · [Адаптер LMX: tensor.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434) · [mint.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-312) · [Адаптер LMX: tensor.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_eb0c11df479e7466).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:312 (mint: mt_tensor_permute_dims)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-312) · [Адаптер LMX: tensor.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434)

- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L466)

  Измените форму тензора на месте. Старая и новая форма должны быть совместимыми.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L466):**

  ```lm2
  tensor\mint\mt_tensor_reshape_inplace(input_t input_new_shape input_new_ndim)
  ```

  **Реализация в заголовке:** [mint.h:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3070) · [Адаптер LMX: tensor.lm2:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452)

  Источник: [mint.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-315) · [Адаптер LMX: tensor.lm2:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452) · [mint.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-316) · [Адаптер LMX: tensor.lm2:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_73d23ad378630020).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:316 (mint: mt_tensor_reshape_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-316) · [Адаптер LMX: tensor.lm2:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452)

- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L512)

  Тензорный срез

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L512):**

  ```lm2
  tensor\mint\mt_tensor_slice(input_t input_starts input_ends input_axes input_steps input_num_axes)
  ```

  **Реализация в заголовке:** [mint.h:2883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2883) · [Адаптер LMX: tensor.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491)

  Источник: [mint.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-318) · [Адаптер LMX: tensor.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491) · [mint.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-319) · [Адаптер LMX: tensor.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_ad9ec8914531a3dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:319 (mint: mt_tensor_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-319) · [Адаптер LMX: tensor.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491)

- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L410)

  Разбить тензор на части `n_split`

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L410):**

  ```lm2
  tensor\mint\mt_tensor_split(input_t input_axis input_splits input_n_split input_out)
  ```

  **Реализация в заголовке:** [mint.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3095) · [Адаптер LMX: tensor.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392)

  Источник: [mint.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-321) · [Адаптер LMX: tensor.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392) · [mint.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-322) · [Адаптер LMX: tensor.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_33e9a4129d882ff6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:322 (mint: mt_tensor_split)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-322) · [Адаптер LMX: tensor.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392)

- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L878)

  Сжать тензор по заданной оси

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L878):**

  ```lm2
  tensor\mint\mt_tensor_squeeze_inplace(input_t)
  ```

  **Реализация в заголовке:** [mint.h:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3160) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  Источник: [mint.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-326) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-327) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_62863910810296d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:327 (mint: mt_tensor_squeeze_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-327) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L196)

  Разжать по заданной оси

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L196):**

  ```lm2
  tensor\mint\mt_tensor_unsqueeze_inplace(input_t input_axis)
  ```

  **Реализация в заголовке:** [mint.h:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3152) · [Адаптер LMX: tensor.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184)

  Источник: [mint.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-324) · [Адаптер LMX: tensor.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184) · [mint.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-325) · [Адаптер LMX: tensor.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_2c4717a9147186af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:325 (mint: mt_tensor_unsqueeze_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-325) · [Адаптер LMX: tensor.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184)

- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L2001)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L2001):**

  ```lm2
  tensor\utensil\ut_reshape(input_t input_ndim input_dims)
  ```

  **Реализация в заголовке:** [utensil.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1067) · [Адаптер LMX: tensor.lm2:1989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1989)

  Источник: [utensil.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1067) · [Адаптер LMX: tensor.lm2:1989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1989)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_37b2071d37fb5f49).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1067 (utensil: ut_reshape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1067) · [Адаптер LMX: tensor.lm2:1989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1989)

- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L2036)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L2036):**

  ```lm2
  tensor\utensil\ut_transpose(input_t input_dim0 input_dim1)
  ```

  **Реализация в заголовке:** [utensil.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1073) · [Адаптер LMX: tensor.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2023)

  Источник: [utensil.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1073) · [Адаптер LMX: tensor.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2023)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9f400dfdb6cb70cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1073 (utensil: ut_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1073) · [Адаптер LMX: tensor.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2023)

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

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1917)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1917):**

  ```lm2
  tensor\utensil\ew_unary(input_a input_kern input_fn)
  ```

  **Реализация в заголовке:** [utensil.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1167) · [Адаптер LMX: tensor.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1903)

  Источник: [utensil.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1167) · [Адаптер LMX: tensor.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1903)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2b46ff4a774d494d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1167 (utensil: ew_unary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1167) · [Адаптер LMX: tensor.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1903)

- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L2177)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L2177):**

  ```lm2
  tensor\utensil\ew_binary(input_a input_b input_kern input_fn)
  ```

  **Реализация в заголовке:** [utensil.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1182) · [Адаптер LMX: tensor.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2161)

  Источник: [utensil.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1182) · [Адаптер LMX: tensor.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2161)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_085c65e734954d94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1182 (utensil: ew_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1182) · [Адаптер LMX: tensor.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2161)

- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1951)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1951):**

  ```lm2
  tensor\utensil\ut_scale(input_a input_s)
  ```

  **Реализация в заголовке:** [utensil.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1213) · [Адаптер LMX: tensor.lm2:1940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1940)

  Источник: [utensil.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1213) · [Адаптер LMX: tensor.lm2:1940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1940)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_baa56d9d476e3853).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1213 (utensil: ut_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1213) · [Адаптер LMX: tensor.lm2:1940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1940)

- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1297)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1297):**

  ```lm2
  tensor\utensil\ew_add(input_out input_a input_b input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1155) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

  Источник: [utensil.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1155) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e871f22b6286960e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1155 (utensil: ew_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1155) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1309)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1309):**

  ```lm2
  tensor\utensil\ew_div(input_out input_a input_b input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1164) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

  Источник: [utensil.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1164) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_4fd522c4c1c363b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1164 (utensil: ew_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1164) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1350)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1350):**

  ```lm2
  tensor\utensil\ew_exp(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1134) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  Источник: [utensil.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1134) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_6dd67b0735212499).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1134 (utensil: ew_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1134) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1321)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1321):**

  ```lm2
  tensor\utensil\ew_mul(input_out input_a input_b input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1161) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

  Источник: [utensil.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1161) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_02ce32afc8026286).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1161 (utensil: ew_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1161) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1383)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1383):**

  ```lm2
  tensor\utensil\ew_neg(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1131) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  Источник: [utensil.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1131) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_267b0ee571ca14e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1131 (utensil: ew_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1131) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1333)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1333):**

  ```lm2
  tensor\utensil\ew_sub(input_out input_a input_b input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1158) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

  Источник: [utensil.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1158) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_6f1f2850407cd481).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1158 (utensil: ew_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1158) · [Адаптер LMX: tensor.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1283)

- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L731)

  Поэлементное сложение

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L731):**

  ```lm2
  tensor\mint\mt_add(input_a input_b)
  ```

  **Реализация в заголовке:** [mint.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1233) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  Источник: [mint.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-220) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-221) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_fc09cdc183d52517).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:221 (mint: mt_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-221) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L743)

  Поэлементное деление

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L743):**

  ```lm2
  tensor\mint\mt_div(input_a input_b)
  ```

  **Реализация в заголовке:** [mint.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1689) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  Источник: [mint.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-235) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-236) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_68f8dd7124abbc89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:236 (mint: mt_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-236) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L714)

  Поэлементное возведение в степень

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L714):**

  ```lm2
  tensor\mint\mt_exp(input_a)
  ```

  <a id="worked-capi_4587ad6c4485d03e"></a>
  **Пример на LMX · `mt_exp`**

  Сохраним адрес, возвращённый `mt_exp`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_exp(a)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1694) · [Адаптер LMX: tensor.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703)

  Источник: [mint.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-237) · [Адаптер LMX: tensor.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703) · [mint.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-238) · [Адаптер LMX: tensor.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_4587ad6c4485d03e).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:238 (mint: mt_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-238) · [Адаптер LMX: tensor.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703)

- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L429)

  Стандартизируйте изображение тензора RGB. И mu, и std должны иметь элементы 3.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L429):**

  ```lm2
  tensor\mint\mt_image_standardize(input_t input_mu input_std)
  ```

  **Реализация в заголовке:** [mint.h:1798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1798) · [Адаптер LMX: tensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415)

  Источник: [mint.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-245) · [Адаптер LMX: tensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415) · [mint.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-246) · [Адаптер LMX: tensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_1a1fc643fdb3f324).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:246 (mint: mt_image_standardize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-246) · [Адаптер LMX: tensor.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415)

- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L220)

  Местная норма реагирования, представленная в статье AlexNet.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L220):**

  ```lm2
  tensor\mint\mt_local_response_norm(input_t input_size input_alpha input_beta input_k)
  ```

  **Реализация в заголовке:** [mint.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1875) · [Адаптер LMX: tensor.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201)

  Источник: [mint.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-252) · [Адаптер LMX: tensor.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201) · [mint.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-253) · [Адаптер LMX: tensor.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_b29a051fc5257f8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:253 (mint: mt_local_response_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-253) · [Адаптер LMX: tensor.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201)

- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L767)

  Поэлементное умножение

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L767):**

  ```lm2
  tensor\mint\mt_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [mint.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2453) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  Источник: [mint.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-266) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-267) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_450a7a5d21c3a3c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:267 (mint: mt_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-267) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L779)

  Поэлементное вычитание

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L779):**

  ```lm2
  tensor\mint\mt_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [mint.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2804) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  Источник: [mint.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-277) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-278) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_1fa233b5800a3352).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:278 (mint: mt_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-278) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L794)

  Клонировать тензор. Новый тензор будет управлять собственной областью memory для своих данных.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L794):**

  ```lm2
  tensor\mint\mt_tensor_clone(input_t)
  ```

  **Реализация в заголовке:** [mint.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-744) · [Адаптер LMX: tensor.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783)

  Источник: [mint.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-297) · [Адаптер LMX: tensor.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783) · [mint.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-299) · [Адаптер LMX: tensor.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_62bcc0a0d156c544).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:299 (mint: mt_tensor_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-299) · [Адаптер LMX: tensor.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783)

- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L809)

  Получить количество элементов тензора

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L809):**

  ```lm2
  tensor\mint\mt_tensor_count_element(input_t)
  ```

  **Реализация в заголовке:** [mint.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-748) · [Адаптер LMX: tensor.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798)

  Источник: [mint.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-300) · [Адаптер LMX: tensor.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798) · [mint.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-301) · [Адаптер LMX: tensor.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_8ec8ab463f0558b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:301 (mint: mt_tensor_count_element)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-301) · [Адаптер LMX: tensor.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798)

- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L845)

  Вспомогательная function для печати сводки тензора

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L845):**

  ```lm2
  tensor\mint\mt_tensor_debug_info(input_t)
  ```

  **Реализация в заголовке:** [mint.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3226) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  Источник: [mint.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-302) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-303) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_d3f80f258667dbd9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:303 (mint: mt_tensor_debug_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-303) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L486)

  Эта function дополняет тензор размерами до 4.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L486):**

  ```lm2
  tensor\mint\mt_tensor_pad(input_t input_pads input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  constant_val: значение постоянного заполнения (не используется в режиме отражения).

  </details>

  **Реализация в заголовке:** [mint.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2271) · [Адаптер LMX: tensor.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471)

  Источник: [mint.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2264) · [Адаптер LMX: tensor.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471) · [mint.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-310) · [Адаптер LMX: tensor.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_545a72391594ef55).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:310 (mint: mt_tensor_pad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-310) · [Адаптер LMX: tensor.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471)

- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L867)

  Распечатать представление тензорного содержимого

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L867):**

  ```lm2
  tensor\mint\mt_tensor_print(input_t)
  ```

  **Реализация в заголовке:** [mint.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3035) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  Источник: [mint.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-313) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-314) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_927be6f2cd9bff60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:314 (mint: mt_tensor_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-314) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L162)

  4D-тензор с повышенной дискретизацией (NCHW, пакет изображений). Режим масштабирования 0: ближайший, 1: билинейный.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L162):**

  ```lm2
  tensor\mint\mt_upsample(input_input input_x_scale input_y_scale input_mode)
  ```

  **Реализация в заголовке:** [mint.h:2813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2813) · [Адаптер LMX: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144)

  Источник: [mint.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-281) · [Адаптер LMX: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144) · [mint.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-283) · [Адаптер LMX: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_3836ad0fea24b776).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:283 (mint: mt_upsample)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-283) · [Адаптер LMX: tensor.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144)

- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2570)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2570):**

  ```lm2
  tensor\utensil\ut_add(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1209) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  Источник: [utensil.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1209) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_52be36968b5e4ae4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1209 (utensil: ut_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1209) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2580)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2580):**

  ```lm2
  tensor\utensil\ut_div(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1212) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  Источник: [utensil.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1212) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_45efe6caa18951e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1212 (utensil: ut_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1212) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2492)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2492):**

  ```lm2
  tensor\utensil\ut_exp(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1202) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  Источник: [utensil.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1202) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_f00218bf6cf6b71e).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1202 (utensil: ut_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1202) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2600)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2600):**

  ```lm2
  tensor\utensil\ut_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1211) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  Источник: [utensil.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1211) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c7ddaab11bb2a9e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1211 (utensil: ut_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1211) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2519)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2519):**

  ```lm2
  tensor\utensil\ut_neg(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1201) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  Источник: [utensil.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1201) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_09ef332fb7fb77ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1201 (utensil: ut_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1201) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2610)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2610):**

  ```lm2
  tensor\utensil\ut_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1210) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  Источник: [utensil.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1210) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_cc64f09763cab961).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1210 (utensil: ut_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1210) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

<a id="example-capi_8ec8ab463f0558b0"></a>
#### Пример на LMX · `mt_tensor_count_element`

На CPU хранится тензор с размерами 2 × 3 × 4. Узнаем число элементов, чтобы обойти их по одному.

```lm2
TensorElements:
    @tensor\mint\mt_tensor: samples
    return: int
    run:
        return: tensor\mint\mt_tensor_count_element(samples)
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

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1050)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1050):**

  ```lm2
  tensor\utensil\gemm(input_a input_b input_c input_m input_n input_k input_ta input_tb)
  ```

  **Реализация в заголовке:** [utensil.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1235) · [Адаптер LMX: tensor.lm2:1028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1028)

  Источник: [utensil.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1235) · [Адаптер LMX: tensor.lm2:1028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1028)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0b91f3608b77d01b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1235 (utensil: gemm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1235) · [Адаптер LMX: tensor.lm2:1028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1028)

- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L755)

  Умножение матриц. И a, и b должны иметь размеры 2.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L755):**

  ```lm2
  tensor\mint\mt_matmul(input_a input_b)
  ```

  <a id="worked-capi_0a4443a4477ca02f"></a>
  **Пример на LMX · `mt_matmul`**

  Сохраним адрес, возвращённый `mt_matmul`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_matmul(a b)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2171) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  Источник: [mint.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-255) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-256) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_0a4443a4477ca02f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:256 (mint: mt_matmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-256) · [Адаптер LMX: tensor.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

  <a id="scenario-more_science_mint_matrix_product"></a>
  **Произведение матриц Mint**

  Перемножим матрицы [[1,2],[3,4]] и [[2,0],[1,2]], обе размером 2×2. Их элементы записаны по строкам.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/tensor.lm2"

  MintMatrixProduct:
      return: int
      run:
          [2]int: shape := [2, 2]
          [4]float: av := [1, 2, 3, 4]
          [4]float: bv := [2, 0, 1, 2]
          [4]float: expected := [4, 4, 10, 8]
          @tensor\mint\mt_tensor: a := tensor\mt_tensor_alloc_values(@shape[0] 2 @av[0])
          @tensor\mint\mt_tensor: b := tensor\mt_tensor_alloc_values(@shape[0] 2 @bv[0])
          Standard\assert(a != 0 && b != 0)
          @tensor\mint\mt_tensor: out := tensor\mt_matmul(a b)
          Standard\assert(out != 0)
          Standard\assert(out\ndim = 2 && out\shape[0] = 2 && out\shape[1] = 2)
          int: i := 0
          while: i < 4
              Standard\assert(out\data[i] = expected[i])
              i := i + 1
          tensor\mt_tensor_free(out)
          tensor\mt_tensor_free(b)
          tensor\mt_tensor_free(a)
          Standard\puts("matrix product = [[4, 4], [10, 8]]")
          return: 0
  ```

  Получаем [[4,4],[10,8]]. Проверим каждую координату и освободим оба входных тензора и отдельный результат.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.lm3&lang=ru&ref=main#line-1)

- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2590)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2590):**

  ```lm2
  tensor\utensil\ut_matmul(input_a input_b)
  ```

  **Реализация в заголовке:** [utensil.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1250) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  Источник: [utensil.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1250) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e277d14a04d4b4e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1250 (utensil: ut_matmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1250) · [Адаптер LMX: tensor.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2559)

  <a id="scenario-more_science_utensil_matrix_product"></a>
  **Произведение матриц Utensil**

  Перемножим матрицы [[1,2],[3,4]] и [[2,0],[1,2]], обе размером 2×2. Их элементы записаны по строкам.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/tensors_utensil.lm2"

  UtensilMatrixProduct:
      return: int
      run:
          [2]int: shape := [2, 2]
          [4]float: av := [1, 2, 3, 4]
          [4]float: bv := [2, 0, 1, 2]
          [4]float: expected := [4, 4, 10, 8]
          @tensor\utensil\ut_tensor: a := tensor\ut_from_data(2 @shape[0] @av[0] UtensilNative\cpuDevice())
          @tensor\utensil\ut_tensor: b := tensor\ut_from_data(2 @shape[0] @bv[0] UtensilNative\cpuDevice())
          Standard\assert(a != 0 && b != 0)
          @tensor\utensil\ut_tensor: out := tensor\ut_matmul(a b)
          Standard\assert(out != 0)
          Standard\assert(out\shape\ndim = 2 && out\shape\shape[0] = 2 && out\shape\shape[1] = 2)
          int: i := 0
          while: i < 4
              Standard\assert(out\data[i] = expected[i])
              i := i + 1
          tensor\ut_free(out)
          tensor\ut_free(b)
          tensor\ut_free(a)
          Standard\puts("matrix product = [[4, 4], [10, 8]]")
          return: 0
  ```

  Получаем [[4,4],[10,8]]. Проверим каждую координату и освободим оба входных тензора и отдельный результат.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.lm3&lang=ru&ref=main#line-1)

- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L2197)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L2197):**

  ```lm2
  tensor\utensil\ut_matmul_t(input_a input_b input_ta input_tb)
  ```

  **Реализация в заголовке:** [utensil.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1301) · [Адаптер LMX: tensor.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2182)

  Источник: [utensil.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1301) · [Адаптер LMX: tensor.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2182)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_adbce6f8dc6ef61d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1301 (utensil: ut_matmul_t)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1301) · [Адаптер LMX: tensor.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2182)

<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `model`, `name` | Модель и имя нужного входа/выхода. |
| `x`, `t`, `w`, `b` | Входной тензор, веса и bias; affine вычисляет матричное произведение и прибавляет bias по выходным координатам. |
| `l`, `cache`, `training` | Слой, сохраняемые промежуточные значения и режим обучения. |
| `callbak`, `data`, `kind` | Callback пользовательского слоя, его данные и вид операции. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L913)

  Аффинное преобразование, т. е. matmul(x, w) + b. Тензор b должен иметь одно измерение с длиной конечного измерения результата matmul. Операция сложения будет транслировать b по первому измерению matmul(x, w).

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L913):**

  ```lm2
  tensor\mint\mt_affine(input_x input_w input_b)
  ```

  **Реализация в заголовке:** [mint.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1249) · [Адаптер LMX: tensor.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897)

  Источник: [mint.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-222) · [Адаптер LMX: tensor.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897) · [mint.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-225) · [Адаптер LMX: tensor.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_f23a2c432d8b3834).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:225 (mint: mt_affine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-225) · [Адаптер LMX: tensor.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897)

- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L689)

  **Форма вызова [`mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L689):**

  ```lm2
  tensor\mint\mt_layer_debug_info(input_l)
  ```

  **Реализация в заголовке:** [mint.h:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4187) · [Адаптер LMX: tensor.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-684)

  Источник: [mint.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-392) · [Адаптер LMX: tensor.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-684)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_ec3cfd4dd518c4ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:392 (mint: mt_layer_debug_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-392) · [Адаптер LMX: tensor.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-684)

- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L612)

  **Форма вызова [`mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L612):**

  ```lm2
  tensor\mint\mt_layer_kind_to_string(input_kind)
  ```

  <a id="worked-capi_6d1b16293d2ef2f6"></a>
  **Пример на LMX · `mt_layer_kind_to_string`**

  Сохраним адрес, возвращённый `mt_layer_kind_to_string`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := tensor\mint\mt_layer_kind_to_string(kind)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3621) · [Адаптер LMX: tensor.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-607)

  Источник: [mint.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-391) · [Адаптер LMX: tensor.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-607)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_6d1b16293d2ef2f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:391 (mint: mt_layer_kind_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-391) · [Адаптер LMX: tensor.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-607)

- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L95)

  **Форма вызова [`mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L95):**

  ```lm2
  tensor\mint\mt_model_get_output(input_model input_name)
  ```

  **Реализация в заголовке:** [mint.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4105) · [Адаптер LMX: tensor.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-88)

  Источник: [mint.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-383) · [Адаптер LMX: tensor.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_8f68a748d7ba8213).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:383 (mint: mt_model_get_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-383) · [Адаптер LMX: tensor.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-88)

- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L122)

  **Форма вызова [`mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L122):**

  ```lm2
  tensor\mint\mt_model_run(input_model input_callbak input_data)
  ```

  **Реализация в заголовке:** [mint.h:4120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4120) · [Адаптер LMX: tensor.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-113)

  Источник: [mint.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-384) · [Адаптер LMX: tensor.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_40288704a13c54d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:384 (mint: mt_model_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-384) · [Адаптер LMX: tensor.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-113)

- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L108)

  **Форма вызова [`mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L108):**

  ```lm2
  tensor\mint\mt_model_set_input(input_model input_name input_t)
  ```

  **Реализация в заголовке:** [mint.h:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4172) · [Адаптер LMX: tensor.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-100)

  Источник: [mint.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-388) · [Адаптер LMX: tensor.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_12add7468f0c2c38).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:388 (mint: mt_model_set_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-388) · [Адаптер LMX: tensor.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-100)

- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1538)

  stats and update running_mean/running_var (EMA); training=false вместо этого нормализуется с текущей статистикой (оценка/вывод), что соответствует nn.BatchNorm2d.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1538):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_forward(input_l input_x input_training input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2392) · [Адаптер LMX: tensor.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1518)

  Источник: [utensil.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2389) · [Адаптер LMX: tensor.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1518) · [utensil.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2392) · [Адаптер LMX: tensor.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1518)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_1b32303707fde3df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2392 (utensil: ut_batchnorm2d_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2392) · [Адаптер LMX: tensor.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1518)

<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `t`, `axis` | Тензор и ось сведения. |
| `keep_dims` | Сохраняет сведённую ось с размером 1. |
| `reduce_op`, `init_val` | Callback объединения двух значений и начальное значение накопителя. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L240)

  Найдите максимальные значения по размерам

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L240):**

  ```lm2
  tensor\mint\mt_max(input_input input_axis input_keep_dims)
  ```

  <a id="worked-capi_e14346718031e20b"></a>
  **Пример на LMX · `mt_max`**

  Сохраним адрес, возвращённый `mt_max`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_max(input axis keep_dims)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2429) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

  Источник: [mint.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-260) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-261) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_e14346718031e20b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:261 (mint: mt_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-261) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L253)

  Найдите средние значения по измерениям

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L253):**

  ```lm2
  tensor\mint\mt_mean(input_input input_axis input_keep_dims)
  ```

  **Реализация в заголовке:** [mint.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2433) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

  Источник: [mint.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-262) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-263) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_51a4568d2922a976).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:263 (mint: mt_mean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-263) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L266)

  Найдите минимальные значения по размерам

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L266):**

  ```lm2
  tensor\mint\mt_min(input_input input_axis input_keep_dims)
  ```

  **Реализация в заголовке:** [mint.h:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2448) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

  Источник: [mint.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-264) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-265) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_955e8c53bd63686b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:265 (mint: mt_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-265) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L387)

  Общая function сокращения

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L387):**

  ```lm2
  tensor\mint\mt_reduce(input_t input_axis input_reduce_op input_init_val input_keep_dims)
  ```

  **Реализация в заголовке:** [mint.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2675) · [Адаптер LMX: tensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367)

  Источник: [mint.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-268) · [Адаптер LMX: tensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367) · [mint.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-269) · [Адаптер LMX: tensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_f06cb40a7ade7d6a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:269 (mint: mt_reduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-269) · [Адаптер LMX: tensor.lm2:367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367)

- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L279)

  Найдите значения суммы по измерениям

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L279):**

  ```lm2
  tensor\mint\mt_sum(input_input input_axis input_keep_dims)
  ```

  **Реализация в заголовке:** [mint.h:2809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2809) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

  Источник: [mint.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-279) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-280) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_abcf1e70168650a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:280 (mint: mt_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-280) · [Адаптер LMX: tensor.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `shape`, `ndim` | Массив размеров и число осей создаваемого тензора. |
| `value`, `values` | Общее значение заполнения или массив начальных элементов. |
| `t`, `model`, `l`, `c` | Тензор, модель, слой или cache, ресурсы которых освобождаются. |
| `dev` | Устройство размещения данных тензора. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L698)

  **Форма вызова [`mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L698):**

  ```lm2
  tensor\mint\mt_model_free(input_model)
  ```

  **Реализация в заголовке:** [mint.h:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3590) · [Адаптер LMX: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694)

  Источник: [mint.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-382) · [Адаптер LMX: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_84fa6a45c30c06f6).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:382 (mint: mt_model_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-382) · [Адаптер LMX: tensor.lm2:694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694)

- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L31)

  Выделить тензор без инициализации значения

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L31):**

  ```lm2
  tensor\mint\mt_tensor_alloc(input_shape input_ndim)
  ```

  **Реализация в заголовке:** [mint.h:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3185) · [Адаптер LMX: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

  Источник: [mint.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-289) · [Адаптер LMX: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18) · [mint.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-290) · [Адаптер LMX: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_7b860fe894029519).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:290 (mint: mt_tensor_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-290) · [Адаптер LMX: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L63)

  Выделите тензор и заполните данные постоянным значением

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L63):**

  ```lm2
  tensor\mint\mt_tensor_alloc_fill(input_shape input_ndim input_value)
  ```

  **Реализация в заголовке:** [mint.h:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3199) · [Адаптер LMX: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48)

  Источник: [mint.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-291) · [Адаптер LMX: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48) · [mint.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-292) · [Адаптер LMX: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_3187fe68c01b575c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:292 (mint: mt_tensor_alloc_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-292) · [Адаптер LMX: tensor.lm2:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48)

- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L43)

  Выделите тензор и заполните данные случайными значениями в диапазоне от 0 до 1.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L43):**

  ```lm2
  tensor\mint\mt_tensor_alloc_random(input_shape input_ndim)
  ```

  **Реализация в заголовке:** [mint.h:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3217) · [Адаптер LMX: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

  Источник: [mint.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-295) · [Адаптер LMX: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18) · [mint.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-296) · [Адаптер LMX: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_5b685e55776bfcfb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:296 (mint: mt_tensor_alloc_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-296) · [Адаптер LMX: tensor.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L83)

  Выделите тензор и заполните данные указанным array значений.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L83):**

  ```lm2
  tensor\mint\mt_tensor_alloc_values(input_shape input_ndim input_values)
  ```

  **Реализация в заголовке:** [mint.h:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3208) · [Адаптер LMX: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68)

  Источник: [mint.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-293) · [Адаптер LMX: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68) · [mint.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-294) · [Адаптер LMX: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_3f49313fce314214).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:294 (mint: mt_tensor_alloc_values)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-294) · [Адаптер LMX: tensor.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68)

- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L856)

  Свободный тензор

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L856):**

  ```lm2
  tensor\mint\mt_tensor_free(input_t)
  ```

  <a id="worked-capi_71ba831c07f927f5"></a>
  **Пример на LMX · `mt_tensor_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      tensor\mint\mt_tensor_free(t)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mt_tensor_free`.

  **Реализация в заголовке:** [mint.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3272) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  Источник: [mint.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-304) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-305) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_71ba831c07f927f5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:305 (mint: mt_tensor_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-305) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1263)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1263):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_alloc(input_c input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2373) · [Адаптер LMX: tensor.lm2:1252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1252)

  Источник: [utensil.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2373) · [Адаптер LMX: tensor.lm2:1252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1252)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9455cd4b18870b14).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2373 (utensil: ut_batchnorm2d_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2373) · [Адаптер LMX: tensor.lm2:1252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1252)

- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2279)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2279):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2573) · [Адаптер LMX: tensor.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2270)

  Источник: [utensil.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2573) · [Адаптер LMX: tensor.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2270) · [utensil.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-112) · [Адаптер LMX: tensor.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2270)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9e0f2c10238c9127).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2573 (utensil: ut_batchnorm2d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2573) · [Адаптер LMX: tensor.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2270)

- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2265)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2265):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2577) · [Адаптер LMX: tensor.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2256)

  Источник: [utensil.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2577) · [Адаптер LMX: tensor.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2256) · [utensil.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-103) · [Адаптер LMX: tensor.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2256)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_92d0513e387a6138).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2577 (utensil: ut_batchnorm2d_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2577) · [Адаптер LMX: tensor.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2256)

<a id="family-data"></a>
### Данные и сериализация

**Аргументы:** `filename` — Файл сериализованной модели для чтения либо записи указанной операцией.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13)

  **Форма вызова [`mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13):**

  ```lm2
  tensor\mint\mt_model_load(input_filename)
  ```

  **Реализация в заголовке:** [mint.h:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3570) · [Адаптер LMX: tensor.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-8)

  Источник: [mint.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-381) · [Адаптер LMX: tensor.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-8)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_a93e2069b73af6a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:381 (mint: mt_model_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-381) · [Адаптер LMX: tensor.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-8)

- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L679)

  Загрузите изображение в виде тензора формы CxHxW. C — количество каналов, H — высота изображения, W — ширина изображения.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L679):**

  ```lm2
  tensor\mint\mt_tensor_load_image(input_filename)
  ```

  <a id="worked-capi_2e17e0f214a978b2"></a>
  **Пример на LMX · `mt_tensor_load_image`**

  Сохраним адрес, возвращённый `mt_tensor_load_image`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\mint\mt_tensor: address := tensor\mint\mt_tensor_load_image(filename)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mint.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3281) · [Адаптер LMX: tensor.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667)

  Источник: [mint.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-306) · [Адаптер LMX: tensor.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667) · [mint.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-308) · [Адаптер LMX: tensor.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_2e17e0f214a978b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:308 (mint: mt_tensor_load_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-308) · [Адаптер LMX: tensor.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667)

<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `d`, `dev` | Состояние LayerNorm, размер последней оси и устройство хранения параметров. |
| `x`, `cache`, `c` | Входной тензор и cache статистики для последующего backward; `cache_free` освобождает его. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1278)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1278):**

  ```lm2
  tensor\utensil\ut_layernorm_alloc(input_d input_dev)
  ```

  <a id="worked-capi_8149f5151d020171"></a>
  **Пример на LMX · `ut_layernorm_alloc`**

  Соберём входные данные для `ut_layernorm_alloc` в одном описании метода.

  ```lm2
  ReadUtLayernormAlloc:
      int: d
      tensor\utensil\ut_dev: dev
      return: tensor\utensil\ut_layernorm
      run:
          return: tensor\utensil\ut_layernorm_alloc(d dev)
  ```

  При вызове `run` получим значение типа `ut_layernorm`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [utensil.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1430) · [Адаптер LMX: tensor.lm2:1267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1267)

  Источник: [utensil.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1430) · [Адаптер LMX: tensor.lm2:1267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1267)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8149f5151d020171).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1430 (utensil: ut_layernorm_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1430) · [Адаптер LMX: tensor.lm2:1267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1267)

- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2387)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2387):**

  ```lm2
  tensor\utensil\ut_layernorm_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1585) · [Адаптер LMX: tensor.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2378)

  Источник: [utensil.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1585) · [Адаптер LMX: tensor.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2378) · [utensil.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-45) · [Адаптер LMX: tensor.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2378)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_458ae397d6beaa55).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1585 (utensil: ut_layernorm_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1585) · [Адаптер LMX: tensor.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2378)

- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1708)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1708):**

  ```lm2
  tensor\utensil\ut_layernorm_forward(input_l input_x input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1446) · [Адаптер LMX: tensor.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1693)

  Источник: [utensil.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1445) · [Адаптер LMX: tensor.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1693) · [utensil.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1446) · [Адаптер LMX: tensor.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1693)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2fb3e217e8d528e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1446 (utensil: ut_layernorm_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1446) · [Адаптер LMX: tensor.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1693)

- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2373)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2373):**

  ```lm2
  tensor\utensil\ut_layernorm_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1589) · [Адаптер LMX: tensor.lm2:2364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2364)

  Источник: [utensil.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1589) · [Адаптер LMX: tensor.lm2:2364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2364) · [utensil.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-38) · [Адаптер LMX: tensor.lm2:2364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2364)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_57c2ad3a41a5a528).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1589 (utensil: ut_layernorm_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1589) · [Адаптер LMX: tensor.lm2:2364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2364)

<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `t`, `input` | Входной тензор; формы `_inplace` изменяют его данные. |
| `out`, `n` | Выходной массив и число элементов в low-level формах. |
| `alpha` | Наклон отрицательной части LeakyReLU. |
| `axis`, `dim` | Ось нормализации softmax либо размер последнего измерения в векторной форме. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1361)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1361):**

  ```lm2
  tensor\utensil\ew_hardsigmoid(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1149) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  Источник: [utensil.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1149) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_865df414a4cd29bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1149 (utensil: ew_hardsigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1149) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1372)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1372):**

  ```lm2
  tensor\utensil\ew_hardswish(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1152) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  Источник: [utensil.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1152) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2d6ff3fb9a1a2678).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1152 (utensil: ew_hardswish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1152) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1394)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1394):**

  ```lm2
  tensor\utensil\ew_relu(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1143) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  Источник: [utensil.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1143) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_cc68fae88512fecc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1143 (utensil: ew_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1143) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1405)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1405):**

  ```lm2
  tensor\utensil\ew_relu6(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1146) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  Источник: [utensil.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1146) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0ad7f5b083f9a609).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1146 (utensil: ew_relu6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1146) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1416)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1416):**

  ```lm2
  tensor\utensil\ew_sigmoid(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1137) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  Источник: [utensil.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1137) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0c60b894c8c18922).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1137 (utensil: ew_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1137) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1427)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1427):**

  ```lm2
  tensor\utensil\ew_tanh(input_out input_a input_n)
  ```

  **Реализация в заголовке:** [utensil.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1140) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  Источник: [utensil.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1140) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c105a1a0a4fdc4f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1140 (utensil: ew_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1140) · [Адаптер LMX: tensor.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1338)

- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L139)

  Дырявое релю

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L139):**

  ```lm2
  tensor\mint\mt_leaky_relu_inplace(input_t input_alpha)
  ```

  **Реализация в заголовке:** [mint.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1869) · [Адаптер LMX: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127)

  Источник: [mint.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-250) · [Адаптер LMX: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127) · [mint.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-251) · [Адаптер LMX: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_9c8d1033dfe4b583).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:251 (mint: mt_leaky_relu_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-251) · [Адаптер LMX: tensor.lm2:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127)

- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L823)

  function активации Relu, версия на месте.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L823):**

  ```lm2
  tensor\mint\mt_relu_inplace(input_t)
  ```

  <a id="worked-capi_2fee9d9ad6b51807"></a>
  **Пример на LMX · `mt_relu_inplace`**

  Посчитаем вызовы `mt_relu_inplace` при обработке очередного элемента.

  ```lm2
  if: hasItem
      tensor\mint\mt_relu_inplace(t)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [mint.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2719) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  Источник: [mint.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-271) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-272) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_2fee9d9ad6b51807).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:272 (mint: mt_relu_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-272) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L834)

  function активации сигмовидной кишки, версия на месте.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L834):**

  ```lm2
  tensor\mint\mt_sigmoid_inplace(input_t)
  ```

  **Реализация в заголовке:** [mint.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2771) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  Источник: [mint.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-273) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-274) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_0adfb184da699e0c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:274 (mint: mt_sigmoid_inplace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-274) · [Адаптер LMX: tensor.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L180)

  софтмакс

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L180):**

  ```lm2
  tensor\mint\mt_softmax(input_input input_axis)
  ```

  **Реализация в заголовке:** [mint.h:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2780) · [Адаптер LMX: tensor.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167)

  Источник: [mint.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-275) · [Адаптер LMX: tensor.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167) · [mint.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-276) · [Адаптер LMX: tensor.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_629e7060c7e095e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:276 (mint: mt_softmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-276) · [Адаптер LMX: tensor.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167)

- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2501)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2501):**

  ```lm2
  tensor\utensil\ut_hardsigmoid(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1207) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  Источник: [utensil.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1207) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_ba790c753ff5b3f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1207 (utensil: ut_hardsigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1207) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2510)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2510):**

  ```lm2
  tensor\utensil\ut_hardswish(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1208) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  Источник: [utensil.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1208) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e65bfe2bdcff6716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1208 (utensil: ut_hardswish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1208) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2528)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2528):**

  ```lm2
  tensor\utensil\ut_relu(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1205) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  Источник: [utensil.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1205) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0311d7424c879691).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1205 (utensil: ut_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1205) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2537)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2537):**

  ```lm2
  tensor\utensil\ut_relu6(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1206) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  Источник: [utensil.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1206) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_1b06f42dcac6781d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1206 (utensil: ut_relu6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1206) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2546)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2546):**

  ```lm2
  tensor\utensil\ut_sigmoid(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1203) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  Источник: [utensil.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1203) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_ca8baa0b3489ccb5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1203 (utensil: ut_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1203) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1967)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1967):**

  ```lm2
  tensor\utensil\ut_softmax(input_t input_dim)
  ```

  **Реализация в заголовке:** [utensil.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2739) · [Адаптер LMX: tensor.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1956)

  Источник: [utensil.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2739) · [Адаптер LMX: tensor.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1956)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_6b31a9e74566d319).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2739 (utensil: ut_softmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2739) · [Адаптер LMX: tensor.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1956)

- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2555)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2555):**

  ```lm2
  tensor\utensil\ut_tanh(input_a)
  ```

  **Реализация в заголовке:** [utensil.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1204) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  Источник: [utensil.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1204) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_702e99d31a2cff30).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1204 (utensil: ut_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1204) · [Адаптер LMX: tensor.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2483)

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

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L318)

  Адаптивная версия среднего пула. Обычно это позволяет использовать любой произвольный входной размер для получения согласованного размера представления промежуточного уровня.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L318):**

  ```lm2
  tensor\mint\mt_adaptive_avg_pool_2d(input_x input_out_h input_out_w)
  ```

  **Реализация в заголовке:** [mint.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-765) · [Адаптер LMX: tensor.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302)

  Источник: [mint.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-216) · [Адаптер LMX: tensor.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302) · [mint.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-219) · [Адаптер LMX: tensor.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_e7e7b4bb34eabf47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:219 (mint: mt_adaptive_avg_pool_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-219) · [Адаптер LMX: tensor.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302)

- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L340)

  Средний пул

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L340):**

  ```lm2
  tensor\mint\mt_avg_pool_2d(input_x input_kernel_size input_stride input_pad)
  ```

  **Реализация в заголовке:** [mint.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1269) · [Адаптер LMX: tensor.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323)

  Источник: [mint.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-226) · [Адаптер LMX: tensor.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323) · [mint.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-227) · [Адаптер LMX: tensor.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_8766bad795ecbff4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:227 (mint: mt_avg_pool_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-227) · [Адаптер LMX: tensor.lm2:323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323)

- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L562)

  Свертка 2d

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L562):**

  ```lm2
  tensor\mint\mt_convolve_2d(input_x input_w input_b input_stride input_pads input_dilations input_group)
  ```

  **Реализация в заголовке:** [mint.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1520) · [Адаптер LMX: tensor.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539)

  Источник: [mint.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-231) · [Адаптер LMX: tensor.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539) · [mint.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-232) · [Адаптер LMX: tensor.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_6a205b43351af0cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:232 (mint: mt_convolve_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-232) · [Адаптер LMX: tensor.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539)

- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L893)

  Объединение путем взятия среднего значения каждого канала и сведения матрицы каждого канала к одному значению, то есть к среднему значению.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L893):**

  ```lm2
  tensor\mint\mt_global_avg_pool_2d(input_x)
  ```

  **Реализация в заголовке:** [mint.h:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1696) · [Адаптер LMX: tensor.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882)

  Источник: [mint.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-239) · [Адаптер LMX: tensor.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882) · [mint.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-241) · [Адаптер LMX: tensor.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_c17d632f5a0cfc8f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:241 (mint: mt_global_avg_pool_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-241) · [Адаптер LMX: tensor.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882)

- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L362)

  Эта function выполняет максимальное объединение 2D на входном тензоре 4D (format NCHW). Он перемещает ядро ​​по входным данным, выбирая максимальное значение в каждом окне.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L362):**

  ```lm2
  tensor\mint\mt_maxpool_2d(input_x input_kernel_size input_stride input_pads)
  ```

  **Реализация в заголовке:** [mint.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2204) · [Адаптер LMX: tensor.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344)

  Источник: [mint.h:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2195) · [Адаптер LMX: tensor.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344) · [mint.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-258) · [Адаптер LMX: tensor.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_d437989e58b19361).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:258 (mint: mt_maxpool_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-258) · [Адаптер LMX: tensor.lm2:344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344)

- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2059)

  (заполнение считается нулевым, что соответствует count_include_pad = True по умолчанию PyTorch)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2059):**

  ```lm2
  tensor\utensil\ut_avgpool2d(input_x input_kh input_kw input_stride input_pad)
  ```

  **Реализация в заголовке:** [utensil.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2691) · [Адаптер LMX: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2041)

  Источник: [utensil.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2689) · [Адаптер LMX: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2041) · [utensil.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2691) · [Адаптер LMX: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2041)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_34f7cef6fb928adb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2691 (utensil: ut_avgpool2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2691) · [Адаптер LMX: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2041)

- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L2102)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L2102):**

  ```lm2
  tensor\utensil\ut_col2im(input_col input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
  ```

  **Реализация в заголовке:** [utensil.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1636) · [Адаптер LMX: tensor.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2077)

  Источник: [utensil.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1636) · [Адаптер LMX: tensor.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2077)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_ee8ebacd9ad53d8f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1636 (utensil: ut_col2im)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1636) · [Адаптер LMX: tensor.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2077)

- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1183)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1183):**

  ```lm2
  tensor\utensil\ut_conv1d_alloc(input_in_c input_out_c input_kw input_stride input_pad input_bias input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1676) · [Адаптер LMX: tensor.lm2:1162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1162)

  Источник: [utensil.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1676) · [Адаптер LMX: tensor.lm2:1162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1162)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_557e3be547b1ed3f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1676 (utensil: ut_conv1d_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1676) · [Адаптер LMX: tensor.lm2:1162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1162)

- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2306)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2306):**

  ```lm2
  tensor\utensil\ut_conv1d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1768) · [Адаптер LMX: tensor.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2298)

  Источник: [utensil.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1768) · [Адаптер LMX: tensor.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2298) · [utensil.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-57) · [Адаптер LMX: tensor.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2298)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_0d8abb8b15a44573).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1768 (utensil: ut_conv1d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1768) · [Адаптер LMX: tensor.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2298)

- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1580)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1580):**

  ```lm2
  tensor\utensil\ut_conv1d_forward(input_l input_x input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1685) · [Адаптер LMX: tensor.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1566)

  Источник: [utensil.h:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1684) · [Адаптер LMX: tensor.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1566) · [utensil.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1685) · [Адаптер LMX: tensor.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1566)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_3eddd40cbd8da0e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1685 (utensil: ut_conv1d_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1685) · [Адаптер LMX: tensor.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1566)

- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2293)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2293):**

  ```lm2
  tensor\utensil\ut_conv1d_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1772) · [Адаптер LMX: tensor.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2284)

  Источник: [utensil.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1772) · [Адаптер LMX: tensor.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2284) · [utensil.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-51) · [Адаптер LMX: tensor.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2284)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_47ec9aefa7976e52).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1772 (utensil: ut_conv1d_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1772) · [Адаптер LMX: tensor.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2284)

- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1132)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1132):**

  ```lm2
  tensor\utensil\ut_conv2d_alloc(input_in_c input_out_c input_kh input_kw input_stride input_pad input_bias input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2023) · [Адаптер LMX: tensor.lm2:1109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1109)

  Источник: [utensil.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2023) · [Адаптер LMX: tensor.lm2:1109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1109)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_fe64cd1b5f868859).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2023 (utensil: ut_conv2d_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2023) · [Адаптер LMX: tensor.lm2:1109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1109)

- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2333)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2333):**

  ```lm2
  tensor\utensil\ut_conv2d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2196) · [Адаптер LMX: tensor.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2325)

  Источник: [utensil.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2196) · [Адаптер LMX: tensor.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2325) · [utensil.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-88) · [Адаптер LMX: tensor.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2325)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_420418002bd240ae).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2196 (utensil: ut_conv2d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2196) · [Адаптер LMX: tensor.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2325)

- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1622)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1622):**

  ```lm2
  tensor\utensil\ut_conv2d_forward(input_l input_x input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2033) · [Адаптер LMX: tensor.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1608)

  Источник: [utensil.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2032) · [Адаптер LMX: tensor.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1608) · [utensil.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2033) · [Адаптер LMX: tensor.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1608)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_b77568783e1ab562).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2033 (utensil: ut_conv2d_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2033) · [Адаптер LMX: tensor.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1608)

- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2320)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2320):**

  ```lm2
  tensor\utensil\ut_conv2d_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2201) · [Адаптер LMX: tensor.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2311)

  Источник: [utensil.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2201) · [Адаптер LMX: tensor.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2311) · [utensil.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-81) · [Адаптер LMX: tensor.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2311)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_7ec4c9b337a87d2c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2201 (utensil: ut_conv2d_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2201) · [Адаптер LMX: tensor.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2311)

- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1158)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1158):**

  ```lm2
  tensor\utensil\ut_dwconv2d_alloc(input_c input_kh input_kw input_stride input_pad input_bias input_dev)
  ```

  **Реализация в заголовке:** [utensil.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2213) · [Адаптер LMX: tensor.lm2:1137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1137)

  Источник: [utensil.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2213) · [Адаптер LMX: tensor.lm2:1137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1137)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_118ec78122f0629f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2213 (utensil: ut_dwconv2d_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2213) · [Адаптер LMX: tensor.lm2:1137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1137)

- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2359)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2359):**

  ```lm2
  tensor\utensil\ut_dwconv2d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2361) · [Адаптер LMX: tensor.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2351)

  Источник: [utensil.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2361) · [Адаптер LMX: tensor.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2351) · [utensil.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-99) · [Адаптер LMX: tensor.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2351)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_cfc95059a5a34f0b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2361 (utensil: ut_dwconv2d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2361) · [Адаптер LMX: tensor.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2351)

- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1664)

  фильтр (без межканального смешивания) — половина по глубине разделяемого по глубине преобразования; затем введите 1x1 ut_conv2d для поточечной половины.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1664):**

  ```lm2
  tensor\utensil\ut_dwconv2d_forward(input_l input_x input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2224) · [Адаптер LMX: tensor.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1649)

  Источник: [utensil.h:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2221) · [Адаптер LMX: tensor.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1649) · [utensil.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2224) · [Адаптер LMX: tensor.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1649)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_fcf75e38df77fecc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2224 (utensil: ut_dwconv2d_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2224) · [Адаптер LMX: tensor.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1649)

- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2346)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2346):**

  ```lm2
  tensor\utensil\ut_dwconv2d_free(input_l)
  ```

  **Реализация в заголовке:** [utensil.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2365) · [Адаптер LMX: tensor.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2338)

  Источник: [utensil.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2365) · [Адаптер LMX: tensor.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2338) · [utensil.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-93) · [Адаптер LMX: tensor.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2338)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e9fd67eabb07f27e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2365 (utensil: ut_dwconv2d_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2365) · [Адаптер LMX: tensor.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2338)

- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2719)

  ===================================================== Пулинг ====================================================

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2719):**

  ```lm2
  tensor\utensil\ut_global_avgpool2d(input_x)
  ```

  <a id="worked-capi_5c1951294be48454"></a>
  **Пример на LMX · `ut_global_avgpool2d`**

  Сохраним адрес, возвращённый `ut_global_avgpool2d`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\utensil\ut_tensor: address := tensor\utensil\ut_global_avgpool2d(x)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  нужны только H,W, которые у вызывающего объекта уже есть из собственной формы x.

  </details>

  **Реализация в заголовке:** [utensil.h:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2588) · [Адаптер LMX: tensor.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2708)

  Источник: [utensil.h:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2582) · [Адаптер LMX: tensor.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2708) · [utensil.h:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2588) · [Адаптер LMX: tensor.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2708)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_5c1951294be48454).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2588 (utensil: ut_global_avgpool2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2588) · [Адаптер LMX: tensor.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2708)

- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L2072)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L2072):**

  ```lm2
  tensor\utensil\ut_im2col(input_x input_kh input_kw input_stride input_pad)
  ```

  **Реализация в заголовке:** [utensil.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1598) · [Адаптер LMX: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2041)

  Источник: [utensil.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1598) · [Адаптер LMX: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2041)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_671ce4019116b561).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1598 (utensil: ut_im2col)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1598) · [Адаптер LMX: tensor.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2041)

- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2156)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2156):**

  ```lm2
  tensor\utensil\ut_maxpool2d(input_x input_kh input_kw input_stride input_pad input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:2643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2643) · [Адаптер LMX: tensor.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2136)

  Источник: [utensil.h:2642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2642) · [Адаптер LMX: tensor.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2136) · [utensil.h:2643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2643) · [Адаптер LMX: tensor.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2136)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e8dccb2903cea976).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2643 (utensil: ut_maxpool2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2643) · [Адаптер LMX: tensor.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2136)

- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2454)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2454):**

  ```lm2
  tensor\utensil\ut_maxpool2d_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2684) · [Адаптер LMX: tensor.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2445)

  Источник: [utensil.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2684) · [Адаптер LMX: tensor.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2445) · [utensil.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-117) · [Адаптер LMX: tensor.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2445)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2da7a865648580f4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2684 (utensil: ut_maxpool2d_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2684) · [Адаптер LMX: tensor.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2445)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | Состояние LSTM, размер входа/скрытого состояния и устройство. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Вход одного шага/последовательности и начальные либо предыдущие скрытое состояние и память. |
| `h_n`, `c_n`, `c_out` | Выходные конечные состояния последовательности либо новая память шага. |
| `cache`, `c` | Сохранённые промежуточные значения для backward; соответствующие `cache_free` освобождают их. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1225)

  ===================================================== LSTM ===================================================== Ванильный однослойный LSTM.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1225):**

  ```lm2
  tensor\utensil\ut_lstm_alloc(input_in input_hidden input_dev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ===================================================== LSTM ===================================================== Ванильный однослойный LSTM. Два больших matmuls на каждый шаг (x@W_ih, h@W_hh) проходят через ut_matmul, поэтому они выполняются на любом устройстве, на котором указаны веса/входы; Нелинейность стробирования и обновление состояния представляют собой простой цикл CPU, точно так же, как conv1d/conv2d завершают добавление смещения, а Layernorm/batchnorm2d вычисляют свою статистику. Укладка слоев или двунаправленная работа остается на усмотрение вызывающей стороны — соедините два instance ut_lstm вместе.

  </details>

  **Реализация в заголовке:** [utensil.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1787) · [Адаптер LMX: tensor.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1208)

  Источник: [utensil.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1777) · [Адаптер LMX: tensor.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1208) · [utensil.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1787) · [Адаптер LMX: tensor.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1208)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_59216c3c357f44e1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1787 (utensil: ut_lstm_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1787) · [Адаптер LMX: tensor.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1208)

- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2427)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2427):**

  ```lm2
  tensor\utensil\ut_lstm_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1931) · [Адаптер LMX: tensor.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2419)

  Источник: [utensil.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1931) · [Адаптер LMX: tensor.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2419) · [utensil.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-71) · [Адаптер LMX: tensor.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2419)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_7bc12295fea6f554).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1931 (utensil: ut_lstm_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1931) · [Адаптер LMX: tensor.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2419)

- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1865)

  cache может быть NULL для прохода только для вывода (состояние шлюза для каждого шага не сохраняется, так же, как и передача NULL в _forward любого другого уровня в этом файле). Возвращает h_seq [T,B,скрытый]; записывает конечное состояние в *h_n/*c_n , если задано (оба новых тензора, которые вызывающий абонент должен освободить).

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1865):**

  ```lm2
  tensor\utensil\ut_lstm_forward_seq(input_l input_x_seq input_h0 input_c0 input_cache input_h_n input_c_n)
  ```

  **Реализация в заголовке:** [utensil.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1946) · [Адаптер LMX: tensor.lm2:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1840)

  Источник: [utensil.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1941) · [Адаптер LMX: tensor.lm2:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1840) · [utensil.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1946) · [Адаптер LMX: tensor.lm2:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1840)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_a4d096f293fd92fe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1946 (utensil: ut_lstm_forward_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1946) · [Адаптер LMX: tensor.lm2:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1840)

- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2414)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2414):**

  ```lm2
  tensor\utensil\ut_lstm_free(input_l)
  ```

  <a id="worked-capi_92ec5eff87bb8ad3"></a>
  **Пример на LMX · `ut_lstm_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      tensor\utensil\ut_lstm_free(l)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ut_lstm_free`.

  **Реализация в заголовке:** [utensil.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1936) · [Адаптер LMX: tensor.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2405)

  Источник: [utensil.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1936) · [Адаптер LMX: tensor.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2405) · [utensil.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-62) · [Адаптер LMX: tensor.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2405)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_92ec5eff87bb8ad3).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1936 (utensil: ut_lstm_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1936) · [Адаптер LMX: tensor.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2405)

- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2440)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2440):**

  ```lm2
  tensor\utensil\ut_lstm_seq_cache_free(input_c)
  ```

  **Реализация в заголовке:** [utensil.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2013) · [Адаптер LMX: tensor.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2432)

  Источник: [utensil.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2013) · [Адаптер LMX: tensor.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2432) · [utensil.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-76) · [Адаптер LMX: tensor.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2432)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9825136145cf75b9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2013 (utensil: ut_lstm_seq_cache_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2013) · [Адаптер LMX: tensor.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2432)

- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1835)

  состояние в *c_out:[B,hidden] (обязательно; вызывающая сторона владеет возвращенным тензором и обычно передает его обратно как c_prev на следующем шаге).

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1835):**

  ```lm2
  tensor\utensil\ut_lstm_step(input_l input_x input_h_prev input_c_prev input_c_out input_cache)
  ```

  **Реализация в заголовке:** [utensil.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1804) · [Адаптер LMX: tensor.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1813)

  Источник: [utensil.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1801) · [Адаптер LMX: tensor.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1813) · [utensil.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1804) · [Адаптер LMX: tensor.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1813)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8122b140bc2822c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1804 (utensil: ut_lstm_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1804) · [Адаптер LMX: tensor.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1813)

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `l` | Линейный слой с матрицей весов и bias. |
| `x` | Входной тензор с последним размером, равным числу входов слоя; результат имеет число выходов слоя. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1725)

  выход = x@W + смещение

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1725):**

  ```lm2
  tensor\utensil\ut_linear_forward(input_l input_x)
  ```

  <a id="worked-capi_8f9847aea7bbb0c2"></a>
  **Пример на LMX · `ut_linear_forward`**

  Сохраним адрес, возвращённый `ut_linear_forward`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\utensil\ut_tensor: address := tensor\utensil\ut_linear_forward(l x)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [utensil.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1339) · [Адаптер LMX: tensor.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1713)

  Источник: [utensil.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1337) · [Адаптер LMX: tensor.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1713) · [utensil.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1339) · [Адаптер LMX: tensor.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1713)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8f9847aea7bbb0c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1339 (utensil: ut_linear_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1339) · [Адаптер LMX: tensor.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1713)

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

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2652)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2652):**

  ```lm2
  tensor\utensil\ut_mse(input_pred input_target input_grad_in)
  ```

  **Реализация в заголовке:** [utensil.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2808) · [Адаптер LMX: tensor.lm2:2639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2639)

  Источник: [utensil.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2808) · [Адаптер LMX: tensor.lm2:2639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2639)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_39f1c95ba963d9cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2808 (utensil: ut_mse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2808) · [Адаптер LMX: tensor.lm2:2639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2639)

- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L534)

  Выполнить нормализацию instance

  **Условия сборки**

  - Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
  - Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L534):**

  ```lm2
  tensor\mint\mt_instance_normalize(input_t input_scale input_b input_epsilon)
  ```

  **Реализация в заголовке:** [mint.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1812) · [Адаптер LMX: tensor.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517)

  Источник: [mint.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-247) · [Адаптер LMX: tensor.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517) · [mint.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-248) · [Адаптер LMX: tensor.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.ru.md#method-capi_5ddf7975f330e3f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:248 (mint: mt_instance_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-248) · [Адаптер LMX: tensor.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517)

- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1473)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1473):**

  ```lm2
  tensor\utensil\ut_adam_alloc(input_params input_n input_lr input_beta1 input_beta2 input_eps input_wd)
  ```

  **Реализация в заголовке:** [utensil.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2879) · [Адаптер LMX: tensor.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1452)

  Источник: [utensil.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2879) · [Адаптер LMX: tensor.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1452)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_e73600adbdf136ec).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2879 (utensil: ut_adam_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2879) · [Адаптер LMX: tensor.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1452)

- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2251)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2251):**

  ```lm2
  tensor\utensil\ut_adam_free(input_o)
  ```

  **Реализация в заголовке:** [utensil.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2924) · [Адаптер LMX: tensor.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2242)

  Источник: [utensil.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2924) · [Адаптер LMX: tensor.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2242)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_aa9ef598a469c5a3).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2924 (utensil: ut_adam_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2924) · [Адаптер LMX: tensor.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2242)

- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1489)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1489):**

  ```lm2
  tensor\utensil\ut_adam_step(input_o input_clip)
  ```

  **Реализация в заголовке:** [utensil.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2898) · [Адаптер LMX: tensor.lm2:1478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1478)

  Источник: [utensil.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2898) · [Адаптер LMX: tensor.lm2:1478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1478)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9e39a0f2c0dd62a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2898 (utensil: ut_adam_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2898) · [Адаптер LMX: tensor.lm2:1478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1478)

- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2131)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2131):**

  ```lm2
  tensor\utensil\ut_avgpool2d_backward(input_grad_out input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
  ```

  **Реализация в заголовке:** [utensil.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2713) · [Адаптер LMX: tensor.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2106)

  Источник: [utensil.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2713) · [Адаптер LMX: tensor.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2106)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_4da17210055bc61b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2713 (utensil: ut_avgpool2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2713) · [Адаптер LMX: tensor.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2106)

- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1513)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1513):**

  ```lm2
  tensor\utensil\ut_batchnorm2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2497) · [Адаптер LMX: tensor.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1494)

  Источник: [utensil.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2497) · [Адаптер LMX: tensor.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1494) · [utensil.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-112) · [Адаптер LMX: tensor.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1494)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_95f7ded0bddf847a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2497 (utensil: ut_batchnorm2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2497) · [Адаптер LMX: tensor.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1494)

- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1561)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1561):**

  ```lm2
  tensor\utensil\ut_conv1d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1723) · [Адаптер LMX: tensor.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1543)

  Источник: [utensil.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1723) · [Адаптер LMX: tensor.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1543) · [utensil.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-57) · [Адаптер LMX: tensor.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1543)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_8b44ac173c4d995f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1723 (utensil: ut_conv1d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1723) · [Адаптер LMX: tensor.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1543)

- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1603)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1603):**

  ```lm2
  tensor\utensil\ut_conv2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2110) · [Адаптер LMX: tensor.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1585)

  Источник: [utensil.h:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2110) · [Адаптер LMX: tensor.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1585) · [utensil.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-88) · [Адаптер LMX: tensor.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1585)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_502e0fcc8455fd43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2110 (utensil: ut_conv2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2110) · [Адаптер LMX: tensor.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1585)

- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1935)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1935):**

  ```lm2
  tensor\utensil\ut_cross_entropy(input_logits input_labels input_grad_in)
  ```

  **Реализация в заголовке:** [utensil.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2784) · [Адаптер LMX: tensor.lm2:1922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1922)

  Источник: [utensil.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2784) · [Адаптер LMX: tensor.lm2:1922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1922)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_856e80e7a2f7330e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2784 (utensil: ut_cross_entropy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2784) · [Адаптер LMX: tensor.lm2:1922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1922)

- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1644)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1644):**

  ```lm2
  tensor\utensil\ut_dwconv2d_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2283) · [Адаптер LMX: tensor.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1627)

  Источник: [utensil.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2283) · [Адаптер LMX: tensor.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1627) · [utensil.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-99) · [Адаптер LMX: tensor.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1627)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_4d4dbabf530717a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2283 (utensil: ut_dwconv2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2283) · [Адаптер LMX: tensor.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1627)

- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2019)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2019):**

  ```lm2
  tensor\utensil\ut_global_avgpool2d_backward(input_grad_out input_H input_W)
  ```

  **Реализация в заголовке:** [utensil.h:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2615) · [Адаптер LMX: tensor.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2006)

  Источник: [utensil.h:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2615) · [Адаптер LMX: tensor.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2006)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_9c242de238dfd36b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2615 (utensil: ut_global_avgpool2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2615) · [Адаптер LMX: tensor.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2006)

- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1688)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1688):**

  ```lm2
  tensor\utensil\ut_layernorm_backward(input_l input_cache input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1526) · [Адаптер LMX: tensor.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1669)

  Источник: [utensil.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1526) · [Адаптер LMX: tensor.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1669) · [utensil.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-45) · [Адаптер LMX: tensor.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1669)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_2c490674af9c2e3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1526 (utensil: ut_layernorm_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1526) · [Адаптер LMX: tensor.lm2:1669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1669)

- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1747)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1747):**

  ```lm2
  tensor\utensil\ut_linear_backward(input_l input_x input_grad_out input_dW input_db)
  ```

  **Реализация в заголовке:** [utensil.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1362) · [Адаптер LMX: tensor.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1730)

  Источник: [utensil.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1362) · [Адаптер LMX: tensor.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1730) · [utensil.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-32) · [Адаптер LMX: tensor.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1730)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_6eb76c8d41b7d9f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1362 (utensil: ut_linear_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1362) · [Адаптер LMX: tensor.lm2:1730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1730)

- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1781)

  обнуленный [B,hidden] тензор на последнем шаге последовательности). Накапливается в dW_ih/dW_hh/db (аккумуляторы, принадлежащие вызывающему абоненту, как и любой другой _backward в этом файле); пишет свежее *dx/*dh_prev/*dc_prev.

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1781):**

  ```lm2
  tensor\utensil\ut_lstm_backward(input_l input_c input_dh input_dc input_dW_ih input_dW_hh input_db input_dx input_dh_prev input_dc_prev)
  ```

  **Реализация в заголовке:** [utensil.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1864) · [Адаптер LMX: tensor.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1752)

  Источник: [utensil.h:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1859) · [Адаптер LMX: tensor.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1752) · [utensil.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1864) · [Адаптер LMX: tensor.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1752)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_86807652916e09e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1864 (utensil: ut_lstm_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1864) · [Адаптер LMX: tensor.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1752)

- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1808)

  временной шаг (ноль везде, кроме тех случаев, где фактически используется h_t — например, заполняется только последний срез для классификатора «многие к одному», который читает h_n). Накапливается в dW_ih/dW_hh/db; возвращает dx_seq [T,B,in].

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1808):**

  ```lm2
  tensor\utensil\ut_lstm_backward_seq(input_l input_cache input_grad_h_seq input_dW_ih input_dW_hh input_db)
  ```

  **Реализация в заголовке:** [utensil.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1985) · [Адаптер LMX: tensor.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1786)

  Источник: [utensil.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1981) · [Адаптер LMX: tensor.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1786) · [utensil.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1985) · [Адаптер LMX: tensor.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_a6c1bf189d0b1acc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1985 (utensil: ut_lstm_backward_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1985) · [Адаптер LMX: tensor.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1786)

- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1882)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1882):**

  ```lm2
  tensor\utensil\ut_maxpool2d_backward(input_cache input_grad_out)
  ```

  **Реализация в заголовке:** [utensil.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2675) · [Адаптер LMX: tensor.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1870)

  Источник: [utensil.h:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2675) · [Адаптер LMX: tensor.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1870) · [utensil.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-117) · [Адаптер LMX: tensor.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1870)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_ba29f2833046dda4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2675 (utensil: ut_maxpool2d_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2675) · [Адаптер LMX: tensor.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1870)

- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2625)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2625):**

  ```lm2
  tensor\utensil\ut_relu6_backward(input_grad_out input_fwd_input)
  ```

  **Реализация в заголовке:** [utensil.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1409) · [Адаптер LMX: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2614)

  Источник: [utensil.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1409) · [Адаптер LMX: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2614)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_7415e2194fd7b8de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1409 (utensil: ut_relu6_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1409) · [Адаптер LMX: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2614)

- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2635)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2635):**

  ```lm2
  tensor\utensil\ut_relu_backward(input_grad_out input_fwd_input)
  ```

  **Реализация в заголовке:** [utensil.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1390) · [Адаптер LMX: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2614)

  Источник: [utensil.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1390) · [Адаптер LMX: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2614)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_971eb252d9239dbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1390 (utensil: ut_relu_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1390) · [Адаптер LMX: tensor.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2614)

- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1447)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1447):**

  ```lm2
  tensor\utensil\ut_sgd_alloc(input_params input_n input_lr input_mom)
  ```

  **Реализация в заголовке:** [utensil.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2826) · [Адаптер LMX: tensor.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1432)

  Источник: [utensil.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2826) · [Адаптер LMX: tensor.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1432)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_5512d57b6417827d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2826 (utensil: ut_sgd_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2826) · [Адаптер LMX: tensor.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1432)

- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2468)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2468):**

  ```lm2
  tensor\utensil\ut_sgd_free(input_o)
  ```

  <a id="worked-capi_3272f0466d3f1099"></a>
  **Пример на LMX · `ut_sgd_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      tensor\utensil\ut_sgd_free(o)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ut_sgd_free`.

  **Реализация в заголовке:** [utensil.h:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2869) · [Адаптер LMX: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2459)

  Источник: [utensil.h:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2869) · [Адаптер LMX: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2459)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_3272f0466d3f1099).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2869 (utensil: ut_sgd_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2869) · [Адаптер LMX: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2459)

- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1898)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1898):**

  ```lm2
  tensor\utensil\ut_sgd_step(input_o input_clip)
  ```

  **Реализация в заголовке:** [utensil.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2849) · [Адаптер LMX: tensor.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1887)

  Источник: [utensil.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2849) · [Адаптер LMX: tensor.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1887)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c74cadd544333d6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2849 (utensil: ut_sgd_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2849) · [Адаптер LMX: tensor.lm2:1887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1887)

- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2478)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2478):**

  ```lm2
  tensor\utensil\ut_sgd_zero(input_o)
  ```

  **Реализация в заголовке:** [utensil.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2844) · [Адаптер LMX: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2459)

  Источник: [utensil.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2844) · [Адаптер LMX: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2459)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_c623ee54b426341b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:2844 (utensil: ut_sgd_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2844) · [Адаптер LMX: tensor.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2459)

<a id="example-capi_39f1c95ba963d9cb"></a>
### Пример на LMX · `ut_mse`

В тензоре прогноза лежат 1 и 3, в целевом тензоре — 1 и 1. Оценим средний квадрат ошибки. Градиент не нужен, передадим для него пустой указатель.

```lm2
MeanSquareLoss:
    @tensor\utensil\ut_tensor: prediction
    @tensor\utensil\ut_tensor: target
    @tensor\utensil\ut_tensor: gradient
    return: float
    run:
        return: tensor\utensil\ut_mse(prediction target gradient)
```

Квадраты разностей равны 0 и 4. Их среднее равно 2.

[`ut_mse`](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_39f1c95ba963d9cb) · [Исходные данные](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L59) · [Проверка вызова](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L74)

**Практические примеры**

- [Произведение матриц Utensil](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#scenario-more_science_utensil_matrix_product)

<a id="purpose-utilities"></a>
## Генерация случайных значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ndim`, `dim` | Число осей и массив размеров создаваемого тензора. |
| `mean`, `stddev` | Среднее и стандартное отклонение нормального распределения. |
| `dev` | Устройство хранения результата. |

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1247)

  **Условия сборки**

  - Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
  - Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

  **Форма вызова [`ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1247):**

  ```lm2
  tensor\utensil\ut_randn(input_ndim input_dim input_mean input_stddev input_dev)
  ```

  <a id="worked-capi_b6beaacb0d6c64bb"></a>
  **Пример на LMX · `ut_randn`**

  Сохраним адрес, возвращённый `ut_randn`, и проверим его перед обращением к данным.

  ```lm2
  @tensor\utensil\ut_tensor: address := tensor\utensil\ut_randn(ndim dim mean stddev dev)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [utensil.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1007) · [Адаптер LMX: tensor.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1230)

  Источник: [utensil.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1007) · [Адаптер LMX: tensor.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1230)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.ru.md#method-capi_b6beaacb0d6c64bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: utensil.h:1007 (utensil: ut_randn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1007) · [Адаптер LMX: tensor.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1230)

[Все группы операторов](../operators.ru.md)
