# Вычисления нейронных сетей

Вычисления нейронных сетей — библиотека NNabla C Runtime.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `ml.nnabla`.

Для выполнения сети подготовьте контекст, входные тензоры и память, затем запускайте вычисление и читайте выходы. Отдельные операции используют контексты функций; формат сериализованной сети и параметры тензоров описываются отдельно.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| NNabla C Runtime | [Справка](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L1943) | Исполнение сетей NNabla с явными тензорами и контекстами функций. |

## Содержание

- [Тензоры, память и сериализация](#purpose-storage)
- [Формы и перестановки осей](#purpose-shape)
- [Поэлементные и матричные вычисления](#purpose-arithmetic)
- [Активации](#purpose-activation)
- [Свёртки и pooling](#purpose-convolution)
- [Построение и выполнение модели](#purpose-model)
- [Параметры и служебные операции](#purpose-utilities)

<a id="purpose-storage"></a>
## Тензоры, память и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память. |
| `data`, `size` | Буфер сериализованной сети и его размер в байтах для чтения/проверки NNB. |
| `context` | Контекст выполнения, который связывается с прочитанной сетью NNB. |

- [`ml.nnabla\allocate_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2347)

  Выделить локальный context Flip

  **Форма вызова [`allocate_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2347):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_flip_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перевернуть

  </details>

  **Реализация C:** [flip.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-38)

  Источник: [flip.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-37) · [functions.h:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2714) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_36991db850eabe56).

  <a id="reading-method-capi_36991db850eabe56"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2353)

  @}

  **Форма вызова [`allocate_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2353):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_identity_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  идентичность

  </details>

  **Реализация C:** [identity.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-35)

  Источник: [identity.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-34) · [functions.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2254) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_392539d46c2ad35a).

  <a id="reading-method-capi_392539d46c2ad35a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2371)

  @}

  **Форма вызова [`allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2371):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_matrix_diag_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MatrixDiag

  </details>

  **Реализация C:** [matrix_diag.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-36)

  Источник: [matrix_diag.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-35) · [functions.h:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2811) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_acefa5d7f14cdfc5).

  <a id="reading-method-capi_acefa5d7f14cdfc5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2377)

  @}

  **Форма вызова [`allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2377):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_matrix_diag_part_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MatrixDiag

  </details>

  **Реализация C:** [matrix_diag_part.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-36)

  Источник: [matrix_diag_part.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-35) · [functions.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2824) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_52265642c0302fbe).

  <a id="reading-method-capi_52265642c0302fbe"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2497)

  Выделить локальный context Shift

  **Форма вызова [`allocate_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2497):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_shift_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сдвиг

  </details>

  **Реализация C:** [shift.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-45)

  Источник: [shift.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-44) · [functions.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2741) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_65b0fe3483d46ad5).

  <a id="reading-method-capi_65b0fe3483d46ad5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3091)

  Локальный context Free Flip

  **Форма вызова [`free_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3091):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_flip_local_context(input_f)
  ```

  <a id="worked-capi_b4aaf2256969bab9"></a>
  **Пример на LMX · `free_flip_local_context`**

  Вызовем `free_flip_local_context` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\free_flip_local_context(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [flip.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-72)

  Источник: [functions.h:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2717) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2718) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b4aaf2256969bab9).

  <a id="reading-method-capi_b4aaf2256969bab9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3097)

  Локальный context Free Identity

  **Форма вызова [`free_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3097):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_identity_local_context(input_f)
  ```

  **Реализация C:** [identity.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-70)

  Источник: [functions.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2262) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2263) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_60ed00a04facc59f).

  <a id="reading-method-capi_60ed00a04facc59f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3115)

  Бесплатный локальный context MatrixDiag

  **Форма вызова [`free_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3115):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_matrix_diag_local_context(input_f)
  ```

  **Реализация C:** [matrix_diag.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-77)

  Источник: [functions.h:2819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2819) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2820) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_8b337257f9077ac3).

  <a id="reading-method-capi_8b337257f9077ac3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3121)

  Бесплатный локальный context MatrixDiagPart

  **Форма вызова [`free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3121):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_matrix_diag_part_local_context(input_f)
  ```

  **Реализация C:** [matrix_diag_part.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-77)

  Источник: [functions.h:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2832) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2833) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ce4854e8aef1266e).

  <a id="reading-method-capi_ce4854e8aef1266e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3241)

  Местный context Free Shift

  **Форма вызова [`free_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3241):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_shift_local_context(input_f)
  ```

  **Реализация C:** [shift.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-102)

  Источник: [functions.h:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2744) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2745) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_2c523d04c5c03512).

  <a id="reading-method-capi_2c523d04c5c03512"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/ml.lm2#L2026)

  **Форма вызова [`lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/ml.lm2#L2026):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\lmx_nnabla_initialize_nnb(input_context input_data input_size)
  ```

  **Реализация C:** [nnb_checked.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=ru#line-126)

  Источник: [lmx_nnabla_nnb.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Finclude%2Flmx_nnabla_nnb.h&lang=ru#line-27) · [LMX adapter: ml.lm2:2016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2016)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_8c3c01553218f5c2).

  <a id="reading-method-capi_8c3c01553218f5c2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\free_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3259)

  Локальный context Free Slice

  **Форма вызова [`free_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3259):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_slice_local_context(input_f)
  ```

  **Реализация C:** [slice.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-94)

  Источник: [functions.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2574) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2575) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_2d48eaa9a8a26d7b).

  <a id="reading-method-capi_2d48eaa9a8a26d7b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2515)

  Выделить локальный context Slice

  **Форма вызова [`allocate_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2515):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_slice_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Срез

  </details>

  **Реализация C:** [slice.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-39)

  Источник: [slice.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-38) · [functions.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2571) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6ed5d0d6d85158e6).

  <a id="reading-method-capi_6ed5d0d6d85158e6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2293)

  Выделить объединение локального context

  **Форма вызова [`allocate_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2293):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_concatenate_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Объединить

  </details>

  **Реализация C:** [concatenate.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-39)

  Источник: [concatenate.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-38) · [functions.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2512) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_93d71af56bc1c8e4).

  <a id="reading-method-capi_93d71af56bc1c8e4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2431)

  Выделить локальный context Pad

  **Форма вызова [`allocate_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2431):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_pad_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подушка

  </details>

  **Реализация C:** [pad.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-40)

  Источник: [pad.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-39) · [functions.h:2600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2600) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_5494789656642022).

  <a id="reading-method-capi_5494789656642022"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2479)

  Выделить локальный context Reshape

  **Форма вызова [`allocate_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2479):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_reshape_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Изменить форму

  </details>

  **Реализация C:** [reshape.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-38)

  Источник: [reshape.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-37) · [functions.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2783) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_7a936bd22f3e9ffe).

  <a id="reading-method-capi_7a936bd22f3e9ffe"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2527)

  Выделить локальный context разделения

  **Форма вызова [`allocate_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2527):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_split_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сплит

  </details>

  **Реализация C:** [split.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-40)

  Источник: [split.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-39) · [functions.h:2531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2531) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_8d512ac152f0adff).

  <a id="reading-method-capi_8d512ac152f0adff"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2533)

  Выделить локальный context stack

  **Форма вызова [`allocate_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2533):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_stack_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  stack

  </details>

  **Реализация C:** [stack.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-39)

  Источник: [stack.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-38) · [functions.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2550) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_161513a1a42f5ec1).

  <a id="reading-method-capi_161513a1a42f5ec1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2569)

  Выделить Транспонировать локальный context

  **Форма вызова [`allocate_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2569):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_transpose_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Транспонировать

  </details>

  **Реализация C:** [transpose.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-41)

  Источник: [transpose.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-40) · [functions.h:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2619) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_840f13c0dc093370).

  <a id="reading-method-capi_840f13c0dc093370"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_concatenate`](../../docs/core_catalog/bindings/ml.lm2#L2665)

  Объединение руководителей

  **Форма вызова [`exec_concatenate`](../../docs/core_catalog/bindings/ml.lm2#L2665):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_concatenate(input_f)
  ```

  **Реализация C:** [concatenate.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-96)

  Источник: [functions.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2518) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2519) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_7cc570286eb08c33).

  <a id="reading-method-capi_7cc570286eb08c33"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_reshape`](../../docs/core_catalog/bindings/ml.lm2#L2851)

  Исполнительное изменение формы

  **Форма вызова [`exec_reshape`](../../docs/core_catalog/bindings/ml.lm2#L2851):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_reshape(input_f)
  ```

  **Реализация C:** [reshape.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-89)

  Источник: [functions.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2789) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2790) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_8c37f9962ab6d4f4).

  <a id="reading-method-capi_8c37f9962ab6d4f4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_slice`](../../docs/core_catalog/bindings/ml.lm2#L2887)

  Исполнительный срез

  **Форма вызова [`exec_slice`](../../docs/core_catalog/bindings/ml.lm2#L2887):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_slice(input_f)
  ```

  <a id="worked-capi_8b99bffc782babe6"></a>
  **Пример на LMX · `exec_slice`**

  Вызовем `exec_slice` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_slice(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [slice.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-106)

  Источник: [functions.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2577) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2578) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_8b99bffc782babe6).

  <a id="reading-method-capi_8b99bffc782babe6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_split`](../../docs/core_catalog/bindings/ml.lm2#L2899)

  Исполнительный Сплит

  **Форма вызова [`exec_split`](../../docs/core_catalog/bindings/ml.lm2#L2899):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_split(input_f)
  ```

  **Реализация C:** [split.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-81)

  Источник: [functions.h:2537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2537) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2538) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_24f46ad650854baa).

  <a id="reading-method-capi_24f46ad650854baa"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_stack`](../../docs/core_catalog/bindings/ml.lm2#L2905)

  Исполнительный stack

  **Форма вызова [`exec_stack`](../../docs/core_catalog/bindings/ml.lm2#L2905):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_stack(input_f)
  ```

  **Реализация C:** [stack.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-78)

  Источник: [functions.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2556) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2557) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_a684a1779518f0ae).

  <a id="reading-method-capi_a684a1779518f0ae"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_transpose`](../../docs/core_catalog/bindings/ml.lm2#L2941)

  Исполнительное транспонирование

  **Форма вызова [`exec_transpose`](../../docs/core_catalog/bindings/ml.lm2#L2941):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_transpose(input_f)
  ```

  **Реализация C:** [transpose.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-105)

  Источник: [functions.h:2625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2625) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2626) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_0af84a6406c702bd).

  <a id="reading-method-capi_0af84a6406c702bd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3037)

  Свободное объединение локального context

  **Форма вызова [`free_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3037):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_concatenate_local_context(input_f)
  ```

  **Реализация C:** [concatenate.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-83)

  Источник: [functions.h:2515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2515) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2516) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_540975d1520f0e66).

  <a id="reading-method-capi_540975d1520f0e66"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3175)

  Локальный context Free Pad

  **Форма вызова [`free_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3175):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_pad_local_context(input_f)
  ```

  **Реализация C:** [pad.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-90)

  Источник: [functions.h:2603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2603) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2604) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_94f3c3a568f8127f).

  <a id="reading-method-capi_94f3c3a568f8127f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3223)

  Бесплатное изменение локального context

  **Форма вызова [`free_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3223):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_reshape_local_context(input_f)
  ```

  **Реализация C:** [reshape.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-83)

  Источник: [functions.h:2786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2786) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2787) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_a23c07afc8727176).

  <a id="reading-method-capi_a23c07afc8727176"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3271)

  Свободный локальный context Сплита

  **Форма вызова [`free_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3271):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_split_local_context(input_f)
  ```

  **Реализация C:** [split.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-73)

  Источник: [functions.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2534) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2535) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_894a4b745a7b23c4).

  <a id="reading-method-capi_894a4b745a7b23c4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3277)

  Локальный context бесплатного stack

  **Форма вызова [`free_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3277):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_stack_local_context(input_f)
  ```

  **Реализация C:** [stack.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-70)

  Источник: [functions.h:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2553) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2554) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b8f18d0f0f8e3606).

  <a id="reading-method-capi_b8f18d0f0f8e3606"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3313)

  Свободное транспонирование локального context

  **Форма вызова [`free_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3313):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_transpose_local_context(input_f)
  ```

  **Реализация C:** [transpose.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-92)

  Источник: [functions.h:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2622) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2623) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_748c575bd0a6336b).

  <a id="reading-method-capi_748c575bd0a6336b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.


<a id="family-nn-pointwise"></a>
### Поэлементные операции

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2209)

  @}

  **Форма вызова [`allocate_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2209):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_abs_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пресс

  </details>

  **Реализация C:** [abs.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-39)

  Источник: [abs.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-38) · [functions.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2215) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_5053ff09decb8782).

  <a id="reading-method-capi_5053ff09decb8782"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2215)

  Выделить локальный context Add2

  **Форма вызова [`allocate_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2215):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_add2_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Add2

  </details>

  **Реализация C:** [add2.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-28)

  Источник: [add2.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-27) · [functions.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1414) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_9ec1a82c1083b50d).

  <a id="reading-method-capi_9ec1a82c1083b50d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2221)

  Выделить локальный context AddScalar

  **Форма вызова [`allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2221):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_add_scalar_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  AddScalar

  </details>

  **Реализация C:** [add_scalar.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-29)

  Источник: [add_scalar.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-28) · [functions.h:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1555) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_3d0e2bc3ff24ae3e).

  <a id="reading-method-capi_3d0e2bc3ff24ae3e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2323)

  Выделить локальный context Div2

  **Форма вызова [`allocate_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2323):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_div2_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Div2

  </details>

  **Реализация C:** [div2.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-28)

  Источник: [div2.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-27) · [functions.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1516) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_dd05833c327893a0).

  <a id="reading-method-capi_dd05833c327893a0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2341)

  @}

  **Форма вызова [`allocate_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2341):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_exp_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Опыт

  </details>

  **Реализация C:** [exp.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-38)

  Источник: [exp.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-37) · [functions.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2228) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_435073533d505420).

  <a id="reading-method-capi_435073533d505420"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2365)

  @}

  **Форма вызова [`allocate_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2365):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_log_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Журнал

  </details>

  **Реализация C:** [log.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-37)

  Источник: [log.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-36) · [functions.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2241) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_fc0494b0ecfa5eb2).

  <a id="reading-method-capi_fc0494b0ecfa5eb2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2389)

  @}

  **Форма вызова [`allocate_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2389):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_maximum2_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Maximum2

  </details>

  **Реализация C:** [maximum2.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-26)

  Источник: [maximum2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-25) · [functions.h:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1698) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_8b02b6363d60098f).

  <a id="reading-method-capi_8b02b6363d60098f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2395)

  Выделить локальный context MaximumScalar

  **Форма вызова [`allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2395):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_maximum_scalar_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MaximumScalar

  </details>

  **Реализация C:** [maximum_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-26)

  Источник: [maximum_scalar.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-25) · [functions.h:1741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1741) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_5518bb03eb4b9013).

  <a id="reading-method-capi_5518bb03eb4b9013"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2407)

  @}

  **Форма вызова [`allocate_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2407):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_minimum2_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Minimum2

  </details>

  **Реализация C:** [minimum2.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-26)

  Источник: [minimum2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-25) · [functions.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1685) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_09ed25762606e064).

  <a id="reading-method-capi_09ed25762606e064"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2413)

  Выделить локальный context MinimumScalar

  **Форма вызова [`allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2413):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_minimum_scalar_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MinimumScalar

  </details>

  **Реализация C:** [minimum_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-26)

  Источник: [minimum_scalar.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-25) · [functions.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1722) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d6f7942b84dfb584).

  <a id="reading-method-capi_d6f7942b84dfb584"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2419)

  Выделить локальный context Mul2

  **Форма вызова [`allocate_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2419):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_mul2_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Mul2

  </details>

  **Реализация C:** [mul2.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-29)

  Источник: [mul2.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-28) · [functions.h:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1484) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_a07566dda4c12aa2).

  <a id="reading-method-capi_a07566dda4c12aa2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2425)

  Выделить локальный context MulScalar

  **Форма вызова [`allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2425):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_mul_scalar_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MulScalar

  </details>

  **Реализация C:** [mul_scalar.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-28)

  Источник: [mul_scalar.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-27) · [functions.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1575) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_123240844b994c0c).

  <a id="reading-method-capi_123240844b994c0c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2437)

  Выделить локальный context Pow2

  **Форма вызова [`allocate_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2437):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_pow2_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Pow2

  </details>

  **Реализация C:** [pow2.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-26)

  Источник: [pow2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-25) · [functions.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1535) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1023a08d5cc1ee44).

  <a id="reading-method-capi_1023a08d5cc1ee44"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2443)

  Выделить локальный context PowScalar

  **Форма вызова [`allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2443):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_pow_scalar_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PowScalar

  </details>

  **Реализация C:** [pow_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-26)

  Источник: [pow_scalar.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-25) · [functions.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1595) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_3198bc7f2fe9668a).

  <a id="reading-method-capi_3198bc7f2fe9668a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2455)

  Выделить локальный context RDivScalar

  **Форма вызова [`allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2455):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_r_div_scalar_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RDivScalar

  </details>

  **Реализация C:** [r_div_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-26)

  Источник: [r_div_scalar.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-25) · [functions.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1633) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d98103235d3fe925).

  <a id="reading-method-capi_d98103235d3fe925"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2461)

  Выделить локальный context RPowScalar

  **Форма вызова [`allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2461):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_r_pow_scalar_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RPowScalar

  </details>

  **Реализация C:** [r_pow_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-26)

  Источник: [r_pow_scalar.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-25) · [functions.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1652) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_00f287e4c6a37d88).

  <a id="reading-method-capi_00f287e4c6a37d88"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2467)

  Выделить локальный context RSubScalar

  **Форма вызова [`allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2467):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_r_sub_scalar_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RSubScalar

  </details>

  **Реализация C:** [r_sub_scalar.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-26)

  Источник: [r_sub_scalar.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-25) · [functions.h:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1614) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_f6199dd4e96cd374).

  <a id="reading-method-capi_f6199dd4e96cd374"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2485)

  @}

  **Форма вызова [`allocate_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2485):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_round_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Круглый

  </details>

  **Реализация C:** [round.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-37)

  Источник: [round.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-36) · [functions.h:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2287) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d0aaf1cdda55847f).

  <a id="reading-method-capi_d0aaf1cdda55847f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2509)

  Выделить локальный context Sign

  **Форма вызова [`allocate_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2509):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_sign_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Знак

  </details>

  **Реализация C:** [sign.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-26)

  Источник: [sign.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-25) · [functions.h:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1677) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b54a518fb8afdbd1).

  <a id="reading-method-capi_b54a518fb8afdbd1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2539)

  Выделить локальный context Sub2

  **Форма вызова [`allocate_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2539):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_sub2_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Sub2

  </details>

  **Реализация C:** [sub2.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-29)

  Источник: [sub2.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-28) · [functions.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1465) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_99b20dbb724da28a).

  <a id="reading-method-capi_99b20dbb724da28a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_abs`](../../docs/core_catalog/bindings/ml.lm2#L2581)

  Исполнительный пресс

  **Форма вызова [`exec_abs`](../../docs/core_catalog/bindings/ml.lm2#L2581):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_abs(input_f)
  ```

  <a id="worked-capi_7086e769364ea4bd"></a>
  **Пример на LMX · `exec_abs`**

  Вызовем `exec_abs` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_abs(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [abs.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-82)

  Источник: [functions.h:2226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2226) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2227) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_7086e769364ea4bd).

  <a id="reading-method-capi_7086e769364ea4bd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_add2`](../../docs/core_catalog/bindings/ml.lm2#L2587)

  Руководитель Add2

  **Форма вызова [`exec_add2`](../../docs/core_catalog/bindings/ml.lm2#L2587):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_add2(input_f)
  ```

  **Реализация C:** [add2.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-80)

  Источник: [functions.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1420) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1421) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_282e273706882684).

  <a id="reading-method-capi_282e273706882684"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_add_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2593)

  Выполнить AddScalar.

  **Форма вызова [`exec_add_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2593):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_add_scalar(input_f)
  ```

  **Реализация C:** [add_scalar.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-69)

  Источник: [functions.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1561) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1562) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1def07b87fadd859).

  <a id="reading-method-capi_1def07b87fadd859"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_div2`](../../docs/core_catalog/bindings/ml.lm2#L2695)

  Выполнить Div2.

  **Форма вызова [`exec_div2`](../../docs/core_catalog/bindings/ml.lm2#L2695):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_div2(input_f)
  ```

  **Реализация C:** [div2.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-78)

  Источник: [functions.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1522) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1523) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_449b35d5af6a5bfa).

  <a id="reading-method-capi_449b35d5af6a5bfa"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_exp`](../../docs/core_catalog/bindings/ml.lm2#L2713)

  Опыт руководителя

  **Форма вызова [`exec_exp`](../../docs/core_catalog/bindings/ml.lm2#L2713):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_exp(input_f)
  ```

  **Реализация C:** [exp.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-81)

  Источник: [functions.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2239) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2240) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ced020ad915caba8).

  <a id="reading-method-capi_ced020ad915caba8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_log`](../../docs/core_catalog/bindings/ml.lm2#L2737)

  Журнал руководителей

  **Форма вызова [`exec_log`](../../docs/core_catalog/bindings/ml.lm2#L2737):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_log(input_f)
  ```

  **Реализация C:** [log.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-80)

  Источник: [functions.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2252) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2253) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_23fbc208d4c2274d).

  <a id="reading-method-capi_23fbc208d4c2274d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_maximum2`](../../docs/core_catalog/bindings/ml.lm2#L2761)

  Выполнить Maximum2.

  **Форма вызова [`exec_maximum2`](../../docs/core_catalog/bindings/ml.lm2#L2761):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_maximum2(input_f)
  ```

  **Реализация C:** [maximum2.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-58)

  Источник: [functions.h:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1709) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1710) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_83ed4eaf01ca6c88).

  <a id="reading-method-capi_83ed4eaf01ca6c88"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_maximum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2767)

  Выполнить MaximumScalar

  **Форма вызова [`exec_maximum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2767):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_maximum_scalar(input_f)
  ```

  **Реализация C:** [maximum_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-56)

  Источник: [functions.h:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1747) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1748) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_734d8e4cf305d6a9).

  <a id="reading-method-capi_734d8e4cf305d6a9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_minimum2`](../../docs/core_catalog/bindings/ml.lm2#L2779)

  Выполнить Minimum2.

  **Форма вызова [`exec_minimum2`](../../docs/core_catalog/bindings/ml.lm2#L2779):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_minimum2(input_f)
  ```

  **Реализация C:** [minimum2.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-58)

  Источник: [functions.h:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1696) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1697) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_9bd220bceeb570ba).

  <a id="reading-method-capi_9bd220bceeb570ba"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_minimum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2785)

  Выполнить MinimumScalar.

  **Форма вызова [`exec_minimum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2785):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_minimum_scalar(input_f)
  ```

  **Реализация C:** [minimum_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-56)

  Источник: [functions.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1728) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1729) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_eb5e6aa8b44ec3c5).

  <a id="reading-method-capi_eb5e6aa8b44ec3c5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_mul2`](../../docs/core_catalog/bindings/ml.lm2#L2791)

  Выполнить Mul2.

  **Форма вызова [`exec_mul2`](../../docs/core_catalog/bindings/ml.lm2#L2791):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_mul2(input_f)
  ```

  **Реализация C:** [mul2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-79)

  Источник: [functions.h:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1490) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1491) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1d897cd503289f85).

  <a id="reading-method-capi_1d897cd503289f85"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_mul_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2797)

  Исполнительный директор MulScalar

  **Форма вызова [`exec_mul_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2797):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_mul_scalar(input_f)
  ```

  **Реализация C:** [mul_scalar.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-74)

  Источник: [functions.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1581) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1582) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_bdc2e9efd03a3ebf).

  <a id="reading-method-capi_bdc2e9efd03a3ebf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_pow2`](../../docs/core_catalog/bindings/ml.lm2#L2809)

  Исполнительный Pow2

  **Форма вызова [`exec_pow2`](../../docs/core_catalog/bindings/ml.lm2#L2809):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_pow2(input_f)
  ```

  **Реализация C:** [pow2.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-58)

  Источник: [functions.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1541) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1542) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_698f22ad4c64d7a4).

  <a id="reading-method-capi_698f22ad4c64d7a4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2815)

  Исполнительный PowScalar

  **Форма вызова [`exec_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2815):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_pow_scalar(input_f)
  ```

  **Реализация C:** [pow_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-56)

  Источник: [functions.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1601) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1602) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_9f37e5d84d429d91).

  <a id="reading-method-capi_9f37e5d84d429d91"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_r_div_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2827)

  Исполнительный RDivScalar

  **Форма вызова [`exec_r_div_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2827):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_r_div_scalar(input_f)
  ```

  **Реализация C:** [r_div_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-56)

  Источник: [functions.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1639) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1640) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_63a0453383b93ed3).

  <a id="reading-method-capi_63a0453383b93ed3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_r_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2833)

  Исполнительный RPowScalar

  **Форма вызова [`exec_r_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2833):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_r_pow_scalar(input_f)
  ```

  **Реализация C:** [r_pow_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-56)

  Источник: [functions.h:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1658) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1659) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6f7712bdf7003dea).

  <a id="reading-method-capi_6f7712bdf7003dea"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_r_sub_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2839)

  Исполнительный RSubScalar

  **Форма вызова [`exec_r_sub_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2839):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_r_sub_scalar(input_f)
  ```

  **Реализация C:** [r_sub_scalar.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-56)

  Источник: [functions.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1620) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1621) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_f4ec30306c760845).

  <a id="reading-method-capi_f4ec30306c760845"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_round`](../../docs/core_catalog/bindings/ml.lm2#L2857)

  Исполнительный раунд

  **Форма вызова [`exec_round`](../../docs/core_catalog/bindings/ml.lm2#L2857):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_round(input_f)
  ```

  **Реализация C:** [round.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-80)

  Источник: [functions.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2298) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2299) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_cddc7b815cbc124f).

  <a id="reading-method-capi_cddc7b815cbc124f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_sign`](../../docs/core_catalog/bindings/ml.lm2#L2881)

  Знак руководителя

  **Форма вызова [`exec_sign`](../../docs/core_catalog/bindings/ml.lm2#L2881):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_sign(input_f)
  ```

  **Реализация C:** [sign.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-45)

  Источник: [functions.h:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1683) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1684) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6c991cfae0edf4e1).

  <a id="reading-method-capi_6c991cfae0edf4e1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_sub2`](../../docs/core_catalog/bindings/ml.lm2#L2911)

  Выполнить Sub2

  **Форма вызова [`exec_sub2`](../../docs/core_catalog/bindings/ml.lm2#L2911):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_sub2(input_f)
  ```

  **Реализация C:** [sub2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-79)

  Источник: [functions.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1471) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1472) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_9feffe6a98ea6562).

  <a id="reading-method-capi_9feffe6a98ea6562"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2953)

  Свободный пресс в местном context

  **Форма вызова [`free_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2953):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_abs_local_context(input_f)
  ```

  **Реализация C:** [abs.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-77)

  Источник: [functions.h:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2223) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2224) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_be7be342afc396bc).

  <a id="reading-method-capi_be7be342afc396bc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2959)

  Бесплатный локальный context Add2

  **Форма вызова [`free_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2959):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_add2_local_context(input_f)
  ```

  **Реализация C:** [add2.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-75)

  Источник: [functions.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1417) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1418) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ba21cadd59e5b13f).

  <a id="reading-method-capi_ba21cadd59e5b13f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2965)

  Бесплатный локальный context AddScalar

  **Форма вызова [`free_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2965):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_add_scalar_local_context(input_f)
  ```

  **Реализация C:** [add_scalar.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-64)

  Источник: [functions.h:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1558) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1559) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_87fc70b9849dbe57).

  <a id="reading-method-capi_87fc70b9849dbe57"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3067)

  Бесплатный локальный context Div2

  **Форма вызова [`free_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3067):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_div2_local_context(input_f)
  ```

  **Реализация C:** [div2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-73)

  Источник: [functions.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1519) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1520) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_5623847fdf52f4e7).

  <a id="reading-method-capi_5623847fdf52f4e7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3085)

  Местный context свободного опыта

  **Форма вызова [`free_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3085):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_exp_local_context(input_f)
  ```

  **Реализация C:** [exp.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-76)

  Источник: [functions.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2236) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2237) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d7291963c5aba664).

  <a id="reading-method-capi_d7291963c5aba664"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3109)

  Локальный context свободного журнала

  **Форма вызова [`free_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3109):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_log_local_context(input_f)
  ```

  **Реализация C:** [log.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-75)

  Источник: [functions.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2249) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2250) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1a15935e408397e4).

  <a id="reading-method-capi_1a15935e408397e4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3133)

  Бесплатный локальный context Maximum2

  **Форма вызова [`free_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3133):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_maximum2_local_context(input_f)
  ```

  **Реализация C:** [maximum2.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-53)

  Источник: [functions.h:1706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1706) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1707) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_cf18be5fa3d7e2b9).

  <a id="reading-method-capi_cf18be5fa3d7e2b9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3139)

  Свободный локальный context MaximumScalar

  **Форма вызова [`free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3139):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_maximum_scalar_local_context(input_f)
  ```

  **Реализация C:** [maximum_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-51)

  Источник: [functions.h:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1744) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1745) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_be41390369c3d5c2).

  <a id="reading-method-capi_be41390369c3d5c2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3151)

  Освободить local context Minimum2.

  **Форма вызова [`free_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3151):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_minimum2_local_context(input_f)
  ```

  **Реализация C:** [minimum2.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-53)

  Источник: [functions.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1693) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1694) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1237832555f3b29c).

  <a id="reading-method-capi_1237832555f3b29c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3157)

  Освободить локальный context MinimumScalar.

  **Форма вызова [`free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3157):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_minimum_scalar_local_context(input_f)
  ```

  **Реализация C:** [minimum_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-51)

  Источник: [functions.h:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1725) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1726) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_839e38b1f7bf17a5).

  <a id="reading-method-capi_839e38b1f7bf17a5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3163)

  Бесплатный локальный context Mul2

  **Форма вызова [`free_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3163):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_mul2_local_context(input_f)
  ```

  **Реализация C:** [mul2.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-74)

  Источник: [functions.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1487) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1488) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_dd356a151a973a06).

  <a id="reading-method-capi_dd356a151a973a06"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3169)

  Свободный локальный context MulScalar

  **Форма вызова [`free_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3169):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_mul_scalar_local_context(input_f)
  ```

  **Реализация C:** [mul_scalar.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-69)

  Источник: [functions.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1578) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1579) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_880b35d49d99e501).

  <a id="reading-method-capi_880b35d49d99e501"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3181)

  Бесплатный локальный context Pow2

  **Форма вызова [`free_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3181):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_pow2_local_context(input_f)
  ```

  **Реализация C:** [pow2.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-53)

  Источник: [functions.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1538) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1539) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_319ff3bef1fe7167).

  <a id="reading-method-capi_319ff3bef1fe7167"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3187)

  Бесплатный локальный context PowScalar

  **Форма вызова [`free_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3187):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_pow_scalar_local_context(input_f)
  ```

  **Реализация C:** [pow_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-51)

  Источник: [functions.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1598) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1599) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b216e78234a5273e).

  <a id="reading-method-capi_b216e78234a5273e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3199)

  Бесплатный локальный context RDivScalar

  **Форма вызова [`free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3199):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_r_div_scalar_local_context(input_f)
  ```

  **Реализация C:** [r_div_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-51)

  Источник: [functions.h:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1636) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1637) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_50a3385bcb5319c5).

  <a id="reading-method-capi_50a3385bcb5319c5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3205)

  Бесплатный локальный context RPowScalar

  **Форма вызова [`free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3205):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_r_pow_scalar_local_context(input_f)
  ```

  **Реализация C:** [r_pow_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-51)

  Источник: [functions.h:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1655) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1656) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_a859cc9c441bafff).

  <a id="reading-method-capi_a859cc9c441bafff"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3211)

  Свободный локальный context RSubScalar

  **Форма вызова [`free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3211):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_r_sub_scalar_local_context(input_f)
  ```

  **Реализация C:** [r_sub_scalar.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-51)

  Источник: [functions.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1617) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1618) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_08fad4a89d68eb14).

  <a id="reading-method-capi_08fad4a89d68eb14"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3229)

  Бесплатный раунд в местном context

  **Форма вызова [`free_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3229):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_round_local_context(input_f)
  ```

  **Реализация C:** [round.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-75)

  Источник: [functions.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2295) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2296) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_bc59c96fa6b796dc).

  <a id="reading-method-capi_bc59c96fa6b796dc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3253)

  Бесплатный знак в местном context

  **Форма вызова [`free_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3253):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_sign_local_context(input_f)
  ```

  **Реализация C:** [sign.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-40)

  Источник: [functions.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1680) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1681) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_bda6fc2c0b3374dd).

  <a id="reading-method-capi_bda6fc2c0b3374dd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3283)

  Бесплатный локальный context Sub2

  **Форма вызова [`free_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3283):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_sub2_local_context(input_f)
  ```

  **Реализация C:** [sub2.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-74)

  Источник: [functions.h:1468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1468) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1469) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_e34038c0f71440c6).

  <a id="reading-method-capi_e34038c0f71440c6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-matrix"></a>
### Матричные произведения

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2239)

  Выделить локальный context BatchMatmul

  **Форма вызова [`allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2239):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_batch_matmul_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  BatchMatmul

  </details>

  **Реализация C:** [batch_matmul.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-48)

  Источник: [batch_matmul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-47) · [functions.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2279) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_2e6de29dee3316fc).

  <a id="reading-method-capi_2e6de29dee3316fc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_batch_matmul`](../../docs/core_catalog/bindings/ml.lm2#L2611)

  Exec BatchMatmul

  **Форма вызова [`exec_batch_matmul`](../../docs/core_catalog/bindings/ml.lm2#L2611):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_batch_matmul(input_f)
  ```

  <a id="worked-capi_1af3c3f7fbccb42f"></a>
  **Пример на LMX · `exec_batch_matmul`**

  Вызовем `exec_batch_matmul` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_batch_matmul(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [batch_matmul.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-142)

  Источник: [functions.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2285) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2286) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1af3c3f7fbccb42f).

  <a id="reading-method-capi_1af3c3f7fbccb42f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2983)

  Бесплатный локальный context BatchMatmul

  **Форма вызова [`free_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2983):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_batch_matmul_local_context(input_f)
  ```

  **Реализация C:** [batch_matmul.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-110)

  Источник: [functions.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2282) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2283) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1bfcfd49b8dc2e26).

  <a id="reading-method-capi_1bfcfd49b8dc2e26"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-normalize"></a>
### Нормализация

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2245)

  Выделить локальный context BatchNormalization

  **Форма вызова [`allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2245):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_batch_normalization_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  BatchNormalization

  </details>

  **Реализация C:** [batch_normalization.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-38)

  Источник: [batch_normalization.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-36) · [functions.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-924) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_fa6fb2d6c48d434e).

  <a id="reading-method-capi_fa6fb2d6c48d434e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_batch_normalization`](../../docs/core_catalog/bindings/ml.lm2#L2617)

  Выполнить BatchNormalization.

  **Форма вызова [`exec_batch_normalization`](../../docs/core_catalog/bindings/ml.lm2#L2617):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_batch_normalization(input_f)
  ```

  <a id="worked-capi_1c38ae42c07e6d5a"></a>
  **Пример на LMX · `exec_batch_normalization`**

  Вызовем `exec_batch_normalization` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_batch_normalization(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [batch_normalization.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-191)

  Источник: [functions.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-931) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-932) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1c38ae42c07e6d5a).

  <a id="reading-method-capi_1c38ae42c07e6d5a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2989)

  Локальный context Free BatchNormalization

  **Форма вызова [`free_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2989):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_batch_normalization_local_context(input_f)
  ```

  **Реализация C:** [batch_normalization.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-94)

  Источник: [functions.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-928) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-929) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d4d217e33bee609b).

  <a id="reading-method-capi_d4d217e33bee609b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-context"></a>
### Функции и их контексты

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2401)

  Выделить локальный context MeanSubtraction

  **Форма вызова [`allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2401):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_mean_subtraction_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MeanSubtraction

  </details>

  **Реализация C:** [mean_subtraction.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-28)

  Источник: [mean_subtraction.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-27) · [functions.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1157) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_83381025bcfbee43).

  <a id="reading-method-capi_83381025bcfbee43"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_mean_subtraction`](../../docs/core_catalog/bindings/ml.lm2#L2773)

  Выполнить MeanSubtraction.

  **Форма вызова [`exec_mean_subtraction`](../../docs/core_catalog/bindings/ml.lm2#L2773):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_mean_subtraction(input_f)
  ```

  <a id="worked-capi_b63a70e5b2148838"></a>
  **Пример на LMX · `exec_mean_subtraction`**

  Вызовем `exec_mean_subtraction` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_mean_subtraction(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ctx->update_running_mean опускается, поскольку во время вывода мы больше не обновляем текущее среднее значение.

  </details>

  **Реализация C:** [mean_subtraction.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-62)

  Источник: [mean_subtraction.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-58) · [functions.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1163) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b63a70e5b2148838).

  <a id="reading-method-capi_b63a70e5b2148838"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3145)

  Свободный локальный context MeanSubtraction

  **Форма вызова [`free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3145):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_mean_subtraction_local_context(input_f)
  ```

  **Реализация C:** [mean_subtraction.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-53)

  Источник: [functions.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1160) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1161) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_700199c3db683cfc).

  <a id="reading-method-capi_700199c3db683cfc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-reduce"></a>
### Сведение по осям

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2545)

  Выделить сумму в локальном context

  **Форма вызова [`allocate_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2545):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_sum_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сумма

  </details>

  **Реализация C:** [sum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-37)

  Источник: [sum.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-36) · [functions.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1216) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_bafb130cca2e6e0b).

  <a id="reading-method-capi_bafb130cca2e6e0b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_sum`](../../docs/core_catalog/bindings/ml.lm2#L2917)

  Исполнительная сумма

  **Форма вызова [`exec_sum`](../../docs/core_catalog/bindings/ml.lm2#L2917):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_sum(input_f)
  ```

  <a id="worked-capi_a05a946e247687a2"></a>
  **Пример на LMX · `exec_sum`**

  Вызовем `exec_sum` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_sum(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [sum.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-86)

  Источник: [functions.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1222) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1223) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_a05a946e247687a2).

  <a id="reading-method-capi_a05a946e247687a2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3289)

  Свободная сумма в местном context

  **Форма вызова [`free_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3289):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_sum_local_context(input_f)
  ```

  **Реализация C:** [sum.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-76)

  Источник: [functions.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1219) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1220) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_7ef1d0dfc98b3224).

  <a id="reading-method-capi_7ef1d0dfc98b3224"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.


<a id="family-nn-activation"></a>
### Функции активации

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2263)

  @}

  **Форма вызова [`allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2263):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_binary_sigmoid_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  @}

  /////////////////////////////////////////////////////////////////////////////

  BinarySigmoid

  </details>

  **Реализация C:** [binary_sigmoid.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-36)

  Источник: [binary_sigmoid.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-35) · [functions.h:3922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3922) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_19fb4dcc0e3a0dda).

  <a id="reading-method-capi_19fb4dcc0e3a0dda"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2269)

  @}

  **Форма вызова [`allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2269):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_binary_tanh_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  BinaryTanh

  </details>

  **Реализация C:** [binary_tanh.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-36)

  Источник: [binary_tanh.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-35) · [functions.h:3941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3941) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_c84735183e4303a9).

  <a id="reading-method-capi_c84735183e4303a9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2305)

  Выделить локальный context CReLU

  **Форма вызова [`allocate_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2305):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_crelu_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  CReLU

  </details>

  **Реализация C:** [crelu.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-39)

  Источник: [crelu.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-38) · [functions.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-688) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_776cd883c107ccb1).

  <a id="reading-method-capi_776cd883c107ccb1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2359)

  Выделить локальный context LeakyReLU

  **Форма вызова [`allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2359):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_leaky_relu_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LeakyReLU

  </details>

  **Реализация C:** [leakyrelu.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-28)

  Источник: [leakyrelu.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-27) · [functions.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-592) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_9c57e20451a117c5).

  <a id="reading-method-capi_9c57e20451a117c5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2449)

  Выделить локальный context PReLU

  **Форма вызова [`allocate_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2449):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_prelu_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PRelu

  </details>

  **Реализация C:** [prelu.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-39)

  Источник: [prelu.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-38) · [functions.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-727) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ffb17441094d1876).

  <a id="reading-method-capi_ffb17441094d1876"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2473)

  Выделить локальный context ReLU

  **Форма вызова [`allocate_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2473):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_relu_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Релу

  </details>

  **Реализация C:** [relu.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-41)

  Источник: [relu.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-40) · [functions.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-572) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_59c8d73901f148d4).

  <a id="reading-method-capi_59c8d73901f148d4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2503)

  @}

  **Форма вызова [`allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2503):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_sigmoid_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  @}

  //////////////////////////////////////////////////////////////////////////////////////////////////////////

  сигмовидная

  </details>

  **Реализация C:** [sigmoid.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-38)

  Источник: [sigmoid.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-37) · [functions.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-515) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_c73ba4d6c315c569).

  <a id="reading-method-capi_c73ba4d6c315c569"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2563)

  @}

  **Форма вызова [`allocate_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2563):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_tanh_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Тань

  </details>

  **Реализация C:** [tanh.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-38)

  Источник: [tanh.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-37) · [functions.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-548) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_43c5d4ac7645850c).

  <a id="reading-method-capi_43c5d4ac7645850c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_binary_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L2635)

  Выполнить BinarySigmoid.

  **Форма вызова [`exec_binary_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L2635):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_binary_sigmoid(input_f)
  ```

  **Реализация C:** [binary_sigmoid.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-76)

  Источник: [functions.h:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3939) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3940) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_c87603918a2192b3).

  <a id="reading-method-capi_c87603918a2192b3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_binary_tanh`](../../docs/core_catalog/bindings/ml.lm2#L2641)

  Выполнить BinaryTanh.

  **Форма вызова [`exec_binary_tanh`](../../docs/core_catalog/bindings/ml.lm2#L2641):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_binary_tanh(input_f)
  ```

  **Реализация C:** [binary_tanh.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-76)

  Источник: [functions.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3952) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3953) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_80ac6c33a35b36e1).

  <a id="reading-method-capi_80ac6c33a35b36e1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_crelu`](../../docs/core_catalog/bindings/ml.lm2#L2677)

  Исполнительный директор CReLU

  **Форма вызова [`exec_crelu`](../../docs/core_catalog/bindings/ml.lm2#L2677):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_crelu(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://arxiv.org/pdf/1603.05201.pdf Определение 2.1. Активация CReLU, обозначаемая ρc: R →R2,* определяется следующим образом: ∀x ∈ R, ρc(x) = ([x]+, [−x]+).

  </details>

  **Реализация C:** [crelu.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-94)

  Источник: [crelu.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-89) · [functions.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-694) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_aeb08e320766394f).

  <a id="reading-method-capi_aeb08e320766394f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L2731)

  Исполнительный директор LeakyReLU

  **Форма вызова [`exec_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L2731):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_leaky_relu(input_f)
  ```

  **Реализация C:** [leakyrelu.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-62)

  Источник: [functions.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-598) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-599) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1f267960f1fa1ea8).

  <a id="reading-method-capi_1f267960f1fa1ea8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_prelu`](../../docs/core_catalog/bindings/ml.lm2#L2821)

  Выполнить PReLU

  **Форма вызова [`exec_prelu`](../../docs/core_catalog/bindings/ml.lm2#L2821):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_prelu(input_f)
  ```

  **Реализация C:** [prelu.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-86)

  Источник: [functions.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-733) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-734) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_e270ea391425ce7e).

  <a id="reading-method-capi_e270ea391425ce7e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_relu`](../../docs/core_catalog/bindings/ml.lm2#L2845)

  Выполнить ReLU.

  **Форма вызова [`exec_relu`](../../docs/core_catalog/bindings/ml.lm2#L2845):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_relu(input_f)
  ```

  <a id="worked-capi_042a9c4f38cc5ef9"></a>
  **Пример на LMX · `exec_relu`**

  Вызовем `exec_relu` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_relu(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [relu.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-96)

  Источник: [functions.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-578) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-579) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_042a9c4f38cc5ef9).

  <a id="reading-method-capi_042a9c4f38cc5ef9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

  <a id="scenario-more_science_relu_tensor"></a>
  **Применение ReLU к тензору**

  Создадим вход и выход для четырёх чисел [−2,0,3,−0.5]. Операция ReLU сохраняет положительные значения и заменяет остальные нулём.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/nnabla_c_runtime_nnabla_c_runtime.lm2"

  ReluTensor:
      return: int
      run:
          shape :[1]int [4]
          [4]float:
              values := [-2, 0, 3, -0.5]
              result := [0, 0, 0, 0]
              expected := [0, 0, 3, 0]
          # Tensor descriptors connect the shapes and storage to this operation.
          nnabla_c_runtime_nnabla_c_runtime.Variable: input output
          standard.memset(@input 0 sizeof(input))
          standard.memset(@output 0 sizeof(output))
          input\shape\size := 1
          input\shape\data := @shape[0]
          input\type := nnabla_c_runtime_nnabla_c_runtime.floatData()
          input\data := @values[0]
          output\shape\size := 1
          output\shape\data := @shape[0]
          output\type := nnabla_c_runtime_nnabla_c_runtime.floatData()
          output\data := @result[0]
          [1]@nnabla_c_runtime_nnabla_c_runtime.Variable:
              inputs := [@input]
              outputs := [@output]
          nnabla_c_runtime_nnabla_c_runtime.ReluContext: local
          operation :ml.nnabla\nnabla_c_runtime\rt_function_t
          standard.memset(@local 0 sizeof(local))
          standard.memset(@operation 0 sizeof(operation))
          operation\num_of_inputs := 1
          operation\inputs := @inputs[0]
          operation\num_of_outputs := 1
          operation\outputs := @outputs[0]
          operation\local_context := @local
          standard.assert(ml.nnabla\allocate_relu_local_context(@operation) = nnabla_c_runtime_nnabla_c_runtime.success())
          standard.assert(ml.nnabla\exec_relu(@operation) = nnabla_c_runtime_nnabla_c_runtime.success())
          i :int 0
          while: i < 4
              standard.assert(result[i] = expected[i])
              i := i + 1
          standard.assert(ml.nnabla\free_relu_local_context(@operation) = nnabla_c_runtime_nnabla_c_runtime.success())
          standard.puts("NNabla ReLU = [0, 0, 3, 0]")
          return: 0
  ```

  Получаем [0,0,3,0]. Проверим статусы подготовки, вычисления и освобождения локального контекста; сами буферы принадлежат вызывающей программе.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_relu_tensor.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_relu_tensor.lm3&lang=ru&ref=main#line-1)

- [`ml.nnabla\exec_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L2875)

  Исполнительный сигмовидный

  **Форма вызова [`exec_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L2875):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_sigmoid(input_f)
  ```

  **Реализация C:** [sigmoid.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-83)

  Источник: [functions.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-533) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-534) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6930e6513f04ad28).

  <a id="reading-method-capi_6930e6513f04ad28"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_tanh`](../../docs/core_catalog/bindings/ml.lm2#L2935)

  Исполнительный Тан

  **Форма вызова [`exec_tanh`](../../docs/core_catalog/bindings/ml.lm2#L2935):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_tanh(input_f)
  ```

  **Реализация C:** [tanh.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-77)

  Источник: [functions.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-559) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-560) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_e39505f7d633c434).

  <a id="reading-method-capi_e39505f7d633c434"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3007)

  Бесплатный локальный context BinarySigmoid

  **Форма вызова [`free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3007):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_binary_sigmoid_local_context(input_f)
  ```

  **Реализация C:** [binary_sigmoid.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-71)

  Источник: [functions.h:3936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3936) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3937) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1f2865b968cc3bee).

  <a id="reading-method-capi_1f2865b968cc3bee"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3013)

  Бесплатный локальный context BinaryTanh

  **Форма вызова [`free_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3013):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_binary_tanh_local_context(input_f)
  ```

  **Реализация C:** [binary_tanh.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-71)

  Источник: [functions.h:3949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3949) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3950) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_5ecad27a81a689f9).

  <a id="reading-method-capi_5ecad27a81a689f9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3049)

  Бесплатный локальный context CReLU

  **Форма вызова [`free_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3049):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_crelu_local_context(input_f)
  ```

  **Реализация C:** [crelu.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-80)

  Источник: [functions.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-691) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-692) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_0aea2e13a9fc07a1).

  <a id="reading-method-capi_0aea2e13a9fc07a1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3103)

  Бесплатный локальный context LeakyReLU

  **Форма вызова [`free_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3103):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_leaky_relu_local_context(input_f)
  ```

  **Реализация C:** [leakyrelu.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-57)

  Источник: [functions.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-595) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-596) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_5fdf4b1547ba3f2c).

  <a id="reading-method-capi_5fdf4b1547ba3f2c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3193)

  Бесплатный локальный context PReLU

  **Форма вызова [`free_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3193):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_prelu_local_context(input_f)
  ```

  **Реализация C:** [prelu.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-76)

  Источник: [functions.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-730) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-731) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_af0b10a3866a2e3e).

  <a id="reading-method-capi_af0b10a3866a2e3e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3217)

  Бесплатный локальный context ReLU

  **Форма вызова [`free_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3217):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_relu_local_context(input_f)
  ```

  **Реализация C:** [relu.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-90)

  Источник: [functions.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-575) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-576) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_4bfb250ef919b4d7).

  <a id="reading-method-capi_4bfb250ef919b4d7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3247)

  Свободный локальный context сигмовидной кишки

  **Форма вызова [`free_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3247):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_sigmoid_local_context(input_f)
  ```

  **Реализация C:** [sigmoid.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-78)

  Источник: [functions.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-530) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-531) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d02eb93e3da8ffd8).

  <a id="reading-method-capi_d02eb93e3da8ffd8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3307)

  Свободный местный context Таня

  **Форма вызова [`free_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3307):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_tanh_local_context(input_f)
  ```

  **Реализация C:** [tanh.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-72)

  Источник: [functions.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-556) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-557) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_7da2eec1b6672d88).

  <a id="reading-method-capi_7da2eec1b6672d88"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-context-2"></a>
### Функции и их контексты

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2287)

  Выделить локальный context CELU

  **Форма вызова [`allocate_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2287):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_celu_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  CELU

  </details>

  **Реализация C:** [celu.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-39)

  Источник: [celu.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-38) · [functions.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-708) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_27736f5621e9abb5).

  <a id="reading-method-capi_27736f5621e9abb5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2335)

  Выделить локальный context ELU

  **Форма вызова [`allocate_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2335):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_elu_local_context(input_f)
  ```

  **Реализация C:** [elu.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-26)

  Источник: [functions.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-649) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-650) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6931f941e795126e).

  <a id="reading-method-capi_6931f941e795126e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2491)

  Выделить локальный context SELU

  **Форма вызова [`allocate_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2491):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_selu_local_context(input_f)
  ```

  **Реализация C:** [selu.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-26)

  Источник: [functions.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-669) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-670) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_cf88b6116eb48b2e).

  <a id="reading-method-capi_cf88b6116eb48b2e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2557)

  @}

  **Форма вызова [`allocate_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2557):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_swish_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свиш

  </details>

  **Реализация C:** [swish.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-38)

  Источник: [swish.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-37) · [functions.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-535) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_aaae92efb48a9079).

  <a id="reading-method-capi_aaae92efb48a9079"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_celu`](../../docs/core_catalog/bindings/ml.lm2#L2659)

  Исполнительный CELU

  **Форма вызова [`exec_celu`](../../docs/core_catalog/bindings/ml.lm2#L2659):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_celu(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://arxiv.org/pdf/1603.05201.pdf Определение 2.1. Активация CReLU, обозначаемая ρc: R →R2,* определяется следующим образом: ∀x ∈ R, ρc(x) = ([x]+, [−x]+).

  </details>

  **Реализация C:** [celu.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-93)

  Источник: [celu.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-88) · [functions.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-714) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b3f07a8d2e83b1a3).

  <a id="reading-method-capi_b3f07a8d2e83b1a3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_elu`](../../docs/core_catalog/bindings/ml.lm2#L2707)

  Исполнительный ELU

  **Форма вызова [`exec_elu`](../../docs/core_catalog/bindings/ml.lm2#L2707):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_elu(input_f)
  ```

  <a id="worked-capi_553420b88ae17257"></a>
  **Пример на LMX · `exec_elu`**

  Вызовем `exec_elu` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_elu(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [elu.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-45)

  Источник: [functions.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-655) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-656) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_553420b88ae17257).

  <a id="reading-method-capi_553420b88ae17257"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_selu`](../../docs/core_catalog/bindings/ml.lm2#L2863)

  Исполнительный SELU

  **Форма вызова [`exec_selu`](../../docs/core_catalog/bindings/ml.lm2#L2863):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_selu(input_f)
  ```

  **Реализация C:** [selu.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-45)

  Источник: [functions.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-675) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-676) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6ed9bef827618b00).

  <a id="reading-method-capi_6ed9bef827618b00"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_swish`](../../docs/core_catalog/bindings/ml.lm2#L2929)

  Исполнительный Свиш

  **Форма вызова [`exec_swish`](../../docs/core_catalog/bindings/ml.lm2#L2929):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_swish(input_f)
  ```

  **Реализация C:** [swish.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-82)

  Источник: [functions.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-546) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-547) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1604ca3d7fa0b3d0).

  <a id="reading-method-capi_1604ca3d7fa0b3d0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3031)

  Бесплатный локальный context CELU

  **Форма вызова [`free_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3031):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_celu_local_context(input_f)
  ```

  **Реализация C:** [celu.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-79)

  Источник: [functions.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-711) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-712) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_aa7c9fe455e88bd6).

  <a id="reading-method-capi_aa7c9fe455e88bd6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3079)

  Бесплатный локальный context ELU

  **Форма вызова [`free_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3079):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_elu_local_context(input_f)
  ```

  **Реализация C:** [elu.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-40)

  Источник: [functions.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-652) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-653) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_870ffe1ed0e4599d).

  <a id="reading-method-capi_870ffe1ed0e4599d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3235)

  Бесплатный локальный context SELU

  **Форма вызова [`free_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3235):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_selu_local_context(input_f)
  ```

  **Реализация C:** [selu.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-40)

  Источник: [functions.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-672) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-673) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_28ed0a7a4c290114).

  <a id="reading-method-capi_28ed0a7a4c290114"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3301)

  Бесплатный местный context Swish

  **Форма вызова [`free_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3301):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_swish_local_context(input_f)
  ```

  **Реализация C:** [swish.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-77)

  Источник: [functions.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-543) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-544) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6b507c0e0df03c51).

  <a id="reading-method-capi_6b507c0e0df03c51"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-normalize-2"></a>
### Нормализация

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2521)

  Выделить локальный context Softmax

  **Форма вызова [`allocate_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2521):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_softmax_local_context(input_f)
  ```

  **Реализация C:** [softmax.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-35)

  Источник: [functions.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-611) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-612) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_dd58b140fae6efa8).

  <a id="reading-method-capi_dd58b140fae6efa8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_softmax`](../../docs/core_catalog/bindings/ml.lm2#L2893)

  Исполнительный директор Softmax

  **Форма вызова [`exec_softmax`](../../docs/core_catalog/bindings/ml.lm2#L2893):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_softmax(input_f)
  ```

  <a id="worked-capi_37a9350ce8f5a4e4"></a>
  **Пример на LMX · `exec_softmax`**

  Вызовем `exec_softmax` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_softmax(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [softmax.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-79)

  Источник: [functions.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-617) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-618) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_37a9350ce8f5a4e4).

  <a id="reading-method-capi_37a9350ce8f5a4e4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3265)

  Бесплатный локальный context Softmax

  **Форма вызова [`free_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3265):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_softmax_local_context(input_f)
  ```

  **Реализация C:** [softmax.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-73)

  Источник: [functions.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-614) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-615) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_86062892295d5564).

  <a id="reading-method-capi_86062892295d5564"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml.nnabla\allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2233)

  Выделить локальный context AveragePooling

  **Форма вызова [`allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2233):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_average_pooling_local_context(input_f)
  ```

  **Реализация C:** [average_pooling.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-22)

  Источник: [functions.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-416) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-417) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_94cb100905f18b80).

  <a id="reading-method-capi_94cb100905f18b80"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2257)

  Выделить локальный context BinaryConnectConvolution

  **Форма вызова [`allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2257):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_binary_connect_convolution_local_context(input_f)
  ```

  **Реализация C:** [binary_connect_convolution.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-29)

  Источник: [functions.h:3991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3991) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3993) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_e2e3bb43d74776db).

  <a id="reading-method-capi_e2e3bb43d74776db"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2281)

  Выделить локальный context BinaryWeightConvolution

  **Форма вызова [`allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2281):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_binary_weight_convolution_local_context(input_f)
  ```

  **Реализация C:** [binary_weight_convolution.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-29)

  Источник: [functions.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4038) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:4040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4040) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_da2acd6ad9615584).

  <a id="reading-method-capi_da2acd6ad9615584"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2299)

  Выделить локальный context свертки

  **Форма вызова [`allocate_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2299):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_convolution_local_context(input_f)
  ```

  **Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/convolution.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-35) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-35)

  Источник: [functions.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-204) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-205) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_c801c84e1c7dd0a9).

  <a id="reading-method-capi_c801c84e1c7dd0a9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2311)

  Выделить локальный context деконволюции

  **Форма вызова [`allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2311):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_deconvolution_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Деконволюция

  </details>

  **Реализация C:** [deconvolution.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-52)

  Источник: [deconvolution.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-51) · [functions.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-303) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d3a6651e9f76a17c).

  <a id="reading-method-capi_d3a6651e9f76a17c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2317)

  Выделить локальный context DepthwiseConvolution

  **Форма вызова [`allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2317):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_depthwise_convolution_local_context(input_f)
  ```

  **Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-27) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-25)

  Источник: [functions.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-277) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-279) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b6599fcf28bc6a07).

  <a id="reading-method-capi_b6599fcf28bc6a07"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2383)

  Выделить локальный context MaxPooling

  **Форма вызова [`allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2383):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_max_pooling_local_context(input_f)
  ```

  **Реализация C:** [max_pooling.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-25)

  Источник: [functions.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-392) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-393) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6219b501b40f60ee).

  <a id="reading-method-capi_6219b501b40f60ee"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2551)

  Выделить локальный context SumPooling

  **Форма вызова [`allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2551):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_sum_pooling_local_context(input_f)
  ```

  **Реализация C:** [sum_pooling.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-24)

  Источник: [functions.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-453) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-454) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_70a43997e00a24a6).

  <a id="reading-method-capi_70a43997e00a24a6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2575)

  Выделение локального context отмены пула

  **Форма вызова [`allocate_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2575):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_unpooling_local_context(input_f)
  ```

  **Реализация C:** [unpooling.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-39)

  Источник: [functions.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-473) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-474) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1fd3b66a0b72e0d0).

  <a id="reading-method-capi_1fd3b66a0b72e0d0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_average_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2605)

  Exec AveragePooling

  **Форма вызова [`exec_average_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2605):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_average_pooling(input_f)
  ```

  **Реализация C:** [average_pooling.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-41)

  Источник: [functions.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-422) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-423) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1c74c741a4cf3ecb).

  <a id="reading-method-capi_1c74c741a4cf3ecb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_binary_connect_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2629)

  Exec BinaryConnectConvolution

  **Форма вызова [`exec_binary_connect_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2629):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_binary_connect_convolution(input_f)
  ```

  **Реализация C:** [binary_connect_convolution.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-58)

  Источник: [functions.h:3999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3999) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:4000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4000) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_db6daca4fa240ad8).

  <a id="reading-method-capi_db6daca4fa240ad8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_binary_weight_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2653)

  Exec BinaryWeightConvolution

  **Форма вызова [`exec_binary_weight_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2653):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_binary_weight_convolution(input_f)
  ```

  **Реализация C:** [binary_weight_convolution.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-58)

  Источник: [functions.h:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4046) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4047) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_e9f270b5743180a7).

  <a id="reading-method-capi_e9f270b5743180a7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2671)

  Исполнительная свертка

  **Форма вызова [`exec_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2671):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_convolution(input_f)
  ```

  **Реализация C:** [convolution_float.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution_float.c&lang=ru#line-143)

  Источник: [functions.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-210) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-211) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_02ccca4aec0d4641).

  <a id="reading-method-capi_02ccca4aec0d4641"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_deconvolution`](../../docs/core_catalog/bindings/ml.lm2#L2683)

  Исполнительная деконволюция

  **Форма вызова [`exec_deconvolution`](../../docs/core_catalog/bindings/ml.lm2#L2683):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_deconvolution(input_f)
  ```

  **Реализация C:** [deconvolution.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-133)

  Источник: [functions.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-309) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-310) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_22428a19631acee5).

  <a id="reading-method-capi_22428a19631acee5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_depthwise_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2689)

  Exec DepthwiseConvolution

  **Форма вызова [`exec_depthwise_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2689):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_depthwise_convolution(input_f)
  ```

  <a id="worked-capi_f4615defc46f9b8a"></a>
  **Пример на LMX · `exec_depthwise_convolution`**

  Вызовем `exec_depthwise_convolution` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_depthwise_convolution(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-81) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-224)

  Источник: [functions.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-284) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-285) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_f4615defc46f9b8a).

  <a id="reading-method-capi_f4615defc46f9b8a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_max_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2755)

  Выполнить MaxPooling.

  **Форма вызова [`exec_max_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2755):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_max_pooling(input_f)
  ```

  **Реализация C:** [max_pooling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-43)

  Источник: [functions.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-398) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-399) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b530a8ad3d9cbf62).

  <a id="reading-method-capi_b530a8ad3d9cbf62"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_sum_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2923)

  Выполнить SumPooling

  **Форма вызова [`exec_sum_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2923):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_sum_pooling(input_f)
  ```

  **Реализация C:** [sum_pooling.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-42)

  Источник: [functions.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-459) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-460) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_db7231f3c9d87072).

  <a id="reading-method-capi_db7231f3c9d87072"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_unpooling`](../../docs/core_catalog/bindings/ml.lm2#L2947)

  Эксплуатация

  **Форма вызова [`exec_unpooling`](../../docs/core_catalog/bindings/ml.lm2#L2947):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_unpooling(input_f)
  ```

  **Реализация C:** [unpooling.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-190)

  Источник: [functions.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-479) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-480) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d9343089e08687dd).

  <a id="reading-method-capi_d9343089e08687dd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2977)

  Бесплатный локальный context AveragePooling

  **Форма вызова [`free_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2977):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_average_pooling_local_context(input_f)
  ```

  **Реализация C:** [average_pooling.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-34)

  Источник: [functions.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-419) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-420) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_2353530d2f62e9c9).

  <a id="reading-method-capi_2353530d2f62e9c9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3001)

  Бесплатный локальный context BinaryConnectConvolution

  **Форма вызова [`free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3001):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_binary_connect_convolution_local_context(input_f)
  ```

  **Реализация C:** [binary_connect_convolution.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-53)

  Источник: [functions.h:3995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3995) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3997) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_f026de18208aed2d).

  <a id="reading-method-capi_f026de18208aed2d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3025)

  Бесплатный локальный context BinaryWeightConvolution

  **Форма вызова [`free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3025):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_binary_weight_convolution_local_context(input_f)
  ```

  **Реализация C:** [binary_weight_convolution.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-53)

  Источник: [functions.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4042) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4044) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_4b3d2f16b774a84b).

  <a id="reading-method-capi_4b3d2f16b774a84b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3043)

  Локальный context Free Convolution

  **Форма вызова [`free_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3043):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_convolution_local_context(input_f)
  ```

  **Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/convolution.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-52) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-99)

  Источник: [functions.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-207) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-208) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_9d2e1539bfc71796).

  <a id="reading-method-capi_9d2e1539bfc71796"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3055)

  Локальный context свободной деконволюции

  **Форма вызова [`free_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3055):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_deconvolution_local_context(input_f)
  ```

  **Реализация C:** [deconvolution.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-119)

  Источник: [functions.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-306) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-307) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_82f07069f2a35148).

  <a id="reading-method-capi_82f07069f2a35148"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3061)

  Бесплатный локальный context DepthwiseConvolution

  **Форма вызова [`free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3061):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_depthwise_convolution_local_context(input_f)
  ```

  **Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-71) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-203)

  Источник: [functions.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-281) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-282) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d8cd9e12b8403932).

  <a id="reading-method-capi_d8cd9e12b8403932"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3127)

  Бесплатный локальный context MaxPooling

  **Форма вызова [`free_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3127):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_max_pooling_local_context(input_f)
  ```

  **Реализация C:** [max_pooling.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-36)

  Источник: [functions.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-395) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-396) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_7a0cb2c764214d2d).

  <a id="reading-method-capi_7a0cb2c764214d2d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3295)

  Бесплатный локальный context SumPooling

  **Форма вызова [`free_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3295):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_sum_pooling_local_context(input_f)
  ```

  **Реализация C:** [sum_pooling.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-35)

  Источник: [functions.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-456) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-457) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_7742a0cef16ba174).

  <a id="reading-method-capi_7742a0cef16ba174"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3319)

  Бесплатное удаление локального context

  **Форма вызова [`free_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3319):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_unpooling_local_context(input_f)
  ```

  **Реализация C:** [unpooling.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-87)

  Источник: [functions.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-476) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-477) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_399f79d4e4e2fe49).

  <a id="reading-method-capi_399f79d4e4e2fe49"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `context`, `network` | Контекст выполнения и описание сети NNB. |
| `index`, `shape_index` | Индекс входа/выхода и индекс его оси; `*_size` возвращает число элементов, `*_shape` — размер указанной оси. |
| `f`, `type`, `allocate_local_context` | Объект функции, её тип и callback создания локального состояния для регистрации операции. |
| `user_malloc`, `user_free` | Callback выделения и освобождения памяти переменных runtime. |

- [`ml.nnabla\rt_add_callback`](../../docs/core_catalog/bindings/ml.lm2#L2011)

  Добавьте callback в context времени выполнения.

  **Результат:** `rt_return_value_t`

  **Форма вызова [`rt_add_callback`](../../docs/core_catalog/bindings/ml.lm2#L2011):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_add_callback(input_context input_type input_allocate_local_context)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-44) · [nnabla_c_runtime/src/runtime/runtime.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-74)

  Источник: [runtime.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-159) · [LMX adapter: ml.lm2:2000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2000) · [runtime.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-164) · [LMX adapter: ml.lm2:2000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2000)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_0cbb6064365e6d3c).

  <a id="reading-method-capi_0cbb6064365e6d3c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2227)

  Выделить аффинный локальный context

  **Форма вызова [`allocate_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2227):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_affine_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аффинный

  </details>

  **Реализация C:** [affine.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-27)

  Источник: [affine.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-26) · [functions.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-106) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_2c27f6f45e1ca536).

  <a id="reading-method-capi_2c27f6f45e1ca536"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2251)

  Выделить локальный context BinaryConnectAffine

  **Форма вызова [`allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2251):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_binary_connect_affine_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  BinaryConnectAffine

  </details>

  **Реализация C:** [binary_connect_affine.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-26)

  Источник: [binary_connect_affine.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-24) · [functions.h:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3966) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_1ee0eaf67601c714).

  <a id="reading-method-capi_1ee0eaf67601c714"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2275)

  Выделить локальный context BinaryWeightAffine

  **Форма вызова [`allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2275):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_binary_weight_affine_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  BinaryWeightAffine

  </details>

  **Реализация C:** [binary_weight_affine.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-27)

  Источник: [binary_weight_affine.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-25) · [functions.h:4013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4013) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_9b1aee2d1821ef7f).

  <a id="reading-method-capi_9b1aee2d1821ef7f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\allocate_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2329)

  Выделить локальный context Dropout

  **Форма вызова [`allocate_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2329):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\allocate_dropout_local_context(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отсев

  </details>

  **Реализация C:** [dropout.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-34)

  Источник: [dropout.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-33) · [functions.h:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3347) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_aa03fb2f4583d043).

  <a id="reading-method-capi_aa03fb2f4583d043"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_affine`](../../docs/core_catalog/bindings/ml.lm2#L2599)

  Исполнительный Аффин

  **Форма вызова [`exec_affine`](../../docs/core_catalog/bindings/ml.lm2#L2599):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_affine(input_f)
  ```

  **Реализация C:** [affine.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-119)

  Источник: [functions.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-112) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-113) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_0a5ae4b46a0a9063).

  <a id="reading-method-capi_0a5ae4b46a0a9063"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_binary_connect_affine`](../../docs/core_catalog/bindings/ml.lm2#L2623)

  Exec BinaryConnectAffine

  **Форма вызова [`exec_binary_connect_affine`](../../docs/core_catalog/bindings/ml.lm2#L2623):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_binary_connect_affine(input_f)
  ```

  **Реализация C:** [binary_connect_affine.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-101)

  Источник: [functions.h:3973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3973) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3974) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_c7ea6674a7229b3b).

  <a id="reading-method-capi_c7ea6674a7229b3b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_binary_weight_affine`](../../docs/core_catalog/bindings/ml.lm2#L2647)

  Выполнить BinaryWeightAffine

  **Форма вызова [`exec_binary_weight_affine`](../../docs/core_catalog/bindings/ml.lm2#L2647):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_binary_weight_affine(input_f)
  ```

  **Реализация C:** [binary_weight_affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-103)

  Источник: [functions.h:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4020) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:4021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4021) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_e7e3a6fbbb715b27).

  <a id="reading-method-capi_e7e3a6fbbb715b27"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_dropout`](../../docs/core_catalog/bindings/ml.lm2#L2701)

  Отсев руководителя

  **Форма вызова [`exec_dropout`](../../docs/core_catalog/bindings/ml.lm2#L2701):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_dropout(input_f)
  ```

  **Реализация C:** [dropout.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-76)

  Источник: [functions.h:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3353) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3354) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_f861907d1a7d3a43).

  <a id="reading-method-capi_f861907d1a7d3a43"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2971)

  Бесплатный аффинный локальный context

  **Форма вызова [`free_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2971):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_affine_local_context(input_f)
  ```

  **Реализация C:** [affine.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-114)

  Источник: [functions.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-109) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-110) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_e08d11b10c30164e).

  <a id="reading-method-capi_e08d11b10c30164e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2995)

  Бесплатный локальный context BinaryConnectAffine

  **Форма вызова [`free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2995):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_binary_connect_affine_local_context(input_f)
  ```

  **Реализация C:** [binary_connect_affine.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-95)

  Источник: [functions.h:3970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3970) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3971) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ab8a604b82a2efcc).

  <a id="reading-method-capi_ab8a604b82a2efcc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3019)

  Бесплатный локальный context BinaryWeightAffine

  **Форма вызова [`free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3019):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_binary_weight_affine_local_context(input_f)
  ```

  **Реализация C:** [binary_weight_affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-97)

  Источник: [functions.h:4017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4017) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:4018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4018) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ed052ea6117ec483).

  <a id="reading-method-capi_ed052ea6117ec483"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\free_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3073)

  Локальный context Free Dropout

  **Форма вызова [`free_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3073):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\free_dropout_local_context(input_f)
  ```

  **Реализация C:** [dropout.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-71)

  Источник: [functions.h:3350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3350) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3351) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_68eb6829d1eec359).

  <a id="reading-method-capi_68eb6829d1eec359"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_allocate_context`](../../docs/core_catalog/bindings/ml.lm2#L2191)

  Создайте context времени выполнения. В этой function выделяется только context времени выполнения. Вы должны инициализировать context с помощью `rt_initialize_context`.

  **Результат:** `rt_return_value_t`

  **Форма вызова [`rt_allocate_context`](../../docs/core_catalog/bindings/ml.lm2#L2191):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_allocate_context(input_context)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-30) · [nnabla_c_runtime/src/runtime/runtime.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-30)

  Источник: [runtime.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-151) · [LMX adapter: ml.lm2:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2183) · [runtime.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-157) · [LMX adapter: ml.lm2:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2183)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_a053ee6d3dfef8cb).

  <a id="reading-method-capi_a053ee6d3dfef8cb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_c_runtime_version`](../../docs/core_catalog/bindings/ml.lm2#L2157)

  вернуть string версии среды выполнения c

  **Форма вызова [`rt_c_runtime_version`](../../docs/core_catalog/bindings/ml.lm2#L2157):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_c_runtime_version()
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-237) · [nnabla_c_runtime/src/runtime/runtime.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-399)

  Источник: [runtime.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-316) · [LMX adapter: ml.lm2:2151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2151) · [runtime.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-317) · [LMX adapter: ml.lm2:2151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2151)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_32da5c15bfc12106).

  <a id="reading-method-capi_32da5c15bfc12106"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_forward`](../../docs/core_catalog/bindings/ml.lm2#L3349)

  Выполнить упреждающий расчет.

  **Результат:** `rt_return_value_t`

  **Форма вызова [`rt_forward`](../../docs/core_catalog/bindings/ml.lm2#L3349):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_forward(input_context)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-226) · [nnabla_c_runtime/src/runtime/runtime.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-373)

  Источник: [runtime.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-292) · [LMX adapter: ml.lm2:3342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3342) · [runtime.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-295) · [LMX adapter: ml.lm2:3342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3342)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_6fd75676788467ad).

  <a id="reading-method-capi_6fd75676788467ad"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_free_context`](../../docs/core_catalog/bindings/ml.lm2#L2198)

  Свободный context.

  **Результат:** `rt_return_value_t`

  **Форма вызова [`rt_free_context`](../../docs/core_catalog/bindings/ml.lm2#L2198):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_free_context(input_context)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-161) · [nnabla_c_runtime/src/runtime/runtime.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-248)

  Источник: [runtime.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-205) · [LMX adapter: ml.lm2:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2183) · [runtime.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-208) · [LMX adapter: ml.lm2:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2183)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_abc7864c9fbe511f).

  <a id="reading-method-capi_abc7864c9fbe511f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_initialize_context`](../../docs/core_catalog/bindings/ml.lm2#L2041)

  Инициализируйте context времени выполнения с помощью анализа `nn_network_t`. Инициализируйте все function в context и подготовьте прямой расчет.

  **Результат:** `rt_return_value_t`

  **Форма вызова [`rt_initialize_context`](../../docs/core_catalog/bindings/ml.lm2#L2041):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_initialize_context(input_context input_network)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Правило выбора callback.

  skinparam monochrome true
  start

  if (impl <= NN_END_OF_SYSTEM_DEFINED_FUNCTION_IMPLEMENT) then (yes)
  if (Found callback->type is same as func->type) then (yes)
  :Call user defined allocator;
  if (return value == RT_RET_FUNCTION_MATCH) then (yes)
  stop
  else (no)
  :Call default allocator;
  stop
  endif
  else (no)
  :Call default allocator;
  stop
  endif
  else (no)
  :Call default allocator;
  stop
  endif

  </details>

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-61) · [nnabla_c_runtime/src/runtime/runtime.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-104)

  Источник: [runtime.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-169) · [LMX adapter: ml.lm2:2031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2031) · [runtime.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-202) · [LMX adapter: ml.lm2:2031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2031)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_995b1cfa76d1d63b).

  <a id="reading-method-capi_995b1cfa76d1d63b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_input_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2092)

  Получить input buffer по индексному примечанию: эту function можно использовать в целях отладки.

  **Результат:** pointer

  **Форма вызова [`rt_input_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2092):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_input_buffer(input_context input_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-215) · [nnabla_c_runtime/src/runtime/runtime.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-318)

  Источник: [runtime.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-235) · [LMX adapter: ml.lm2:2083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2083) · [runtime.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-240) · [LMX adapter: ml.lm2:2083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2083)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_2808dfbd7aa994bd).

  <a id="reading-method-capi_2808dfbd7aa994bd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_input_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2055)

  Получить измерение входных данных по index

  **Результат:** Размер размера

  **Форма вызова [`rt_input_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2055):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_input_dimension(input_context input_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-211) · [nnabla_c_runtime/src/runtime/runtime.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-307)

  Источник: [runtime.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-221) · [LMX adapter: ml.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2046) · [runtime.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-225) · [LMX adapter: ml.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_04972c92424587f8).

  <a id="reading-method-capi_04972c92424587f8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_input_shape`](../../docs/core_catalog/bindings/ml.lm2#L2138)

  Размер формы shape_index.

  **Результат:** Размер

  **Форма вызова [`rt_input_shape`](../../docs/core_catalog/bindings/ml.lm2#L2138):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_input_shape(input_context input_index input_shape_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-213) · [nnabla_c_runtime/src/runtime/runtime.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-312)

  Источник: [runtime.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-227) · [LMX adapter: ml.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2128) · [runtime.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-232) · [LMX adapter: ml.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_f458dc82f69b2b94).

  <a id="reading-method-capi_f458dc82f69b2b94"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_input_size`](../../docs/core_catalog/bindings/ml.lm2#L2063)

  Размер входных данных по index

  **Результат:** Размер данных

  **Форма вызова [`rt_input_size`](../../docs/core_catalog/bindings/ml.lm2#L2063):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_input_size(input_context input_index)
  ```

  <a id="worked-capi_8687f6f531099ef7"></a>
  **Пример на LMX · `rt_input_size`**

  Сравним результат `rt_input_size` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := ml.nnabla\nnabla_c_runtime\rt_input_size(context index)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-209) · [nnabla_c_runtime/src/runtime/runtime.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-293)

  Источник: [runtime.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-215) · [LMX adapter: ml.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2046) · [runtime.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-219) · [LMX adapter: ml.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_8687f6f531099ef7).

  <a id="reading-method-capi_8687f6f531099ef7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_input_variable`](../../docs/core_catalog/bindings/ml.lm2#L2114)

  Получить описание входной переменной по index. Эта function получает описание переменной, такое как datatype, положение с плавающей запятой (например, 0.5 означает fp = 1) и т. д. Примечание. Эту function можно использовать в целях отладки.

  **Результат:** pointer на описание переменной.

  **Форма вызова [`rt_input_variable`](../../docs/core_catalog/bindings/ml.lm2#L2114):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_input_variable(input_context input_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-224) · [nnabla_c_runtime/src/runtime/runtime.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-357)

  Источник: [runtime.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-274) · [LMX adapter: ml.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2104) · [runtime.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-281) · [LMX adapter: ml.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2104)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_b5bcd6010ee364d7).

  <a id="reading-method-capi_b5bcd6010ee364d7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_nnabla_version`](../../docs/core_catalog/bindings/ml.lm2#L2163)

  вернуть string версии nnabla

  **Форма вызова [`rt_nnabla_version`](../../docs/core_catalog/bindings/ml.lm2#L2163):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_nnabla_version()
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-236) · [nnabla_c_runtime/src/runtime/runtime.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-397)

  Источник: [runtime.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-313) · [LMX adapter: ml.lm2:2151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2151) · [runtime.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-314) · [LMX adapter: ml.lm2:2151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2151)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_13c3614275336dfe).

  <a id="reading-method-capi_13c3614275336dfe"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_nnb_revision`](../../docs/core_catalog/bindings/ml.lm2#L2169)

  вернуть редакцию nnb

  **Форма вызова [`rt_nnb_revision`](../../docs/core_catalog/bindings/ml.lm2#L2169):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_nnb_revision()
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-242) · [nnabla_c_runtime/src/runtime/runtime.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-403)

  Источник: [runtime.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-322) · [LMX adapter: ml.lm2:2151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2151) · [runtime.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-323) · [LMX adapter: ml.lm2:2151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2151)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_bc04d706a56fdb1a).

  <a id="reading-method-capi_bc04d706a56fdb1a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_nnb_version`](../../docs/core_catalog/bindings/ml.lm2#L2178)

  вернуть номер версии nnb

  **Пример LMX:**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_nnb_version()
  ```

  Ожидаемый результат — `3`.

  **Форма вызова [`rt_nnb_version`](../../docs/core_catalog/bindings/ml.lm2#L2178):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_nnb_version()
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-238) · [nnabla_c_runtime/src/runtime/runtime.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-401)

  Источник: [runtime.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-319) · [LMX adapter: ml.lm2:2172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2172) · [runtime.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-320) · [LMX adapter: ml.lm2:2172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2172)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ba13fbc7a4db6d45).

  <a id="reading-method-capi_ba13fbc7a4db6d45"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_num_of_input`](../../docs/core_catalog/bindings/ml.lm2#L3331)

  Получить количество сетевых входов.

  **Результат:** Количество входов

  **Форма вызова [`rt_num_of_input`](../../docs/core_catalog/bindings/ml.lm2#L3331):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_num_of_input(input_context)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-207) · [nnabla_c_runtime/src/runtime/runtime.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-289)

  Источник: [runtime.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-210) · [LMX adapter: ml.lm2:3324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3324) · [runtime.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-213) · [LMX adapter: ml.lm2:3324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3324)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_94f0e8bd75b127bf).

  <a id="reading-method-capi_94f0e8bd75b127bf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_num_of_output`](../../docs/core_catalog/bindings/ml.lm2#L3338)

  Получить количество сетевых выходов.

  **Результат:** Количество выходов

  **Форма вызова [`rt_num_of_output`](../../docs/core_catalog/bindings/ml.lm2#L3338):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_num_of_output(input_context)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-208) · [nnabla_c_runtime/src/runtime/runtime.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-323)

  Источник: [runtime.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-242) · [LMX adapter: ml.lm2:3324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3324) · [runtime.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-245) · [LMX adapter: ml.lm2:3324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3324)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_26cec71d738841ee).

  <a id="reading-method-capi_26cec71d738841ee"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_output_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2100)

  Получить output buffer в индексном примечании: эту function можно использовать в целях отладки.

  **Результат:** pointer

  **Форма вызова [`rt_output_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2100):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_output_buffer(input_context input_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-216) · [nnabla_c_runtime/src/runtime/runtime.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-352)

  Источник: [runtime.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-267) · [LMX adapter: ml.lm2:2083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2083) · [runtime.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-272) · [LMX adapter: ml.lm2:2083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2083)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_971e85d3d56dbe3c).

  <a id="reading-method-capi_971e85d3d56dbe3c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_output_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2071)

  Получить измерение выходных данных по index

  **Результат:** Размер размера

  **Форма вызова [`rt_output_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2071):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_output_dimension(input_context input_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-212) · [nnabla_c_runtime/src/runtime/runtime.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-341)

  Источник: [runtime.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-253) · [LMX adapter: ml.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2046) · [runtime.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-257) · [LMX adapter: ml.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_a987b954dca43e9b).

  <a id="reading-method-capi_a987b954dca43e9b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_output_shape`](../../docs/core_catalog/bindings/ml.lm2#L2147)

  Размер формы shape_index.

  **Результат:** Размер

  **Форма вызова [`rt_output_shape`](../../docs/core_catalog/bindings/ml.lm2#L2147):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_output_shape(input_context input_index input_shape_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-214) · [nnabla_c_runtime/src/runtime/runtime.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-346)

  Источник: [runtime.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-259) · [LMX adapter: ml.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2128) · [runtime.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-264) · [LMX adapter: ml.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_833c153b1de6df78).

  <a id="reading-method-capi_833c153b1de6df78"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_output_size`](../../docs/core_catalog/bindings/ml.lm2#L2079)

  Размер выходных данных по index

  **Результат:** Размер данных

  **Форма вызова [`rt_output_size`](../../docs/core_catalog/bindings/ml.lm2#L2079):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_output_size(input_context input_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-210) · [nnabla_c_runtime/src/runtime/runtime.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-327)

  Источник: [runtime.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-247) · [LMX adapter: ml.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2046) · [runtime.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-251) · [LMX adapter: ml.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2046)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_28f5bf46de8a0dfb).

  <a id="reading-method-capi_28f5bf46de8a0dfb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_output_variable`](../../docs/core_catalog/bindings/ml.lm2#L2123)

  Получить описание выходной переменной по index. Эта function получает описание переменной, такое как datatype, положение с плавающей запятой (например, 0.5 означает fp=1) и т. д. Примечание. Эту function можно использовать в целях отладки.

  **Результат:** pointer на описание переменной.

  **Форма вызова [`rt_output_variable`](../../docs/core_catalog/bindings/ml.lm2#L2123):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_output_variable(input_context input_index)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-225) · [nnabla_c_runtime/src/runtime/runtime.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-365)

  Источник: [runtime.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-283) · [LMX adapter: ml.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2104) · [runtime.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-290) · [LMX adapter: ml.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2104)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ca20214b674c778e).

  <a id="reading-method-capi_ca20214b674c778e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_set_free`](../../docs/core_catalog/bindings/ml.lm2#L1952)

  Пользователь устанавливает свободную функцию.

  **Форма вызова [`rt_set_free`](../../docs/core_catalog/bindings/ml.lm2#L1952):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_set_free(input_user_free)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-42) · [nnabla_c_runtime/src/runtime/runtime.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-66)

  Источник: [runtime.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-309) · [LMX adapter: ml.lm2:1947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1947) · [runtime.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-311) · [LMX adapter: ml.lm2:1947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1947)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_8553347ed4ad0f7f).

  <a id="reading-method-capi_8553347ed4ad0f7f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_set_malloc`](../../docs/core_catalog/bindings/ml.lm2#L1962)

  пользователь установил функцию malloc.

  **Форма вызова [`rt_set_malloc`](../../docs/core_catalog/bindings/ml.lm2#L1962):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_set_malloc(input_user_malloc)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-41) · [nnabla_c_runtime/src/runtime/runtime.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-58)

  Источник: [runtime.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-305) · [LMX adapter: ml.lm2:1957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1957) · [runtime.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-307) · [LMX adapter: ml.lm2:1957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1957)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_c43222506a7d1d2f).

  <a id="reading-method-capi_c43222506a7d1d2f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_set_variable_free`](../../docs/core_catalog/bindings/ml.lm2#L1972)

  пользовательская переменная, свободная функция.

  **Форма вызова [`rt_set_variable_free`](../../docs/core_catalog/bindings/ml.lm2#L1972):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_set_variable_free(input_user_free)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-40) · [nnabla_c_runtime/src/runtime/runtime.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-50)

  Источник: [runtime.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-301) · [LMX adapter: ml.lm2:1967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1967) · [runtime.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-303) · [LMX adapter: ml.lm2:1967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1967)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_d6bb4ddce729a7a3).

  <a id="reading-method-capi_d6bb4ddce729a7a3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\rt_set_variable_malloc`](../../docs/core_catalog/bindings/ml.lm2#L1982)

  Пользователь устанавливает переменную malloc func.

  **Форма вызова [`rt_set_variable_malloc`](../../docs/core_catalog/bindings/ml.lm2#L1982):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\rt_set_variable_malloc(input_user_malloc)
  ```

  **Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-39) · [nnabla_c_runtime/src/runtime/runtime.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-42)

  Источник: [runtime.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-297) · [LMX adapter: ml.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1977) · [runtime.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-299) · [LMX adapter: ml.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1977)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_dd8fe2de86e79c30).

  <a id="reading-method-capi_dd8fe2de86e79c30"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="example-capi_ba13fbc7a4db6d45"></a>
### Пример на LMX · `rt_nnb_version`

В заголовке сохранённой модели NNabla записана версия формата 3. Сравним её с версией, которую ожидает библиотека.

```lm2
MatchesModelVersion:
    return: int
    run:
        const: version :int ml.nnabla\nnabla_c_runtime\rt_nnb_version()
        return: version = 3
```

Здесь обе версии равны 3. Дальнейшее чтение проверит размеры и содержимое модели.

[`rt_nnb_version`](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_ba13fbc7a4db6d45) · [Исходные данные](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2#L60)

**Практические примеры**

- [Применение ReLU к тензору](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#scenario-more_science_relu_tensor)

<a id="purpose-utilities"></a>
## Параметры и служебные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память. |
| `data`, `size` | Буфер сериализованной сети и его размер в байтах для чтения/проверки NNB. |

- [`ml.nnabla\exec_flip`](../../docs/core_catalog/bindings/ml.lm2#L2719)

  Исполнительный флип

  **Форма вызова [`exec_flip`](../../docs/core_catalog/bindings/ml.lm2#L2719):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_flip(input_f)
  ```

  **Реализация C:** [flip.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-83)

  Источник: [functions.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2720) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2721) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_aef941bbf596908e).

  <a id="reading-method-capi_aef941bbf596908e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_identity`](../../docs/core_catalog/bindings/ml.lm2#L2725)

  Личность руководителя

  **Форма вызова [`exec_identity`](../../docs/core_catalog/bindings/ml.lm2#L2725):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_identity(input_f)
  ```

  **Реализация C:** [identity.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-75)

  Источник: [functions.h:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2265) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2266) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_3028934063a2c1c5).

  <a id="reading-method-capi_3028934063a2c1c5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_matrix_diag`](../../docs/core_catalog/bindings/ml.lm2#L2743)

  Exec MatrixDiag

  **Форма вызова [`exec_matrix_diag`](../../docs/core_catalog/bindings/ml.lm2#L2743):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_matrix_diag(input_f)
  ```

  **Реализация C:** [matrix_diag.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-82)

  Источник: [functions.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2822) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2823) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_5e1738fc705217f3).

  <a id="reading-method-capi_5e1738fc705217f3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_matrix_diag_part`](../../docs/core_catalog/bindings/ml.lm2#L2749)

  Exec MatrixDiagPart

  **Форма вызова [`exec_matrix_diag_part`](../../docs/core_catalog/bindings/ml.lm2#L2749):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_matrix_diag_part(input_f)
  ```

  **Реализация C:** [matrix_diag_part.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-82)

  Источник: [functions.h:2835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2835) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2836) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_426f22462c2d059c).

  <a id="reading-method-capi_426f22462c2d059c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_pad`](../../docs/core_catalog/bindings/ml.lm2#L2803)

  Исполнительный блокнот

  **Форма вызова [`exec_pad`](../../docs/core_catalog/bindings/ml.lm2#L2803):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_pad(input_f)
  ```

  <a id="worked-capi_4d1bf3072e26bec3"></a>
  **Пример на LMX · `exec_pad`**

  Вызовем `exec_pad` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnabla\nnabla_c_runtime\rt_function_error_t ml.nnabla\nnabla_c_runtime\exec_pad(f)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [pad.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-108)

  Источник: [functions.h:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2606) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2607) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_4d1bf3072e26bec3).

  <a id="reading-method-capi_4d1bf3072e26bec3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\exec_shift`](../../docs/core_catalog/bindings/ml.lm2#L2869)

  Исполнительная смена

  **Форма вызова [`exec_shift`](../../docs/core_catalog/bindings/ml.lm2#L2869):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\exec_shift(input_f)
  ```

  **Реализация C:** [shift.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-118)

  Источник: [functions.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2747) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203) · [functions.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2748) · [LMX adapter: ml.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_04792bd241baacfe).

  <a id="reading-method-capi_04792bd241baacfe"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnabla\lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/ml.lm2#L1995)

  **Форма вызова [`lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/ml.lm2#L1995):**

  ```lm2
  ml.nnabla\nnabla_c_runtime\lmx_nnabla_validate_nnb(input_data input_size)
  ```

  **Реализация C:** [nnb_checked.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=ru#line-65)

  Источник: [lmx_nnabla_nnb.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Finclude%2Flmx_nnabla_nnb.h&lang=ru#line-26) · [LMX adapter: ml.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1987)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#method-capi_bf6ef0a2670a7b10).

  <a id="reading-method-capi_bf6ef0a2670a7b10"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
