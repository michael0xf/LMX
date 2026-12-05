# Тензоры

Тензоры — библиотеки mint и utensil.

[Все группы операторов](../operators.ru.md)

Группа: `tensor`.

Тензор сочетает массив значений с формой. Перед операцией проверьте размеры осей и выберите нужное действие: поэлементную арифметику, матричное умножение или свёртку по оси. Операции модели дополнительно используют параметры слоёв и промежуточное состояние.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| mint | [Справка](../../docs/core_catalog/bindings/tensors_mint.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/tensors_mint.lm3) | Компактная реализация тензоров и исполнения нейронных сетей. |
| utensil | [Справка](../../docs/core_catalog/bindings/tensors_utensil.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/tensors_utensil.lm3) | Тензорные операции и утилиты нейронных сетей. |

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

- `tensor\ut_metal_ctx`
- `tensor\ut_to_device`
- `tensor\ut_sync_gpu`
- `tensor\ut_sync_cpu`
- `tensor\ut_retain`
- `tensor\ut_alloc`
- `tensor\ut_clone`
- `tensor\ut_free`
- `tensor\ut_from_data`
- `tensor\ut_linear_alloc`
- `tensor\ut_linear_free`
- `tensor\ut_shape_new`

<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

- `tensor\ut_index`
- `tensor\ut_view`
- `tensor\mt_concat`
- `tensor\mt_image_resize`
- `tensor\mt_tensor_permute_dims`
- `tensor\mt_tensor_reshape_inplace`
- `tensor\mt_tensor_slice`
- `tensor\mt_tensor_split`
- `tensor\mt_tensor_squeeze_inplace`
- `tensor\mt_tensor_unsqueeze_inplace`
- `tensor\ut_reshape`
- `tensor\ut_transpose`

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.


<a id="family-nn-pointwise"></a>
### Поэлементные операции

- `tensor\ew_unary`
- `tensor\ew_binary`
- `tensor\ut_scale`
- `tensor\ew_add`
- `tensor\ew_div`
- `tensor\ew_exp`
- `tensor\ew_mul`
- `tensor\ew_neg`
- `tensor\ew_sub`
- `tensor\mt_add`
- `tensor\mt_div`
- `tensor\mt_exp`
- `tensor\mt_image_standardize`
- `tensor\mt_local_response_norm`
- `tensor\mt_mul`
- `tensor\mt_sub`
- `tensor\mt_tensor_clone`
- `tensor\mt_tensor_count_element`
- `tensor\mt_tensor_debug_info`
- `tensor\mt_tensor_pad`
- `tensor\mt_tensor_print`
- `tensor\mt_upsample`
- `tensor\ut_add`
- `tensor\ut_div`
- `tensor\ut_exp`
- `tensor\ut_mul`
- `tensor\ut_neg`
- `tensor\ut_sub`

<a id="example-capi_8ec8ab463f0558b0"></a>
#### Пример: `tensor\mt_tensor_count_element`

Подсчёт элементов CPU-тензора формы [2,3,4].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_tensors_mint\capi_8ec8ab463f0558b0(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_t` | Живой CPU-тензор `mt_tensor` с `ndim = 3`, `shape = [2,3,4]` и корректным хранилищем тензора, принадлежащим примеру. |

Условия примера:

- Один раз соберите реализацию CPU с `MT_IMPLEMENTATION`; подключения одних объявлений недостаточно.
- Используйте неотрицательные размеры, произведение которых помещается в `int`. Пример не вызывает GPU-заглушки.
- Пример владеет тензором и после подсчёта освобождает его через соответствующий API выделения памяти mint.

В проверке примера ожидается: `24`.

[Пример на LMX](../../docs/core_catalog/bindings/tensors_mint.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/tensors_mint.help.lmx#L63)


<a id="family-nn-matrix"></a>
### Матричные произведения

- `tensor\gemm`
- `tensor\mt_matmul`
- `tensor\ut_matmul`
- `tensor\ut_matmul_t`


<a id="family-layer"></a>
### Слои и выполнение модели

- `tensor\mt_affine`
- `tensor\mt_layer_debug_info`
- `tensor\mt_layer_kind_to_string`
- `tensor\mt_model_get_output`
- `tensor\mt_model_run`
- `tensor\mt_model_set_input`
- `tensor\ut_batchnorm2d_forward`


<a id="family-nn-reduce"></a>
### Сведение по осям

- `tensor\mt_max`
- `tensor\mt_mean`
- `tensor\mt_min`
- `tensor\mt_reduce`
- `tensor\mt_sum`


<a id="family-allocate"></a>
### Подготовка и освобождение памяти

- `tensor\mt_model_free`
- `tensor\mt_tensor_alloc`
- `tensor\mt_tensor_alloc_fill`
- `tensor\mt_tensor_alloc_random`
- `tensor\mt_tensor_alloc_values`
- `tensor\mt_tensor_free`
- `tensor\ut_batchnorm2d_alloc`
- `tensor\ut_batchnorm2d_cache_free`
- `tensor\ut_batchnorm2d_free`


<a id="family-data"></a>
### Данные и сериализация

- `tensor\mt_model_load`
- `tensor\mt_tensor_load_image`


<a id="family-nn-normalize"></a>
### Нормализация

- `tensor\ut_layernorm_alloc`
- `tensor\ut_layernorm_cache_free`
- `tensor\ut_layernorm_forward`
- `tensor\ut_layernorm_free`


<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.

- `tensor\ew_hardsigmoid`
- `tensor\ew_hardswish`
- `tensor\ew_relu`
- `tensor\ew_relu6`
- `tensor\ew_sigmoid`
- `tensor\ew_tanh`
- `tensor\mt_leaky_relu_inplace`
- `tensor\mt_relu_inplace`
- `tensor\mt_sigmoid_inplace`
- `tensor\mt_softmax`
- `tensor\ut_hardsigmoid`
- `tensor\ut_hardswish`
- `tensor\ut_relu`
- `tensor\ut_relu6`
- `tensor\ut_sigmoid`
- `tensor\ut_softmax`
- `tensor\ut_tanh`

<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.

- `tensor\mt_adaptive_avg_pool_2d`
- `tensor\mt_avg_pool_2d`
- `tensor\mt_convolve_2d`
- `tensor\mt_global_avg_pool_2d`
- `tensor\mt_maxpool_2d`
- `tensor\ut_avgpool2d`
- `tensor\ut_col2im`
- `tensor\ut_conv1d_alloc`
- `tensor\ut_conv1d_cache_free`
- `tensor\ut_conv1d_forward`
- `tensor\ut_conv1d_free`
- `tensor\ut_conv2d_alloc`
- `tensor\ut_conv2d_cache_free`
- `tensor\ut_conv2d_forward`
- `tensor\ut_conv2d_free`
- `tensor\ut_dwconv2d_alloc`
- `tensor\ut_dwconv2d_cache_free`
- `tensor\ut_dwconv2d_forward`
- `tensor\ut_dwconv2d_free`
- `tensor\ut_global_avgpool2d`
- `tensor\ut_im2col`
- `tensor\ut_maxpool2d`
- `tensor\ut_maxpool2d_cache_free`

<a id="purpose-recurrent"></a>
## Рекуррентные слои

- `tensor\ut_lstm_alloc`
- `tensor\ut_lstm_cache_free`
- `tensor\ut_lstm_forward_seq`
- `tensor\ut_lstm_free`
- `tensor\ut_lstm_seq_cache_free`
- `tensor\ut_lstm_step`

<a id="purpose-model"></a>
## Построение и выполнение модели

- `tensor\ut_linear_forward`

<a id="purpose-training"></a>
## Обучение и градиенты

Прямой проход вычисляет результат модели, функция ошибки сравнивает его с целью, а обратный проход получает градиенты. Обновление параметров использует выбранный алгоритм и его состояние.

- `tensor\ut_mse`
- `tensor\mt_instance_normalize`
- `tensor\ut_adam_alloc`
- `tensor\ut_adam_free`
- `tensor\ut_adam_step`
- `tensor\ut_avgpool2d_backward`
- `tensor\ut_batchnorm2d_backward`
- `tensor\ut_conv1d_backward`
- `tensor\ut_conv2d_backward`
- `tensor\ut_cross_entropy`
- `tensor\ut_dwconv2d_backward`
- `tensor\ut_global_avgpool2d_backward`
- `tensor\ut_layernorm_backward`
- `tensor\ut_linear_backward`
- `tensor\ut_lstm_backward`
- `tensor\ut_lstm_backward_seq`
- `tensor\ut_maxpool2d_backward`
- `tensor\ut_relu6_backward`
- `tensor\ut_relu_backward`
- `tensor\ut_sgd_alloc`
- `tensor\ut_sgd_free`
- `tensor\ut_sgd_step`
- `tensor\ut_sgd_zero`

<a id="example-capi_39f1c95ba963d9cb"></a>
### Пример: `tensor\ut_mse`

Сравнение предсказания [1,3] с целью [1,1]: средний квадрат разностей равен 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_tensors_utensil\capi_39f1c95ba963d9cb(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_pred` | Живой двухэлементный тензор `UT_CPU` с данными `[1.0,3.0]`. |
| `arg_target` | Отдельный живой тензор `UT_CPU` той же формы с данными `[1.0,1.0]`. |
| `arg_grad_in` | Допустимый нулевой указатель `ut_tensor`, выбирающий вычисление потерь без выходного градиента. |

Условия примера:

- Скомпилируйте заголовок utensil с реализацией в одной единице трансляции и выберите `UT_CPU`.
- Оба входа имеют одинаковое ненулевое число элементов. Заглушки Metal/GPU не используются.
- Входы заимствуются. После вызова пример освобождает оба тензора через API счётчика ссылок и времени жизни библиотеки.

В проверке примера ожидается: `2.0`.

[Пример на LMX](../../docs/core_catalog/bindings/tensors_utensil.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/tensors_utensil.help.lmx#L69)


<a id="purpose-utilities"></a>
## Генерация случайных значений

- `tensor\ut_randn`

[Все группы операторов](../operators.ru.md)
