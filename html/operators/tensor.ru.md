# Тензоры

Тензоры — библиотеки mint и utensil.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `tensor`.

Тензор сочетает массив значений с формой. Перед операцией проверьте размеры осей и выберите нужное действие: поэлементную арифметику, матричное умножение или свёртку по оси. Операции модели дополнительно используют параметры слоёв и промежуточное состояние.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| mint | [Справка](../../docs/core_catalog/bindings/tensors_mint.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/tensor.lm2#L5) | Компактная реализация тензоров и исполнения нейронных сетей. |
| utensil | [Справка](../../docs/core_catalog/bindings/tensors_utensil.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/tensor.lm2#L931) | Тензорные операции и утилиты нейронных сетей. |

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

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L2120)

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_metal_ctx()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [utensil.h:887](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L887)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_91e37f5c9f132766).

- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L1656)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_to_device(t := input_t; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:965](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L965) · [utensil.h:965](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_67a6f7bf3b9345ba).

- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L2576)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_sync_gpu(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:959](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L959) · [utensil.h:959](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L959)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_f86d061c889c1f2e).

- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L2567)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_sync_cpu(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:944](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L944) · [utensil.h:944](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L944)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_16a0c5871a4194d9).

- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L2546)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_retain(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1052](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1052) · [utensil.h:1052](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1052)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e856da260d74f016).

- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1026)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_alloc(ndim := input_ndim; dim := input_dim; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:993](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L993) · [utensil.h:993](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L993)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_59c8723362d40f5e).

- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L2537)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_clone(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1027](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1027) · [utensil.h:1027](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1027)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8dbff3b9f9b59fd7).

- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L2558)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_free(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1035](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1035) · [utensil.h:1035](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1035)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_14e57780f153cdb9).

- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1008)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_from_data(ndim := input_ndim; dim := input_dim; data := input_data; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1020](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1020) · [utensil.h:1020](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1020)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9c43ada477b4cb96).

- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1077)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_linear_alloc(in := input_in; out := input_out; bias := input_bias; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1330](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1330) · [utensil.h:1330](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c3b73b76ae911add).

- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L2276)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_linear_free(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1385](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1385) · [utensil.h:1385](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1385)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_11f1a742d3eaf85c).

- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L988)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_shape_new(ndim := input_ndim; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:932](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L932) · [utensil.h:932](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L932)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_dcdb4f3d7d3283e1).

<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Исходный тензор либо массив из `num_inputs` тензоров объединения. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Число осей и размеры новой формы; reshape сохраняет число элементов. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Выбранные оси, их число, границы и шаги среза. |
| `target_height`, `target_width`, `splits`, `n_split` | Размер изображения после resize либо длины частей и их число при split. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L972)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_index(s := input_s; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:938](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L938) · [utensil.h:938](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L938)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_14388960473b2af6).

- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1706)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_view(t := input_t; ndim := input_ndim; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1054](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1054) · [utensil.h:1054](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_28e70ff3070ea79c).

- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L589)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Concatenate several tensors at a certain axis

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_concat(inputs := input_inputs; num_inputs := input_num_inputs; axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:229](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L229) · [mint.h:230](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_cb788388ea32c9f6).

- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L260)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Resize image to a certain target using bilinear interpolation

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_image_resize(t := input_t; target_height := input_target_height; target_width := input_target_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:242](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L242) · [mint.h:243](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_790bfbde82b171bc).

- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L434)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Main permute function that selects the appropriate implementation

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_permute_dims(t := input_t; dims := input_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:2659](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2659) · [mint.h:312](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_eb0c11df479e7466).

- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L473)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Reshape tensor in-place. The old and new shape should be compatible.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_reshape_inplace(t := input_t; new_shape := input_new_shape; new_ndim := input_new_ndim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:315](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L315) · [mint.h:316](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_73d23ad378630020).

- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L499)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Tensor slice

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_slice(t := input_t; starts := input_starts; ends := input_ends; axes := input_axes; steps := input_steps; num_axes := input_num_axes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:318](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L318) · [mint.h:319](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_ad9ec8914531a3dc).

- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L347)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Split tensor into `n_split` parts

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_split(t := input_t; axis := input_axis; splits := input_splits; n_split := input_n_split; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:321](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L321) · [mint.h:322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_33e9a4129d882ff6).

- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L787)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Squeeze tensor at given axis

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_squeeze_inplace(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:326](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L326) · [mint.h:327](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_62863910810296d9).

- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L134)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Unsqueeze at given axis

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_unsqueeze_inplace(t := input_t; axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:324](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L324) · [mint.h:325](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2c4717a9147186af).

- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L1722)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_reshape(t := input_t; ndim := input_ndim; dims := input_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1067](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1067) · [utensil.h:1067](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1067)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_37b2071d37fb5f49).

- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L1757)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_transpose(t := input_t; dim0 := input_dim0; dim1 := input_dim1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1073](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1073) · [utensil.h:1073](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1073)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9f400dfdb6cb70cf).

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

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1623)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_unary(a := input_a; kern := input_kern; fn := input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1167](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1167) · [utensil.h:1167](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1167)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2b46ff4a774d494d).

- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L1916)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_binary(a := input_a; b := input_b; kern := input_kern; fn := input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1182](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1182) · [utensil.h:1182](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1182)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_085c65e734954d94).

- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1672)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_scale(a := input_a; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1213) · [utensil.h:1213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1213)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_baa56d9d476e3853).

- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1935)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_add(out := input_out; a := input_a; b := input_b; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1155](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1155) · [utensil.h:1155](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1155)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e871f22b6286960e).

- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1947)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_div(out := input_out; a := input_a; b := input_b; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1164](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1164) · [utensil.h:1164](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1164)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4fd522c4c1c363b1).

- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1988)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_exp(out := input_out; a := input_a; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1134](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1134) · [utensil.h:1134](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6dd67b0735212499).

- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1959)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_mul(out := input_out; a := input_a; b := input_b; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1161](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1161) · [utensil.h:1161](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1161)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_02ce32afc8026286).

- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2021)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_neg(out := input_out; a := input_a; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1131](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1131) · [utensil.h:1131](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1131)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_267b0ee571ca14e8).

- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1971)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_sub(out := input_out; a := input_a; b := input_b; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1158](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1158) · [utensil.h:1158](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1158)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6f1f2850407cd481).

- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L640)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise addition

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_add(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:220](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L220) · [mint.h:221](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_fc09cdc183d52517).

- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L652)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise division

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_div(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:235](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L235) · [mint.h:236](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_68f8dd7124abbc89).

- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L623)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise exponentiation

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_exp(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:237](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L237) · [mint.h:238](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_4587ad6c4485d03e).

- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L416)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Standardize tensor RGB image. Both mu and std must have 3 elements.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_image_standardize(t := input_t; mu := input_mu; std := input_std)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:245](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L245) · [mint.h:246](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_1a1fc643fdb3f324).

- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L182)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Local response norm, as introduced in AlexNet paper

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_local_response_norm(t := input_t; size := input_size; alpha := input_alpha; beta := input_beta; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:252](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L252) · [mint.h:253](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_b29a051fc5257f8b).

- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L676)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise multiplication

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_mul(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:266](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L266) · [mint.h:267](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_450a7a5d21c3a3c2).

- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L688)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Element-wise subtraction

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_sub(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:277](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L277) · [mint.h:278](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_1fa233b5800a3352).

- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L703)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Clone a tensor. The new tensor will manage its own memory region for its data.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_clone(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:297](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L297) · [mint.h:299](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_62bcc0a0d156c544).

- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L718)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Get the number of elements of a tensor

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_count_element(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:300](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L300) · [mint.h:301](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8ec8ab463f0558b0).

- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L754)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Helper function to print tensor summary

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_debug_info(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:302](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L302) · [mint.h:303](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_d3f80f258667dbd9).

- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L454)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  This function pads a tensor with up to 4 dimensions.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_pad(t := input_t; pads := input_pads; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:2264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2264) · [mint.h:310](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_545a72391594ef55).

- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L776)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Print tensor content representation

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_print(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:313](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L313) · [mint.h:314](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_927be6f2cd9bff60).

- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L100)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Upsample 4D tensor (NCHW, a batch of images). The scaling mode 0: nearest, 1: bilinear.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_upsample(input := input_input; x_scale := input_x_scale; y_scale := input_y_scale; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L281) · [mint.h:283](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3836ad0fea24b776).

- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L2442)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_add(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1209](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1209) · [utensil.h:1209](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1209)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_52be36968b5e4ae4).

- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L2452)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_div(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1212](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1212) · [utensil.h:1212](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_45efe6caa18951e8).

- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L2364)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_exp(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1202](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1202) · [utensil.h:1202](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1202)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_f00218bf6cf6b71e).

- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L2472)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_mul(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1211](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1211) · [utensil.h:1211](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1211)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c7ddaab11bb2a9e5).

- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L2391)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_neg(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1201) · [utensil.h:1201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1201)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_09ef332fb7fb77ea).

- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L2482)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_sub(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1210](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1210) · [utensil.h:1210](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1210)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cc64f09763cab961).

<a id="example-capi_8ec8ab463f0558b0"></a>
#### Шаблон вызова: `tensor\mt_tensor_count_element`

Подсчёт элементов CPU-тензора формы [2,3,4].

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.mt_tensor: t
        return: int
        run:
            return: tensor\mt_tensor_count_element(t := t)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `t` | A live CPU mt_tensor with ndim=3, shape=[2,3,4] and valid fixture-owned tensor storage. |

Условия этого примера:

- Build the actual CPU implementation once with MT_IMPLEMENTATION; a declaration-only include is insufficient.
- Use nonnegative dimensions whose product fits int; this fixture does not invoke GPU stubs.
- The fixture owns the tensor and frees it using mint's matching allocator API after the count.

Проверка ожидает нативный результат: `24`.

[Пример LMX](../../docs/core_catalog/bindings/tensors_mint.help.lm2#L50) · [Проверка LMX](../../docs/core_catalog/bindings/tensors_mint.help.lm2#L63)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-nn-matrix"></a>
### Матричные произведения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Две матрицы; число столбцов первой после транспонирования равно числу строк второй. |
| `ta`, `tb` | Признаки транспонирования операндов перед умножением. |
| `m`, `n`, `k`, `c` | В `gemm` результат `c` имеет размер m×n, внутренняя размерность произведения — k. |

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensor.lm2#L956)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\gemm(a := input_a; b := input_b; c := input_c; m := input_m; n := input_n; k := input_k; ta := input_ta; tb := input_tb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1235](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1235) · [utensil.h:1235](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1235)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0b91f3608b77d01b).

- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L664)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Matrix multiplication. Both a and b must have 2 dimensions.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_matmul(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:255](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L255) · [mint.h:256](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_0a4443a4477ca02f).

- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L2462)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_matmul(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1250](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1250) · [utensil.h:1250](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1250)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e277d14a04d4b4e4).

- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L1896)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_matmul_t(a := input_a; b := input_b; ta := input_ta; tb := input_tb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1301](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1301) · [utensil.h:1301](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1301)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_adbce6f8dc6ef61d).

<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `model`, `name` | Модель и имя нужного входа/выхода. |
| `x`, `t`, `w`, `b` | Входной тензор, веса и bias; affine вычисляет матричное произведение и прибавляет bias по выходным координатам. |
| `l`, `cache`, `training` | Слой, сохраняемые промежуточные значения и режим обучения. |
| `callbak`, `data`, `kind` | Callback пользовательского слоя, его данные и вид операции. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L822)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Affine transformation, i.e., matmul(x, w) + b. Tensor b needs to have one dimension with length of matmul result's trailing dimension. The addition operation will broadcast b along matmul(x, w)'s first dimension.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_affine(x := input_x; w := input_w; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:222](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L222) · [mint.h:225](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_f23a2c432d8b3834).

- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L598)

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_layer_debug_info(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:392](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_ec3cfd4dd518c4ef).

- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L23)

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_layer_kind_to_string(kind := input_kind)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:391](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_6d1b16293d2ef2f6).

- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L35)

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_model_get_output(model := input_model; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:383](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8f68a748d7ba8213).

- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L61)

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_model_run(model := input_model; callbak := input_callbak; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:384](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_40288704a13c54d4).

- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L48)

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_model_set_input(model := input_model; name := input_name; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:388](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_12add7468f0c2c38).

- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1259)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  stats and updates running_mean/running_var (EMA); training=false normalises with the running stats instead (eval/inference), matching nn.BatchNorm2d.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_batchnorm2d_forward(l := input_l; x := input_x; training := input_training; cache := input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2389](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2389) · [utensil.h:2392](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2392)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_1b32303707fde3df).

<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `t`, `axis` | Тензор и ось сведения. |
| `keep_dims` | Сохраняет сведённую ось с размером 1. |
| `reduce_op`, `init_val` | Callback объединения двух значений и начальное значение накопителя. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L202)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Find maximum values along dimensions

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_max(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:260](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L260) · [mint.h:261](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_e14346718031e20b).

- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L215)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Find mean values along dimensions

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_mean(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:262](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L262) · [mint.h:263](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_51a4568d2922a976).

- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L228)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Find minimum values along dimensions

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_min(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L264) · [mint.h:265](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_955e8c53bd63686b).

- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L158)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Generic reduce function

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_reduce(t := input_t; axis := input_axis; reduce_op := input_reduce_op; init_val := input_init_val; keep_dims := input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:268](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L268) · [mint.h:269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_f06cb40a7ade7d6a).

- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L241)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Find sum values along dimensions

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_sum(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:279](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L279) · [mint.h:280](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_abcf1e70168650a7).

<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `shape`, `ndim` | Массив размеров и число осей создаваемого тензора. |
| `value`, `values` | Общее значение заполнения или массив начальных элементов. |
| `t`, `model`, `l`, `c` | Тензор, модель, слой или cache, ресурсы которых освобождаются. |
| `dev` | Устройство размещения данных тензора. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L607)

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_model_free(model := input_model)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:382](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_84fa6a45c30c06f6).

- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L517)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Allocate tensor without value initialization

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_alloc(shape := input_shape; ndim := input_ndim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:289](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L289) · [mint.h:290](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_7b860fe894029519).

- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L549)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Allocate tensor and fill the data with a consant value

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_alloc_fill(shape := input_shape; ndim := input_ndim; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:291](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L291) · [mint.h:292](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3187fe68c01b575c).

- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L529)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Allocate tensor and fill the data with random values, ranging from 0 to 1

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_alloc_random(shape := input_shape; ndim := input_ndim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:295](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L295) · [mint.h:296](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_5b685e55776bfcfb).

- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L569)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Allocate tensor and fill the data with a specified array of values

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_alloc_values(shape := input_shape; ndim := input_ndim; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:293](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L293) · [mint.h:294](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_3f49313fce314214).

- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L765)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Free tensor

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_free(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:304](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L304) · [mint.h:305](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_71ba831c07f927f5).

- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1042)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_batchnorm2d_alloc(c := input_c; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2373](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2373) · [utensil.h:2373](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2373)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9455cd4b18870b14).

- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2159)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_batchnorm2d_cache_free(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2573](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2573) · [utensil.h:2573](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2573)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9e0f2c10238c9127).

- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2146)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_batchnorm2d_free(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2577](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2577) · [utensil.h:2577](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2577)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_92d0513e387a6138).

<a id="family-data"></a>
### Данные и сериализация

**Аргументы:** `filename` — Файл сериализованной модели для чтения либо записи указанной операцией.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L13)

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_model_load(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:381](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_a93e2069b73af6a2).

- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L839)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Load image as a tensor with shape of CxHxW. C is the number of channel, H is the image height, and W is the image width

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_tensor_load_image(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:306](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L306) · [mint.h:308](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2e17e0f214a978b2).

<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `d`, `dev` | Состояние LayerNorm, размер последней оси и устройство хранения параметров. |
| `x`, `cache`, `c` | Входной тензор и cache статистики для последующего backward; `cache_free` освобождает его. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1057)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_layernorm_alloc(d := input_d; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1430](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1430) · [utensil.h:1430](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1430)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8149f5151d020171).

- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2263)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_layernorm_cache_free(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1585](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1585) · [utensil.h:1585](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1585)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_458ae397d6beaa55).

- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1421)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_layernorm_forward(l := input_l; x := input_x; cache := input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1445](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1445) · [utensil.h:1446](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1446)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2fb3e217e8d528e9).

- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2250)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_layernorm_free(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1589](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1589) · [utensil.h:1589](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_57c2ad3a41a5a528).

<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `t`, `input` | Входной тензор; формы `_inplace` изменяют его данные. |
| `out`, `n` | Выходной массив и число элементов в low-level формах. |
| `alpha` | Наклон отрицательной части LeakyReLU. |
| `axis`, `dim` | Ось нормализации softmax либо размер последнего измерения в векторной форме. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1999)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_hardsigmoid(out := input_out; a := input_a; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1149](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1149) · [utensil.h:1149](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_865df414a4cd29bf).

- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2010)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_hardswish(out := input_out; a := input_a; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1152](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1152) · [utensil.h:1152](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1152)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2d6ff3fb9a1a2678).

- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2032)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_relu(out := input_out; a := input_a; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1143](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1143) · [utensil.h:1143](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1143)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cc68fae88512fecc).

- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2043)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_relu6(out := input_out; a := input_a; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1146](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1146) · [utensil.h:1146](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1146)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0ad7f5b083f9a609).

- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2054)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_sigmoid(out := input_out; a := input_a; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1137](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1137) · [utensil.h:1137](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1137)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0c60b894c8c18922).

- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2065)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ew_tanh(out := input_out; a := input_a; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1140](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1140) · [utensil.h:1140](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1140)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c105a1a0a4fdc4f8).

- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L78)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Leaky relu

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_leaky_relu_inplace(t := input_t; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:250](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L250) · [mint.h:251](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_9c8d1033dfe4b583).

- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L732)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Relu activation function, in-place version.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_relu_inplace(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L271) · [mint.h:272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_2fee9d9ad6b51807).

- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L743)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Sigmoid activation function, in-place version.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_sigmoid_inplace(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:273](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L273) · [mint.h:274](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_0adfb184da699e0c).

- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L118)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  softmax

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_softmax(input := input_input; axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:275](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L275) · [mint.h:276](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_629e7060c7e095e7).

- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2373)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_hardsigmoid(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1207](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1207) · [utensil.h:1207](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1207)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ba790c753ff5b3f2).

- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L2382)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_hardswish(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1208](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1208) · [utensil.h:1208](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1208)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e65bfe2bdcff6716).

- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L2400)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_relu(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1205](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1205) · [utensil.h:1205](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1205)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0311d7424c879691).

- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L2409)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_relu6(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1206](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1206) · [utensil.h:1206](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1206)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_1b06f42dcac6781d).

- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L2418)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_sigmoid(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1203](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1203) · [utensil.h:1203](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1203)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ca8baa0b3489ccb5).

- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1688)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_softmax(t := input_t; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2739](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2739) · [utensil.h:2739](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2739)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6b31a9e74566d319).

- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L2427)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_tanh(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1204](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1204) · [utensil.h:1204](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1204)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_702e99d31a2cff30).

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

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L280)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Adaptive version of average pooling. This typically allows the use of any arbitrary input size to obtain consistent size for the intermediate layer representation.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_adaptive_avg_pool_2d(x := input_x; out_h := input_out_h; out_w := input_out_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:216](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L216) · [mint.h:219](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_e7e7b4bb34eabf47).

- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L302)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Average pooling

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_avg_pool_2d(x := input_x; kernel_size := input_kernel_size; stride := input_stride; pad := input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L226) · [mint.h:227](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_8766bad795ecbff4).

- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L397)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Convolution 2d

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_convolve_2d(x := input_x; w := input_w; b := input_b; stride := input_stride; pads := input_pads; dilations := input_dilations; group := input_group)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:231](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L231) · [mint.h:232](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_6a205b43351af0cb).

- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L802)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Pooling by taking average of each channel, reducing each channel's matrix into a single value, i.e., the mean.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_global_avg_pool_2d(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:239](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L239) · [mint.h:241](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_c17d632f5a0cfc8f).

- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L324)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  This function performs 2D max pooling on a 4D input tensor (NCHW format). It slides a kernel over the input, selecting the maximum value in each of the window.

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_maxpool_2d(x := input_x; kernel_size := input_kernel_size; stride := input_stride; pads := input_pads)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:2195](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2195) · [mint.h:258](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_d437989e58b19361).

- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L1780)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  (padding counts as zero, matching PyTorch's count_include_pad=True default)

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_avgpool2d(x := input_x; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2689](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2689) · [utensil.h:2691](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2691)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_34f7cef6fb928adb).

- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L1823)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_col2im(col := input_col; N := input_N; C := input_C; H := input_H; W := input_W; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1636](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1636) · [utensil.h:1636](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1636)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ee8ebacd9ad53d8f).

- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1150)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv1d_alloc(in_c := input_in_c; out_c := input_out_c; kw := input_kw; stride := input_stride; pad := input_pad; bias := input_bias; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1676](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1676) · [utensil.h:1676](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1676)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_557e3be547b1ed3f).

- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2185)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv1d_cache_free(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1768](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1768) · [utensil.h:1768](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1768)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_0d8abb8b15a44573).

- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1299)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv1d_forward(l := input_l; x := input_x; cache := input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1684) · [utensil.h:1685](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1685)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_3eddd40cbd8da0e2).

- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2172)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv1d_free(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1772](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1772) · [utensil.h:1772](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1772)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_47ec9aefa7976e52).

- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1178)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv2d_alloc(in_c := input_in_c; out_c := input_out_c; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad; bias := input_bias; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2023](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2023) · [utensil.h:2023](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2023)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_fe64cd1b5f868859).

- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2211)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv2d_cache_free(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2196](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2196) · [utensil.h:2196](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2196)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_420418002bd240ae).

- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1339)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv2d_forward(l := input_l; x := input_x; cache := input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2032](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2032) · [utensil.h:2033](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2033)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_b77568783e1ab562).

- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2198)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv2d_free(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2201) · [utensil.h:2201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2201)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7ec4c9b337a87d2c).

- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1125)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_dwconv2d_alloc(c := input_c; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad; bias := input_bias; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2213) · [utensil.h:2213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2213)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_118ec78122f0629f).

- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2237)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_dwconv2d_cache_free(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2361](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2361) · [utensil.h:2361](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2361)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_cfc95059a5a34f0b).

- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1381)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  filter (no cross-channel mixing) -- the depthwise half of a depthwise- separable conv; follow with a 1x1 ut_conv2d for the pointwise half.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_dwconv2d_forward(l := input_l; x := input_x; cache := input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2221](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2221) · [utensil.h:2224](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2224)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_fcf75e38df77fecc).

- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L2224)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_dwconv2d_free(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2365](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2365) · [utensil.h:2365](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2365)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e9fd67eabb07f27e).

- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L2591)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  ========================================================= Pooling =========================================================

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_global_avgpool2d(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2582](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2582) · [utensil.h:2588](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2588)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_5c1951294be48454).

- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L1793)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_im2col(x := input_x; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1598](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1598) · [utensil.h:1598](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1598)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_671ce4019116b561).

- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L1876)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_maxpool2d(x := input_x; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad; cache := input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2642](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2642) · [utensil.h:2643](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2643)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e8dccb2903cea976).

- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2328)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_maxpool2d_cache_free(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2684) · [utensil.h:2684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2684)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2da7a865648580f4).

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | Состояние LSTM, размер входа/скрытого состояния и устройство. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Вход одного шага/последовательности и начальные либо предыдущие скрытое состояние и память. |
| `h_n`, `c_n`, `c_out` | Выходные конечные состояния последовательности либо новая память шага. |
| `cache`, `c` | Сохранённые промежуточные значения для backward; соответствующие `cache_free` освобождают их. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1099)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  ========================================================= LSTM ========================================================= Vanilla single-layer LSTM. The two big matmuls per step (x@W_ih, h@W_hh) go through ut_matmul, so they run on whichever device the weights/inputs are on; the gating nonlinearities and state update are a plain CPU loop, the same way conv1d/conv2d finish their bias-add and layernorm/batchnorm2d compute their statistics. Stacking layers or running bidirectionally is left to the caller — wire two ut_lstm instances together.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_lstm_alloc(in := input_in; hidden := input_hidden; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1777](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1777) · [utensil.h:1787](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1787)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_59216c3c357f44e1).

- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2302)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_lstm_cache_free(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1931](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1931) · [utensil.h:1931](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1931)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7bc12295fea6f554).

- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1548)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  cache may be NULL for an inference-only pass (no per-step gate state is kept, same as passing NULL to any other layer's _forward in this file). Returns h_seq [T,B,hidden]; writes the final state into *h_n/*c_n if given (both freshly owned tensors the caller must free).

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_lstm_forward_seq(l := input_l; x_seq := input_x_seq; h0 := input_h0; c0 := input_c0; cache := input_cache; h_n := input_h_n; c_n := input_c_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1941](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1941) · [utensil.h:1946](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1946)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_a4d096f293fd92fe).

- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L2289)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_lstm_free(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1936](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1936) · [utensil.h:1936](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1936)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_92ec5eff87bb8ad3).

- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L2315)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_lstm_seq_cache_free(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2013](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2013) · [utensil.h:2013](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2013)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9825136145cf75b9).

- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1574)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  state into *c_out:[B,hidden] (required; caller owns the returned tensor and typically feeds it back in as c_prev on the next step).

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_lstm_step(l := input_l; x := input_x; h_prev := input_h_prev; c_prev := input_c_prev; c_out := input_c_out; cache := input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1801](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1801) · [utensil.h:1804](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1804)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8122b140bc2822c5).

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `l` | Линейный слой с матрицей весов и bias. |
| `x` | Входной тензор с последним размером, равным числу входов слоя; результат имеет число выходов слоя. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1438)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  out = x @ W + bias

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_linear_forward(l := input_l; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1337](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1337) · [utensil.h:1339](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1339)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8f9847aea7bbb0c2).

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

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L2524)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_mse(pred := input_pred; target := input_target; grad_in := input_grad_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2808](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2808) · [utensil.h:2808](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2808)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_39f1c95ba963d9cb).

- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L369)

  **Профиль нативной сборки:**

  - Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
  - Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

  Perform instance normalization

  **Форма вызова:**

  ```lm2
  tensor\mint\mt_instance_normalize(t := input_t; scale := input_scale; b := input_b; epsilon := input_epsilon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mint.h:247](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L247) · [mint.h:248](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_mint.md#method-capi_5ddf7975f330e3f5).

- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L2111)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_adam_alloc(params := input_params; n := input_n; lr := input_lr; beta1 := input_beta1; beta2 := input_beta2; eps := input_eps; wd := input_wd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2879](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2879) · [utensil.h:2879](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2879)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_e73600adbdf136ec).

- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L2133)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_adam_free(o := input_o)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2924](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2924) · [utensil.h:2924](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2924)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_aa9ef598a469c5a3).

- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1215)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_adam_step(o := input_o; clip := input_clip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2898](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2898) · [utensil.h:2898](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2898)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9e39a0f2c0dd62a4).

- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1852)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_avgpool2d_backward(grad_out := input_grad_out; N := input_N; C := input_C; H := input_H; W := input_W; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2713](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2713) · [utensil.h:2713](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2713)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4da17210055bc61b).

- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1237)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_batchnorm2d_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2497](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2497) · [utensil.h:2497](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2497)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_95f7ded0bddf847a).

- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1281)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv1d_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1723](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1723) · [utensil.h:1723](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1723)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_8b44ac173c4d995f).

- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1321)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_conv2d_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2110](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2110) · [utensil.h:2110](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2110)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_502e0fcc8455fd43).

- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1641)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_cross_entropy(logits := input_logits; labels := input_labels; grad_in := input_grad_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2784](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2784) · [utensil.h:2784](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2784)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_856e80e7a2f7330e).

- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1361)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_dwconv2d_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2283](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2283) · [utensil.h:2283](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2283)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_4d4dbabf530717a9).

- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1740)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_global_avgpool2d_backward(grad_out := input_grad_out; H := input_H; W := input_W)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2615](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2615) · [utensil.h:2615](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2615)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_9c242de238dfd36b).

- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1403)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_layernorm_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1526](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1526) · [utensil.h:1526](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1526)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_2c490674af9c2e3a).

- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1460)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_linear_backward(l := input_l; x := input_x; grad_out := input_grad_out; dW := input_dW; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1362](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1362) · [utensil.h:1362](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1362)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_6eb76c8d41b7d9f8).

- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1493)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  zeroed [B,hidden] tensor at the last step of a sequence). Accumulates into dW_ih/dW_hh/db (caller-owned accumulators, like every other _backward in this file); writes fresh *dx/*dh_prev/*dc_prev.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_lstm_backward(l := input_l; c := input_c; dh := input_dh; dc := input_dc; dW_ih := input_dW_ih; dW_hh := input_dW_hh; db := input_db; dx := input_dx; dh_prev := input_dh_prev; dc_prev := input_dc_prev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1859](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1859) · [utensil.h:1864](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1864)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_86807652916e09e0).

- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1519)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  timestep (zero everywhere except where h_t is actually consumed — e.g. only the last slice populated for a many-to-one classifier that reads h_n). Accumulates into dW_ih/dW_hh/db; returns dx_seq [T,B,in].

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_lstm_backward_seq(l := input_l; cache := input_cache; grad_h_seq := input_grad_h_seq; dW_ih := input_dW_ih; dW_hh := input_dW_hh; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1981](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1981) · [utensil.h:1985](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1985)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_a6c1bf189d0b1acc).

- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1590)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_maxpool2d_backward(cache := input_cache; grad_out := input_grad_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2675](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2675) · [utensil.h:2675](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2675)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_ba29f2833046dda4).

- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2497)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_relu6_backward(grad_out := input_grad_out; fwd_input := input_fwd_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1409](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1409) · [utensil.h:1409](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_7415e2194fd7b8de).

- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L2507)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_relu_backward(grad_out := input_grad_out; fwd_input := input_fwd_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1390](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1390) · [utensil.h:1390](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1390)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_971eb252d9239dbf).

- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L2085)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_sgd_alloc(params := input_params; n := input_n; lr := input_lr; mom := input_mom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2826](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2826) · [utensil.h:2826](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2826)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_5512d57b6417827d).

- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L2341)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_sgd_free(o := input_o)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2869](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2869) · [utensil.h:2869](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2869)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_3272f0466d3f1099).

- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1605)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_sgd_step(o := input_o; clip := input_clip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2849](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2849) · [utensil.h:2849](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2849)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c74cadd544333d6f).

- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L2350)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_sgd_zero(o := input_o)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:2844](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2844) · [utensil.h:2844](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2844)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_c623ee54b426341b).

<a id="example-capi_39f1c95ba963d9cb"></a>
### Шаблон вызова: `tensor\ut_mse`

Сравнение предсказания [1,3] с целью [1,1]: средний квадрат разностей равен 2.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.ut_tensor: pred
        @c.ut_tensor: target
        @c.ut_tensor: grad_in
        return: float
        run:
            return: tensor\ut_mse(pred := pred; target := target; grad_in := grad_in)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `pred` | A live two-element UT_CPU tensor with data [1.0,3.0]. |
| `target` | A distinct live UT_CPU tensor of the same shape with data [1.0,1.0]. |
| `grad_in` | An admitted null ut_tensor pointer, selecting loss calculation without a gradient output. |

Условия этого примера:

- Compile the implementation-bearing utensil header in one translation unit and select UT_CPU.
- Both inputs have the same nonzero element count. No Metal/GPU stub is used.
- The inputs are borrowed; the fixture releases both tensors with the library's reference-count/lifetime API after the call.

Проверка ожидает нативный результат: `2.0`.

[Пример LMX](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L58) · [Проверка LMX](../../docs/core_catalog/bindings/tensors_utensil.help.lm2#L73)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-utilities"></a>
## Генерация случайных значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ndim`, `dim` | Число осей и массив размеров создаваемого тензора. |
| `mean`, `stddev` | Среднее и стандартное отклонение нормального распределения. |
| `dev` | Устройство хранения результата. |

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1200)

  **Профиль нативной сборки:**

  - Use the reviewed generated utensil.h view from LMX::utensil with LMX_UTENSIL_CPU_ONLY=1.
  - The header contains externally linked function definitions: include the implementation in exactly one native translation unit, or use a compatible declaration facade. LMX::utensil is an INTERFACE target, not a compiled library.

  **Форма вызова:**

  ```lm2
  tensor\utensil\ut_randn(ndim := input_ndim; dim := input_dim; mean := input_mean; stddev := input_stddev; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [utensil.h:1007](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1007) · [utensil.h:1007](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1007)

  [Полная справка](../../docs/core_catalog/bindings/help/tensors_utensil.md#method-capi_b6beaacb0d6c64bb).

[Все группы операторов](../operators.ru.md)
