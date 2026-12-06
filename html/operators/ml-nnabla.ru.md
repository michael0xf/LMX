# Вычисления нейронных сетей

Вычисления нейронных сетей — библиотека NNabla C Runtime.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ml\nnabla`.

Для выполнения сети подготовьте контекст, входные тензоры и память, затем запускайте вычисление и читайте выходы. Отдельные операции используют контексты функций; формат сериализованной сети и параметры тензоров описываются отдельно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| NNabla C Runtime | [Справка](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L1864) | Исполнение сетей NNabla с явными тензорами и контекстами функций. |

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

- [`ml\nnabla\allocate_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2288)

  Allocate Flip local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_flip_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [flip.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/flip.c#L37) · [functions.h:2714](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2714)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_36991db850eabe56).

- [`ml\nnabla\allocate_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2294)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_identity_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [identity.c:34](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/identity.c#L34) · [functions.h:2254](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2254)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_392539d46c2ad35a).

- [`ml\nnabla\allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2312)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [matrix_diag.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/matrix_diag.c#L35) · [functions.h:2811](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2811)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_acefa5d7f14cdfc5).

- [`ml\nnabla\allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2318)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_part_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [matrix_diag_part.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/matrix_diag_part.c#L35) · [functions.h:2824](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2824)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_52265642c0302fbe).

- [`ml\nnabla\allocate_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2438)

  Allocate Shift local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_shift_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [shift.c:44](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/shift.c#L44) · [functions.h:2741](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2741)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_65b0fe3483d46ad5).

- [`ml\nnabla\free_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3032)

  Free Flip local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_flip_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2717](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2717) · [functions.h:2718](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2718)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b4aaf2256969bab9).

- [`ml\nnabla\free_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3038)

  Free Identity local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_identity_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2262](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2262) · [functions.h:2263](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2263)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_60ed00a04facc59f).

- [`ml\nnabla\free_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3056)

  Free MatrixDiag local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_matrix_diag_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2819](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2819) · [functions.h:2820](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2820)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8b337257f9077ac3).

- [`ml\nnabla\free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3062)

  Free MatrixDiagPart local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_matrix_diag_part_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2832](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2832) · [functions.h:2833](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2833)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ce4854e8aef1266e).

- [`ml\nnabla\free_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3182)

  Free Shift local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_shift_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2744](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2744) · [functions.h:2745](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2745)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2c523d04c5c03512).

- [`ml\nnabla\lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/ml.lm2#L1966)

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\lmx_nnabla_initialize_nnb(context := input_context; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_nnabla_nnb.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include/lmx_nnabla_nnb.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8c3c01553218f5c2).

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\free_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3200)

  Free Slice local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_slice_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2574](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2574) · [functions.h:2575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2575)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2d48eaa9a8a26d7b).

- [`ml\nnabla\allocate_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2456)

  Allocate Slice local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_slice_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [slice.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/slice.c#L38) · [functions.h:2571](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2571)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6ed5d0d6d85158e6).

- [`ml\nnabla\allocate_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2234)

  Allocate Concatenate local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_concatenate_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [concatenate.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/concatenate.c#L38) · [functions.h:2512](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2512)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_93d71af56bc1c8e4).

- [`ml\nnabla\allocate_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2372)

  Allocate Pad local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_pad_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pad.c:39](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/pad.c#L39) · [functions.h:2600](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2600)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5494789656642022).

- [`ml\nnabla\allocate_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2420)

  Allocate Reshape local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_reshape_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [reshape.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/reshape.c#L37) · [functions.h:2783](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2783)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7a936bd22f3e9ffe).

- [`ml\nnabla\allocate_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2468)

  Allocate Split local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_split_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [split.c:39](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/split.c#L39) · [functions.h:2531](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2531)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8d512ac152f0adff).

- [`ml\nnabla\allocate_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2474)

  Allocate Stack local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_stack_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stack.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/stack.c#L38) · [functions.h:2550](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2550)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_161513a1a42f5ec1).

- [`ml\nnabla\allocate_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2510)

  Allocate Transpose local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_transpose_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [transpose.c:40](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/transpose.c#L40) · [functions.h:2619](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2619)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_840f13c0dc093370).

- [`ml\nnabla\exec_concatenate`](../../docs/core_catalog/bindings/ml.lm2#L2606)

  Exec Concatenate

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_concatenate(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2518](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2518) · [functions.h:2519](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2519)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7cc570286eb08c33).

- [`ml\nnabla\exec_reshape`](../../docs/core_catalog/bindings/ml.lm2#L2792)

  Exec Reshape

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_reshape(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2789](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2789) · [functions.h:2790](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2790)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8c37f9962ab6d4f4).

- [`ml\nnabla\exec_slice`](../../docs/core_catalog/bindings/ml.lm2#L2828)

  Exec Slice

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_slice(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2577](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2577) · [functions.h:2578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2578)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8b99bffc782babe6).

- [`ml\nnabla\exec_split`](../../docs/core_catalog/bindings/ml.lm2#L2840)

  Exec Split

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_split(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2537](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2537) · [functions.h:2538](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2538)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_24f46ad650854baa).

- [`ml\nnabla\exec_stack`](../../docs/core_catalog/bindings/ml.lm2#L2846)

  Exec Stack

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_stack(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2556](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2556) · [functions.h:2557](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2557)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a684a1779518f0ae).

- [`ml\nnabla\exec_transpose`](../../docs/core_catalog/bindings/ml.lm2#L2882)

  Exec Transpose

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_transpose(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2625](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2625) · [functions.h:2626](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2626)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_0af84a6406c702bd).

- [`ml\nnabla\free_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2978)

  Free Concatenate local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_concatenate_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2515](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2515) · [functions.h:2516](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2516)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_540975d1520f0e66).

- [`ml\nnabla\free_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3116)

  Free Pad local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_pad_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2603](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2603) · [functions.h:2604](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2604)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_94f3c3a568f8127f).

- [`ml\nnabla\free_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3164)

  Free Reshape local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_reshape_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2786](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2786) · [functions.h:2787](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2787)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a23c07afc8727176).

- [`ml\nnabla\free_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3212)

  Free Split local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_split_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2534](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2534) · [functions.h:2535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2535)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_894a4b745a7b23c4).

- [`ml\nnabla\free_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3218)

  Free Stack local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_stack_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2553](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2553) · [functions.h:2554](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2554)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b8f18d0f0f8e3606).

- [`ml\nnabla\free_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3254)

  Free Transpose local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_transpose_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2622](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2622) · [functions.h:2623](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2623)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_748c575bd0a6336b).

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.


<a id="family-nn-pointwise"></a>
### Поэлементные операции

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2150)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_abs_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [abs.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/abs.c#L38) · [functions.h:2215](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2215)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5053ff09decb8782).

- [`ml\nnabla\allocate_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2156)

  Allocate Add2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_add2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [add2.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/add2.c#L27) · [functions.h:1414](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9ec1a82c1083b50d).

- [`ml\nnabla\allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2162)

  Allocate AddScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_add_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [add_scalar.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/add_scalar.c#L28) · [functions.h:1555](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1555)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_3d0e2bc3ff24ae3e).

- [`ml\nnabla\allocate_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2264)

  Allocate Div2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_div2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [div2.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/div2.c#L27) · [functions.h:1516](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1516)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_dd05833c327893a0).

- [`ml\nnabla\allocate_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2282)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_exp_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [exp.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/exp.c#L37) · [functions.h:2228](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2228)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_435073533d505420).

- [`ml\nnabla\allocate_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2306)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_log_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [log.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/log.c#L36) · [functions.h:2241](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2241)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_fc0494b0ecfa5eb2).

- [`ml\nnabla\allocate_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2330)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_maximum2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [maximum2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/maximum2.c#L25) · [functions.h:1698](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1698)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8b02b6363d60098f).

- [`ml\nnabla\allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2336)

  Allocate MaximumScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_maximum_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [maximum_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/maximum_scalar.c#L25) · [functions.h:1741](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1741)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5518bb03eb4b9013).

- [`ml\nnabla\allocate_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2348)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_minimum2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [minimum2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/minimum2.c#L25) · [functions.h:1685](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1685)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_09ed25762606e064).

- [`ml\nnabla\allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2354)

  Allocate MinimumScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_minimum_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [minimum_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/minimum_scalar.c#L25) · [functions.h:1722](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1722)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d6f7942b84dfb584).

- [`ml\nnabla\allocate_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2360)

  Allocate Mul2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_mul2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mul2.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/mul2.c#L28) · [functions.h:1484](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1484)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a07566dda4c12aa2).

- [`ml\nnabla\allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2366)

  Allocate MulScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_mul_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mul_scalar.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/mul_scalar.c#L27) · [functions.h:1575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1575)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_123240844b994c0c).

- [`ml\nnabla\allocate_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2378)

  Allocate Pow2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_pow2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pow2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/pow2.c#L25) · [functions.h:1535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1535)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1023a08d5cc1ee44).

- [`ml\nnabla\allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2384)

  Allocate PowScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_pow_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pow_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/pow_scalar.c#L25) · [functions.h:1595](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_3198bc7f2fe9668a).

- [`ml\nnabla\allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2396)

  Allocate RDivScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_r_div_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [r_div_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_div_scalar.c#L25) · [functions.h:1633](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1633)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d98103235d3fe925).

- [`ml\nnabla\allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2402)

  Allocate RPowScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_r_pow_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [r_pow_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_pow_scalar.c#L25) · [functions.h:1652](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1652)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_00f287e4c6a37d88).

- [`ml\nnabla\allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2408)

  Allocate RSubScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_r_sub_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [r_sub_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_sub_scalar.c#L25) · [functions.h:1614](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1614)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f6199dd4e96cd374).

- [`ml\nnabla\allocate_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2426)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_round_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [round.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/round.c#L36) · [functions.h:2287](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2287)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d0aaf1cdda55847f).

- [`ml\nnabla\allocate_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2450)

  Allocate Sign local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sign_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sign.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/sign.c#L25) · [functions.h:1677](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1677)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b54a518fb8afdbd1).

- [`ml\nnabla\allocate_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2480)

  Allocate Sub2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sub2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sub2.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/sub2.c#L28) · [functions.h:1465](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1465)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_99b20dbb724da28a).

- [`ml\nnabla\exec_abs`](../../docs/core_catalog/bindings/ml.lm2#L2522)

  Exec Abs

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_abs(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2226](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2226) · [functions.h:2227](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2227)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7086e769364ea4bd).

- [`ml\nnabla\exec_add2`](../../docs/core_catalog/bindings/ml.lm2#L2528)

  Exec Add2

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_add2(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1420](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1420) · [functions.h:1421](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1421)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_282e273706882684).

- [`ml\nnabla\exec_add_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2534)

  Exec AddScalar

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_add_scalar(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1561](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1561) · [functions.h:1562](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1562)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1def07b87fadd859).

- [`ml\nnabla\exec_div2`](../../docs/core_catalog/bindings/ml.lm2#L2636)

  Exec Div2

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_div2(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1522](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1522) · [functions.h:1523](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1523)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_449b35d5af6a5bfa).

- [`ml\nnabla\exec_exp`](../../docs/core_catalog/bindings/ml.lm2#L2654)

  Exec Exp

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_exp(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2239](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2239) · [functions.h:2240](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2240)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ced020ad915caba8).

- [`ml\nnabla\exec_log`](../../docs/core_catalog/bindings/ml.lm2#L2678)

  Exec Log

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_log(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2252](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2252) · [functions.h:2253](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2253)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_23fbc208d4c2274d).

- [`ml\nnabla\exec_maximum2`](../../docs/core_catalog/bindings/ml.lm2#L2702)

  Exec Maximum2

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_maximum2(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1709](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1709) · [functions.h:1710](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1710)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_83ed4eaf01ca6c88).

- [`ml\nnabla\exec_maximum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2708)

  Exec MaximumScalar

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_maximum_scalar(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1747](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1747) · [functions.h:1748](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1748)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_734d8e4cf305d6a9).

- [`ml\nnabla\exec_minimum2`](../../docs/core_catalog/bindings/ml.lm2#L2720)

  Exec Minimum2

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_minimum2(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1696](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1696) · [functions.h:1697](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1697)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9bd220bceeb570ba).

- [`ml\nnabla\exec_minimum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2726)

  Exec MinimumScalar

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_minimum_scalar(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1728](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1728) · [functions.h:1729](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1729)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_eb5e6aa8b44ec3c5).

- [`ml\nnabla\exec_mul2`](../../docs/core_catalog/bindings/ml.lm2#L2732)

  Exec Mul2

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_mul2(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1490](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1490) · [functions.h:1491](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1491)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1d897cd503289f85).

- [`ml\nnabla\exec_mul_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2738)

  Exec MulScalar

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_mul_scalar(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1581](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1581) · [functions.h:1582](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1582)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bdc2e9efd03a3ebf).

- [`ml\nnabla\exec_pow2`](../../docs/core_catalog/bindings/ml.lm2#L2750)

  Exec Pow2

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_pow2(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1541](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1541) · [functions.h:1542](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1542)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_698f22ad4c64d7a4).

- [`ml\nnabla\exec_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2756)

  Exec PowScalar

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_pow_scalar(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1601](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1601) · [functions.h:1602](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1602)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9f37e5d84d429d91).

- [`ml\nnabla\exec_r_div_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2768)

  Exec RDivScalar

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_r_div_scalar(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1639](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1639) · [functions.h:1640](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1640)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_63a0453383b93ed3).

- [`ml\nnabla\exec_r_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2774)

  Exec RPowScalar

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_r_pow_scalar(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1658](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1658) · [functions.h:1659](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1659)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6f7712bdf7003dea).

- [`ml\nnabla\exec_r_sub_scalar`](../../docs/core_catalog/bindings/ml.lm2#L2780)

  Exec RSubScalar

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_r_sub_scalar(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1620](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1620) · [functions.h:1621](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1621)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f4ec30306c760845).

- [`ml\nnabla\exec_round`](../../docs/core_catalog/bindings/ml.lm2#L2798)

  Exec Round

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_round(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2298](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2298) · [functions.h:2299](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2299)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_cddc7b815cbc124f).

- [`ml\nnabla\exec_sign`](../../docs/core_catalog/bindings/ml.lm2#L2822)

  Exec Sign

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sign(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1683](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1683) · [functions.h:1684](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1684)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6c991cfae0edf4e1).

- [`ml\nnabla\exec_sub2`](../../docs/core_catalog/bindings/ml.lm2#L2852)

  Exec Sub2

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sub2(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1471](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1471) · [functions.h:1472](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1472)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9feffe6a98ea6562).

- [`ml\nnabla\free_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2894)

  Free Abs local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_abs_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2223](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2223) · [functions.h:2224](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2224)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_be7be342afc396bc).

- [`ml\nnabla\free_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2900)

  Free Add2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_add2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1417](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1417) · [functions.h:1418](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1418)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ba21cadd59e5b13f).

- [`ml\nnabla\free_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2906)

  Free AddScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_add_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1558](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1558) · [functions.h:1559](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1559)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_87fc70b9849dbe57).

- [`ml\nnabla\free_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3008)

  Free Div2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_div2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1519](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1519) · [functions.h:1520](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1520)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5623847fdf52f4e7).

- [`ml\nnabla\free_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3026)

  Free Exp local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_exp_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2236](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2236) · [functions.h:2237](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2237)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d7291963c5aba664).

- [`ml\nnabla\free_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3050)

  Free Log local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_log_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2249](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2249) · [functions.h:2250](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2250)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1a15935e408397e4).

- [`ml\nnabla\free_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3074)

  Free Maximum2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_maximum2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1706](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1706) · [functions.h:1707](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1707)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_cf18be5fa3d7e2b9).

- [`ml\nnabla\free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3080)

  Free MaximumScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_maximum_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1744](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1744) · [functions.h:1745](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1745)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_be41390369c3d5c2).

- [`ml\nnabla\free_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3092)

  Free Minimum2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_minimum2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1693](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1693) · [functions.h:1694](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1694)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1237832555f3b29c).

- [`ml\nnabla\free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3098)

  Free MinimumScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_minimum_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1725](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1725) · [functions.h:1726](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1726)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_839e38b1f7bf17a5).

- [`ml\nnabla\free_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3104)

  Free Mul2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_mul2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1487](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1487) · [functions.h:1488](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1488)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_dd356a151a973a06).

- [`ml\nnabla\free_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3110)

  Free MulScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_mul_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1578) · [functions.h:1579](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1579)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_880b35d49d99e501).

- [`ml\nnabla\free_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3122)

  Free Pow2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_pow2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1538](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1538) · [functions.h:1539](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1539)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_319ff3bef1fe7167).

- [`ml\nnabla\free_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3128)

  Free PowScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_pow_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1598](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1598) · [functions.h:1599](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1599)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b216e78234a5273e).

- [`ml\nnabla\free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3140)

  Free RDivScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_r_div_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1636](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1636) · [functions.h:1637](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1637)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_50a3385bcb5319c5).

- [`ml\nnabla\free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3146)

  Free RPowScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_r_pow_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1655](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1655) · [functions.h:1656](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1656)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a859cc9c441bafff).

- [`ml\nnabla\free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3152)

  Free RSubScalar local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_r_sub_scalar_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1617](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1617) · [functions.h:1618](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1618)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_08fad4a89d68eb14).

- [`ml\nnabla\free_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3170)

  Free Round local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_round_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2295](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2295) · [functions.h:2296](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2296)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bc59c96fa6b796dc).

- [`ml\nnabla\free_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3194)

  Free Sign local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sign_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1680](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1680) · [functions.h:1681](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1681)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bda6fc2c0b3374dd).

- [`ml\nnabla\free_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3224)

  Free Sub2 local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sub2_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1468](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1468) · [functions.h:1469](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1469)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e34038c0f71440c6).

<a id="family-nn-matrix"></a>
### Матричные произведения

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2180)

  Allocate BatchMatmul local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_batch_matmul_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [batch_matmul.c:47](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/batch_matmul.c#L47) · [functions.h:2279](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2279)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2e6de29dee3316fc).

- [`ml\nnabla\exec_batch_matmul`](../../docs/core_catalog/bindings/ml.lm2#L2552)

  Exec BatchMatmul

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_batch_matmul(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2285](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2285) · [functions.h:2286](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2286)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1af3c3f7fbccb42f).

- [`ml\nnabla\free_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2924)

  Free BatchMatmul local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_batch_matmul_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2282](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2282) · [functions.h:2283](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2283)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1bfcfd49b8dc2e26).

<a id="family-nn-normalize"></a>
### Нормализация

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2186)

  Allocate BatchNormalization local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_batch_normalization_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [batch_normalization.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/batch_normalization.c#L36) · [functions.h:924](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L924)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_fa6fb2d6c48d434e).

- [`ml\nnabla\exec_batch_normalization`](../../docs/core_catalog/bindings/ml.lm2#L2558)

  Exec BatchNormalization

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_batch_normalization(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:931](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L931) · [functions.h:932](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L932)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1c38ae42c07e6d5a).

- [`ml\nnabla\free_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2930)

  Free BatchNormalization local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_batch_normalization_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:928](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L928) · [functions.h:929](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L929)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d4d217e33bee609b).

<a id="family-nn-context"></a>
### Функции и их контексты

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2342)

  Allocate MeanSubtraction local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_mean_subtraction_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mean_subtraction.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/mean_subtraction.c#L27) · [functions.h:1157](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1157)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_83381025bcfbee43).

- [`ml\nnabla\exec_mean_subtraction`](../../docs/core_catalog/bindings/ml.lm2#L2714)

  Exec MeanSubtraction

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_mean_subtraction(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mean_subtraction.c:58](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/mean_subtraction.c#L58) · [functions.h:1163](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1163)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b63a70e5b2148838).

- [`ml\nnabla\free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3086)

  Free MeanSubtraction local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_mean_subtraction_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1160](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1160) · [functions.h:1161](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1161)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_700199c3db683cfc).

<a id="family-nn-reduce"></a>
### Сведение по осям

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2486)

  Allocate Sum local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sum_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sum.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/reduction/sum.c#L36) · [functions.h:1216](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1216)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bafb130cca2e6e0b).

- [`ml\nnabla\exec_sum`](../../docs/core_catalog/bindings/ml.lm2#L2858)

  Exec Sum

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sum(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1222](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1222) · [functions.h:1223](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1223)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a05a946e247687a2).

- [`ml\nnabla\free_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3230)

  Free Sum local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sum_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:1219](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1219) · [functions.h:1220](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7ef1d0dfc98b3224).

<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.


<a id="family-nn-activation"></a>
### Функции активации

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2204)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_sigmoid_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [binary_sigmoid.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_sigmoid.c#L35) · [functions.h:3922](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3922)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_19fb4dcc0e3a0dda).

- [`ml\nnabla\allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2210)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_tanh_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [binary_tanh.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_tanh.c#L35) · [functions.h:3941](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3941)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c84735183e4303a9).

- [`ml\nnabla\allocate_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2246)

  Allocate CReLU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_crelu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crelu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/crelu.c#L38) · [functions.h:688](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_776cd883c107ccb1).

- [`ml\nnabla\allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2300)

  Allocate LeakyReLU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_leaky_relu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [leakyrelu.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/leakyrelu.c#L27) · [functions.h:592](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9c57e20451a117c5).

- [`ml\nnabla\allocate_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2390)

  Allocate PReLU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_prelu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [prelu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/prelu.c#L38) · [functions.h:727](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L727)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ffb17441094d1876).

- [`ml\nnabla\allocate_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2414)

  Allocate ReLU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_relu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [relu.c:40](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/relu.c#L40) · [functions.h:572](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_59c8d73901f148d4).

- [`ml\nnabla\allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2444)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sigmoid_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sigmoid.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/sigmoid.c#L37) · [functions.h:515](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c73ba4d6c315c569).

- [`ml\nnabla\allocate_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2504)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_tanh_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tanh.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/tanh.c#L37) · [functions.h:548](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_43c5d4ac7645850c).

- [`ml\nnabla\exec_binary_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L2576)

  Exec BinarySigmoid

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_sigmoid(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3939](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3939) · [functions.h:3940](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3940)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c87603918a2192b3).

- [`ml\nnabla\exec_binary_tanh`](../../docs/core_catalog/bindings/ml.lm2#L2582)

  Exec BinaryTanh

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_tanh(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3952](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3952) · [functions.h:3953](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3953)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_80ac6c33a35b36e1).

- [`ml\nnabla\exec_crelu`](../../docs/core_catalog/bindings/ml.lm2#L2618)

  Exec CReLU

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_crelu(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crelu.c:89](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/crelu.c#L89) · [functions.h:694](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L694)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aeb08e320766394f).

- [`ml\nnabla\exec_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L2672)

  Exec LeakyReLU

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_leaky_relu(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:598](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L598) · [functions.h:599](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1f267960f1fa1ea8).

- [`ml\nnabla\exec_prelu`](../../docs/core_catalog/bindings/ml.lm2#L2762)

  Exec PReLU

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_prelu(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:733](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L733) · [functions.h:734](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e270ea391425ce7e).

- [`ml\nnabla\exec_relu`](../../docs/core_catalog/bindings/ml.lm2#L2786)

  Exec ReLU

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_relu(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L578) · [functions.h:579](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_042a9c4f38cc5ef9).

- [`ml\nnabla\exec_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L2816)

  Exec Sigmoid

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sigmoid(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:533](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L533) · [functions.h:534](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6930e6513f04ad28).

- [`ml\nnabla\exec_tanh`](../../docs/core_catalog/bindings/ml.lm2#L2876)

  Exec Tanh

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_tanh(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:559](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L559) · [functions.h:560](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e39505f7d633c434).

- [`ml\nnabla\free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2948)

  Free BinarySigmoid local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_sigmoid_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3936](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3936) · [functions.h:3937](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3937)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1f2865b968cc3bee).

- [`ml\nnabla\free_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2954)

  Free BinaryTanh local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_tanh_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3949](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3949) · [functions.h:3950](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3950)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5ecad27a81a689f9).

- [`ml\nnabla\free_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2990)

  Free CReLU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_crelu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:691](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L691) · [functions.h:692](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_0aea2e13a9fc07a1).

- [`ml\nnabla\free_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3044)

  Free LeakyReLU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_leaky_relu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:595](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L595) · [functions.h:596](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5fdf4b1547ba3f2c).

- [`ml\nnabla\free_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3134)

  Free PReLU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_prelu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:730](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L730) · [functions.h:731](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_af0b10a3866a2e3e).

- [`ml\nnabla\free_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3158)

  Free ReLU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_relu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L575) · [functions.h:576](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_4bfb250ef919b4d7).

- [`ml\nnabla\free_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3188)

  Free Sigmoid local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sigmoid_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:530](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L530) · [functions.h:531](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d02eb93e3da8ffd8).

- [`ml\nnabla\free_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3248)

  Free Tanh local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_tanh_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:556](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L556) · [functions.h:557](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7da2eec1b6672d88).

<a id="family-nn-context-2"></a>
### Функции и их контексты

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2228)

  Allocate CELU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_celu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [celu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/celu.c#L38) · [functions.h:708](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_27736f5621e9abb5).

- [`ml\nnabla\allocate_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2276)

  Allocate ELU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_elu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:649](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L649) · [functions.h:650](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6931f941e795126e).

- [`ml\nnabla\allocate_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2432)

  Allocate SELU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_selu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:669](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L669) · [functions.h:670](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L670)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_cf88b6116eb48b2e).

- [`ml\nnabla\allocate_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2498)

  @}

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_swish_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [swish.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/swish.c#L37) · [functions.h:535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aaae92efb48a9079).

- [`ml\nnabla\exec_celu`](../../docs/core_catalog/bindings/ml.lm2#L2600)

  Exec CELU

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_celu(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [celu.c:88](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/celu.c#L88) · [functions.h:714](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b3f07a8d2e83b1a3).

- [`ml\nnabla\exec_elu`](../../docs/core_catalog/bindings/ml.lm2#L2648)

  Exec ELU

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_elu(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:655](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L655) · [functions.h:656](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L656)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_553420b88ae17257).

- [`ml\nnabla\exec_selu`](../../docs/core_catalog/bindings/ml.lm2#L2804)

  Exec SELU

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_selu(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:675](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L675) · [functions.h:676](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L676)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6ed9bef827618b00).

- [`ml\nnabla\exec_swish`](../../docs/core_catalog/bindings/ml.lm2#L2870)

  Exec Swish

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_swish(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:546](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L546) · [functions.h:547](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1604ca3d7fa0b3d0).

- [`ml\nnabla\free_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2972)

  Free CELU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_celu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:711](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L711) · [functions.h:712](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L712)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aa7c9fe455e88bd6).

- [`ml\nnabla\free_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3020)

  Free ELU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_elu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:652](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L652) · [functions.h:653](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_870ffe1ed0e4599d).

- [`ml\nnabla\free_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3176)

  Free SELU local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_selu_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:672](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L672) · [functions.h:673](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_28ed0a7a4c290114).

- [`ml\nnabla\free_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3242)

  Free Swish local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_swish_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:543](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L543) · [functions.h:544](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L544)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6b507c0e0df03c51).

<a id="family-nn-normalize-2"></a>
### Нормализация

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2462)

  Allocate Softmax local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_softmax_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:611](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L611) · [functions.h:612](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_dd58b140fae6efa8).

- [`ml\nnabla\exec_softmax`](../../docs/core_catalog/bindings/ml.lm2#L2834)

  Exec Softmax

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_softmax(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:617](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L617) · [functions.h:618](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_37a9350ce8f5a4e4).

- [`ml\nnabla\free_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3206)

  Free Softmax local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_softmax_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:614](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L614) · [functions.h:615](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_86062892295d5564).

<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2174)

  Allocate AveragePooling local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_average_pooling_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:416](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L416) · [functions.h:417](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_94cb100905f18b80).

- [`ml\nnabla\allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2198)

  Allocate BinaryConnectConvolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_connect_convolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3991](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3991) · [functions.h:3993](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3993)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e2e3bb43d74776db).

- [`ml\nnabla\allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2222)

  Allocate BinaryWeightConvolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_weight_convolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:4038](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4038) · [functions.h:4040](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4040)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_da2acd6ad9615584).

- [`ml\nnabla\allocate_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2240)

  Allocate Convolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_convolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:204](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L204) · [functions.h:205](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c801c84e1c7dd0a9).

- [`ml\nnabla\allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2252)

  Allocate Deconvolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_deconvolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [deconvolution.c:51](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/neural_network/deconvolution.c#L51) · [functions.h:303](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d3a6651e9f76a17c).

- [`ml\nnabla\allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2258)

  Allocate DepthwiseConvolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_depthwise_convolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:277](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L277) · [functions.h:279](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b6599fcf28bc6a07).

- [`ml\nnabla\allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2324)

  Allocate MaxPooling local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_max_pooling_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:392](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L392) · [functions.h:393](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6219b501b40f60ee).

- [`ml\nnabla\allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2492)

  Allocate SumPooling local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_sum_pooling_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:453](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L453) · [functions.h:454](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_70a43997e00a24a6).

- [`ml\nnabla\allocate_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2516)

  Allocate Unpooling local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_unpooling_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:473](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L473) · [functions.h:474](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1fd3b66a0b72e0d0).

- [`ml\nnabla\exec_average_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2546)

  Exec AveragePooling

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_average_pooling(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:422](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L422) · [functions.h:423](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1c74c741a4cf3ecb).

- [`ml\nnabla\exec_binary_connect_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2570)

  Exec BinaryConnectConvolution

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_connect_convolution(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3999](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3999) · [functions.h:4000](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4000)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_db6daca4fa240ad8).

- [`ml\nnabla\exec_binary_weight_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2594)

  Exec BinaryWeightConvolution

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_weight_convolution(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:4046](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4046) · [functions.h:4047](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4047)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e9f270b5743180a7).

- [`ml\nnabla\exec_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2612)

  Exec Convolution

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_convolution(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:210](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L210) · [functions.h:211](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_02ccca4aec0d4641).

- [`ml\nnabla\exec_deconvolution`](../../docs/core_catalog/bindings/ml.lm2#L2624)

  Exec Deconvolution

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_deconvolution(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:309](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L309) · [functions.h:310](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_22428a19631acee5).

- [`ml\nnabla\exec_depthwise_convolution`](../../docs/core_catalog/bindings/ml.lm2#L2630)

  Exec DepthwiseConvolution

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_depthwise_convolution(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:284](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L284) · [functions.h:285](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f4615defc46f9b8a).

- [`ml\nnabla\exec_max_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2696)

  Exec MaxPooling

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_max_pooling(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:398](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L398) · [functions.h:399](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b530a8ad3d9cbf62).

- [`ml\nnabla\exec_sum_pooling`](../../docs/core_catalog/bindings/ml.lm2#L2864)

  Exec SumPooling

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_sum_pooling(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:459](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L459) · [functions.h:460](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_db7231f3c9d87072).

- [`ml\nnabla\exec_unpooling`](../../docs/core_catalog/bindings/ml.lm2#L2888)

  Exec Unpooling

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_unpooling(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:479](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L479) · [functions.h:480](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d9343089e08687dd).

- [`ml\nnabla\free_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2918)

  Free AveragePooling local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_average_pooling_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:419](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L419) · [functions.h:420](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2353530d2f62e9c9).

- [`ml\nnabla\free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2942)

  Free BinaryConnectConvolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_connect_convolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3995](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3995) · [functions.h:3997](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3997)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f026de18208aed2d).

- [`ml\nnabla\free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2966)

  Free BinaryWeightConvolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_weight_convolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:4042](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4042) · [functions.h:4044](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_4b3d2f16b774a84b).

- [`ml\nnabla\free_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2984)

  Free Convolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_convolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:207](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L207) · [functions.h:208](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9d2e1539bfc71796).

- [`ml\nnabla\free_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2996)

  Free Deconvolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_deconvolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:306](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L306) · [functions.h:307](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_82f07069f2a35148).

- [`ml\nnabla\free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3002)

  Free DepthwiseConvolution local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_depthwise_convolution_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:281](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L281) · [functions.h:282](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d8cd9e12b8403932).

- [`ml\nnabla\free_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3068)

  Free MaxPooling local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_max_pooling_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:395](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L395) · [functions.h:396](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7a0cb2c764214d2d).

- [`ml\nnabla\free_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3236)

  Free SumPooling local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_sum_pooling_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:456](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L456) · [functions.h:457](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_7742a0cef16ba174).

- [`ml\nnabla\free_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3260)

  Free Unpooling local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_unpooling_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:476](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L476) · [functions.h:477](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_399f79d4e4e2fe49).

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `context`, `network` | Контекст выполнения и описание сети NNB. |
| `index`, `shape_index` | Индекс входа/выхода и индекс его оси; `*_size` возвращает число элементов, `*_shape` — размер указанной оси. |
| `f`, `type`, `allocate_local_context` | Объект функции, её тип и callback создания локального состояния для регистрации операции. |
| `user_malloc`, `user_free` | Callback выделения и освобождения памяти переменных runtime. |

- [`ml\nnabla\rt_add_callback`](../../docs/core_catalog/bindings/ml.lm2#L1952)

  Add callback function to runtime context.

  **Результат:** `rt_return_value_t`

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_add_callback(context := input_context; type := input_type; allocate_local_context := input_allocate_local_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:159](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L159) · [runtime.h:164](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_0cbb6064365e6d3c).

- [`ml\nnabla\allocate_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2168)

  Allocate Affine local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_affine_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [affine.c:26](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/neural_network/affine/affine.c#L26) · [functions.h:106](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2c27f6f45e1ca536).

- [`ml\nnabla\allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2192)

  Allocate BinaryConnectAffine local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_connect_affine_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [binary_connect_affine.c:24](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_connect_affine.c#L24) · [functions.h:3966](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3966)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_1ee0eaf67601c714).

- [`ml\nnabla\allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2216)

  Allocate BinaryWeightAffine local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_binary_weight_affine_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [binary_weight_affine.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_weight_affine.c#L25) · [functions.h:4013](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4013)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_9b1aee2d1821ef7f).

- [`ml\nnabla\allocate_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2270)

  Allocate Dropout local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\allocate_dropout_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dropout.c:33](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/stochasticity/dropout.c#L33) · [functions.h:3347](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3347)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aa03fb2f4583d043).

- [`ml\nnabla\exec_affine`](../../docs/core_catalog/bindings/ml.lm2#L2540)

  Exec Affine

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_affine(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:112](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L112) · [functions.h:113](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_0a5ae4b46a0a9063).

- [`ml\nnabla\exec_binary_connect_affine`](../../docs/core_catalog/bindings/ml.lm2#L2564)

  Exec BinaryConnectAffine

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_connect_affine(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3973](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3973) · [functions.h:3974](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3974)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c7ea6674a7229b3b).

- [`ml\nnabla\exec_binary_weight_affine`](../../docs/core_catalog/bindings/ml.lm2#L2588)

  Exec BinaryWeightAffine

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_binary_weight_affine(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:4020](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4020) · [functions.h:4021](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4021)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e7e3a6fbbb715b27).

- [`ml\nnabla\exec_dropout`](../../docs/core_catalog/bindings/ml.lm2#L2642)

  Exec Dropout

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_dropout(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3353](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3353) · [functions.h:3354](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3354)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f861907d1a7d3a43).

- [`ml\nnabla\free_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2912)

  Free Affine local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_affine_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:109](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L109) · [functions.h:110](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_e08d11b10c30164e).

- [`ml\nnabla\free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2936)

  Free BinaryConnectAffine local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_connect_affine_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3970](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3970) · [functions.h:3971](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3971)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ab8a604b82a2efcc).

- [`ml\nnabla\free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L2960)

  Free BinaryWeightAffine local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_binary_weight_affine_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:4017](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4017) · [functions.h:4018](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4018)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ed052ea6117ec483).

- [`ml\nnabla\free_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L3014)

  Free Dropout local context

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\free_dropout_local_context(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:3350](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3350) · [functions.h:3351](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3351)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_68eb6829d1eec359).

- [`ml\nnabla\rt_allocate_context`](../../docs/core_catalog/bindings/ml.lm2#L2132)

  Create runtime context. In this function only allocates runtime context. You must initialize context with `rt_initialize_context`

  **Результат:** `rt_return_value_t`

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_allocate_context(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:151](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L151) · [runtime.h:157](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a053ee6d3dfef8cb).

- [`ml\nnabla\rt_c_runtime_version`](../../docs/core_catalog/bindings/ml.lm2#L2098)

  return c runtime version string

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_c_runtime_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:316](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L316) · [runtime.h:317](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_32da5c15bfc12106).

- [`ml\nnabla\rt_forward`](../../docs/core_catalog/bindings/ml.lm2#L1906)

  Execute feed forward calculation.

  **Результат:** `rt_return_value_t`

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_forward(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:292](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L292) · [runtime.h:295](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_6fd75676788467ad).

- [`ml\nnabla\rt_free_context`](../../docs/core_catalog/bindings/ml.lm2#L2139)

  Free context.

  **Результат:** `rt_return_value_t`

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_free_context(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:205](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L205) · [runtime.h:208](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_abc7864c9fbe511f).

- [`ml\nnabla\rt_initialize_context`](../../docs/core_catalog/bindings/ml.lm2#L1981)

  Initialize runtime context with parsing `nn_network_t`. Initialize all functions in context and prepare forward calculation.

  **Результат:** `rt_return_value_t`

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_initialize_context(context := input_context; network := input_network)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:169](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L169) · [runtime.h:202](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_995b1cfa76d1d63b).

- [`ml\nnabla\rt_input_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2032)

  Get input buffer at index NOTE: This function may use for debug purpose.

  **Результат:** pointer

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_buffer(context := input_context; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:235](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L235) · [runtime.h:240](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_2808dfbd7aa994bd).

- [`ml\nnabla\rt_input_dimension`](../../docs/core_catalog/bindings/ml.lm2#L1995)

  Get dimension of input data at index

  **Результат:** Dimension size

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_dimension(context := input_context; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:221](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L221) · [runtime.h:225](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_04972c92424587f8).

- [`ml\nnabla\rt_input_shape`](../../docs/core_catalog/bindings/ml.lm2#L2079)

  Shape size at shape_index.

  **Результат:** Size

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_shape(context := input_context; index := input_index; shape_index := input_shape_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:227](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L227) · [runtime.h:232](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_f458dc82f69b2b94).

- [`ml\nnabla\rt_input_size`](../../docs/core_catalog/bindings/ml.lm2#L2003)

  Size of input data at index

  **Результат:** Size of data

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_size(context := input_context; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:215](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L215) · [runtime.h:219](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8687f6f531099ef7).

- [`ml\nnabla\rt_input_variable`](../../docs/core_catalog/bindings/ml.lm2#L2054)

  Get input variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on. NOTE: This function may use for debug purpose.

  **Результат:** pointer to variable description.

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_input_variable(context := input_context; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:274](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L274) · [runtime.h:281](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_b5bcd6010ee364d7).

- [`ml\nnabla\rt_nnabla_version`](../../docs/core_catalog/bindings/ml.lm2#L2104)

  return nnabla version string

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_nnabla_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:313](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L313) · [runtime.h:314](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_13c3614275336dfe).

- [`ml\nnabla\rt_nnb_revision`](../../docs/core_catalog/bindings/ml.lm2#L2110)

  return nnb revision

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_nnb_revision()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:322](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L322) · [runtime.h:323](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bc04d706a56fdb1a).

- [`ml\nnabla\rt_nnb_version`](../../docs/core_catalog/bindings/ml.lm2#L2119)

  return nnb version number

  **Пример LMX:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_nnb_version()
  ```

  Source-grounded example from the component help. Expected result: 3. Execution: NOT_RUN.

  Источник: [runtime.h:319](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L319) · [runtime.h:320](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ba13fbc7a4db6d45).

- [`ml\nnabla\rt_num_of_input`](../../docs/core_catalog/bindings/ml.lm2#L1917)

  Get number of network inputs.

  **Результат:** Number of inputs

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_num_of_input(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:210](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L210) · [runtime.h:213](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_94f0e8bd75b127bf).

- [`ml\nnabla\rt_num_of_output`](../../docs/core_catalog/bindings/ml.lm2#L1924)

  Get number of network outputs.

  **Результат:** Number of outputs

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_num_of_output(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:242](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L242) · [runtime.h:245](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_26cec71d738841ee).

- [`ml\nnabla\rt_output_buffer`](../../docs/core_catalog/bindings/ml.lm2#L2040)

  Get output buffer at index NOTE: This function may use for debug purpose.

  **Результат:** pointer

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_buffer(context := input_context; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:267](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L267) · [runtime.h:272](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_971e85d3d56dbe3c).

- [`ml\nnabla\rt_output_dimension`](../../docs/core_catalog/bindings/ml.lm2#L2011)

  Get dimension of output data at index

  **Результат:** Dimension size

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_dimension(context := input_context; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:253](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L253) · [runtime.h:257](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_a987b954dca43e9b).

- [`ml\nnabla\rt_output_shape`](../../docs/core_catalog/bindings/ml.lm2#L2088)

  Shape size at shape_index.

  **Результат:** Size

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_shape(context := input_context; index := input_index; shape_index := input_shape_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:259](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L259) · [runtime.h:264](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_833c153b1de6df78).

- [`ml\nnabla\rt_output_size`](../../docs/core_catalog/bindings/ml.lm2#L2019)

  Size of output data at index

  **Результат:** Size of data

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_size(context := input_context; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:247](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L247) · [runtime.h:251](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_28f5bf46de8a0dfb).

- [`ml\nnabla\rt_output_variable`](../../docs/core_catalog/bindings/ml.lm2#L2063)

  Get output variable description at index This function obtains variable description such as data type, floating point position(e.g.0.5 means fp=1), and so on. NOTE: This function may use for debug purpose.

  **Результат:** pointer to variable description.

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_output_variable(context := input_context; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:283](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L283) · [runtime.h:290](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_ca20214b674c778e).

- [`ml\nnabla\rt_set_free`](../../docs/core_catalog/bindings/ml.lm2#L1888)

  user set free func.

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_set_free(user_free := input_user_free)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:309](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L309) · [runtime.h:311](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_8553347ed4ad0f7f).

- [`ml\nnabla\rt_set_malloc`](../../docs/core_catalog/bindings/ml.lm2#L1872)

  user set malloc func.

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_set_malloc(user_malloc := input_user_malloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:305](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L305) · [runtime.h:307](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_c43222506a7d1d2f).

- [`ml\nnabla\rt_set_variable_free`](../../docs/core_catalog/bindings/ml.lm2#L1894)

  user set variable free func.

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_set_variable_free(user_free := input_user_free)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:301](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L301) · [runtime.h:303](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_d6bb4ddce729a7a3).

- [`ml\nnabla\rt_set_variable_malloc`](../../docs/core_catalog/bindings/ml.lm2#L1878)

  user set variable malloc func.

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\rt_set_variable_malloc(user_malloc := input_user_malloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [runtime.h:297](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L297) · [runtime.h:299](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_dd8fe2de86e79c30).

<a id="example-capi_ba13fbc7a4db6d45"></a>
### Пример: `ml\nnabla\rt_nnb_version`

Чтение ожидаемой версии бинарного формата перед приёмом сериализованной сети.

```lm2
Examples:
    usage:
        return: c.lmx_nnabla_c_runtime_nnabla_c_runtime_readonly_int_dc717f0d8f
        run:
            return: ml\nnabla\rt_nnb_version()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_nnabla_c_runtime_nnabla_c_runtime\Examples\usage\run()
```

Условия этого примера:

- This fixed expected value applies to the retained runtime snapshot, whose NN_BINARY_FORMAT_VERSION is 3; it is not a claim about future releases.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-utilities"></a>
## Параметры и служебные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память. |
| `data`, `size` | Буфер сериализованной сети и его размер в байтах для чтения/проверки NNB. |

- [`ml\nnabla\exec_flip`](../../docs/core_catalog/bindings/ml.lm2#L2660)

  Exec Flip

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_flip(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2720](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2720) · [functions.h:2721](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2721)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_aef941bbf596908e).

- [`ml\nnabla\exec_identity`](../../docs/core_catalog/bindings/ml.lm2#L2666)

  Exec Identity

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_identity(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2265](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2265) · [functions.h:2266](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2266)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_3028934063a2c1c5).

- [`ml\nnabla\exec_matrix_diag`](../../docs/core_catalog/bindings/ml.lm2#L2684)

  Exec MatrixDiag

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_matrix_diag(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2822](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2822) · [functions.h:2823](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2823)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_5e1738fc705217f3).

- [`ml\nnabla\exec_matrix_diag_part`](../../docs/core_catalog/bindings/ml.lm2#L2690)

  Exec MatrixDiagPart

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_matrix_diag_part(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2835](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2835) · [functions.h:2836](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2836)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_426f22462c2d059c).

- [`ml\nnabla\exec_pad`](../../docs/core_catalog/bindings/ml.lm2#L2744)

  Exec Pad

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_pad(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2606](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2606) · [functions.h:2607](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2607)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_4d1bf3072e26bec3).

- [`ml\nnabla\exec_shift`](../../docs/core_catalog/bindings/ml.lm2#L2810)

  Exec Shift

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\exec_shift(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [functions.h:2747](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2747) · [functions.h:2748](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2748)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_04792bd241baacfe).

- [`ml\nnabla\lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/ml.lm2#L1936)

  **Форма вызова:**

  ```lm2
  ml\nnabla\nnabla_c_runtime\lmx_nnabla_validate_nnb(data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_nnabla_nnb.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include/lmx_nnabla_nnb.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#method-capi_bf6ef0a2670a7b10).

[Все группы операторов](../operators.ru.md)
