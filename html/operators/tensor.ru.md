# Тензоры

Тензоры — библиотеки mint и utensil.

[Все группы операторов](../operators.ru.md)

Группа: `tensor`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| mint | [Справка](../../docs/core_catalog/bindings/tensors_mint.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/tensors_mint.lm3) | [Каталог](../../docs/core_catalog/catalog/tensors_mint.lmx) |
| utensil | [Справка](../../docs/core_catalog/bindings/tensors_utensil.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/tensors_utensil.lm3) | [Каталог](../../docs/core_catalog/catalog/tensors_utensil.lmx) |

## Содержание

- [Тензоры, память и сериализация](#purpose-storage)
- [Формы и перестановки осей](#purpose-shape)
- [Поэлементные и матричные вычисления](#purpose-arithmetic)
- [Активации](#purpose-activation)
- [Свёртки и pooling](#purpose-convolution)
- [Рекуррентные слои](#purpose-recurrent)
- [Построение и выполнение модели](#purpose-model)
- [Обучение и градиенты](#purpose-training)
- [Параметры и служебные операции](#purpose-utilities)

<a id="purpose-storage"></a>
## Тензоры, память и сериализация

- [`tensor\ut_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L103)
- [`tensor\ut_clone`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L111)
- [`tensor\ut_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L131)
- [`tensor\ut_from_data`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L133)
- [`tensor\ut_linear_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L145)
- [`tensor\ut_linear_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L148)
- [`tensor\ut_shape_new`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L178)

<a id="purpose-shape"></a>
## Формы и перестановки осей

- [`tensor\mt_concat`](../../docs/core_catalog/catalog/tensors_mint.lmx#L120)
- [`tensor\mt_image_resize`](../../docs/core_catalog/catalog/tensors_mint.lmx#L126)
- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/catalog/tensors_mint.lmx#L166)
- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/catalog/tensors_mint.lmx#L168)
- [`tensor\mt_tensor_slice`](../../docs/core_catalog/catalog/tensors_mint.lmx#L170)
- [`tensor\mt_tensor_split`](../../docs/core_catalog/catalog/tensors_mint.lmx#L171)
- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/catalog/tensors_mint.lmx#L172)
- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/catalog/tensors_mint.lmx#L173)
- [`tensor\ut_reshape`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L171)
- [`tensor\ut_transpose`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L186)

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

- [`tensor\ew_add`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L84)
- [`tensor\ew_div`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L86)
- [`tensor\ew_exp`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L87)
- [`tensor\ew_mul`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L90)
- [`tensor\ew_neg`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L91)
- [`tensor\ew_sub`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L95)
- [`tensor\gemm`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L98)
- [`tensor\mt_add`](../../docs/core_catalog/catalog/tensors_mint.lmx#L117)
- [`tensor\mt_affine`](../../docs/core_catalog/catalog/tensors_mint.lmx#L118)
- [`tensor\mt_div`](../../docs/core_catalog/catalog/tensors_mint.lmx#L123)
- [`tensor\mt_exp`](../../docs/core_catalog/catalog/tensors_mint.lmx#L124)
- [`tensor\mt_image_standardize`](../../docs/core_catalog/catalog/tensors_mint.lmx#L127)
- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/catalog/tensors_mint.lmx#L129)
- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/catalog/tensors_mint.lmx#L130)
- [`tensor\mt_local_response_norm`](../../docs/core_catalog/catalog/tensors_mint.lmx#L132)
- [`tensor\mt_matmul`](../../docs/core_catalog/catalog/tensors_mint.lmx#L133)
- [`tensor\mt_max`](../../docs/core_catalog/catalog/tensors_mint.lmx#L134)
- [`tensor\mt_mean`](../../docs/core_catalog/catalog/tensors_mint.lmx#L136)
- [`tensor\mt_min`](../../docs/core_catalog/catalog/tensors_mint.lmx#L137)
- [`tensor\mt_model_free`](../../docs/core_catalog/catalog/tensors_mint.lmx#L138)
- [`tensor\mt_model_get_output`](../../docs/core_catalog/catalog/tensors_mint.lmx#L139)
- [`tensor\mt_model_load`](../../docs/core_catalog/catalog/tensors_mint.lmx#L140)
- [`tensor\mt_model_run`](../../docs/core_catalog/catalog/tensors_mint.lmx#L142)
- [`tensor\mt_model_set_input`](../../docs/core_catalog/catalog/tensors_mint.lmx#L143)
- [`tensor\mt_mul`](../../docs/core_catalog/catalog/tensors_mint.lmx#L144)
- [`tensor\mt_reduce`](../../docs/core_catalog/catalog/tensors_mint.lmx#L146)
- [`tensor\mt_sub`](../../docs/core_catalog/catalog/tensors_mint.lmx#L152)
- [`tensor\mt_sum`](../../docs/core_catalog/catalog/tensors_mint.lmx#L153)
- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/catalog/tensors_mint.lmx#L154)
- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/catalog/tensors_mint.lmx#L155)
- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/catalog/tensors_mint.lmx#L156)
- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/catalog/tensors_mint.lmx#L157)
- [`tensor\mt_tensor_clone`](../../docs/core_catalog/catalog/tensors_mint.lmx#L158)
- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/catalog/tensors_mint.lmx#L159)
- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/catalog/tensors_mint.lmx#L160)
- [`tensor\mt_tensor_free`](../../docs/core_catalog/catalog/tensors_mint.lmx#L162)
- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/catalog/tensors_mint.lmx#L163)
- [`tensor\mt_tensor_pad`](../../docs/core_catalog/catalog/tensors_mint.lmx#L165)
- [`tensor\mt_tensor_print`](../../docs/core_catalog/catalog/tensors_mint.lmx#L167)
- [`tensor\mt_upsample`](../../docs/core_catalog/catalog/tensors_mint.lmx#L174)
- [`tensor\ut_add`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L102)
- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L106)
- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L108)
- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L109)
- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L110)
- [`tensor\ut_div`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L124)
- [`tensor\ut_exp`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L130)
- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L140)
- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L142)
- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L143)
- [`tensor\ut_layernorm_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L144)
- [`tensor\ut_matmul`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L157)
- [`tensor\ut_matmul_t`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L158)
- [`tensor\ut_mul`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L164)
- [`tensor\ut_neg`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L165)
- [`tensor\ut_sub`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L181)

<a id="example-capi_8ec8ab463f0558b0"></a>
### Пример: `tensor\mt_tensor_count_element`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/tensors_mint.help.lmx)

<a id="purpose-activation"></a>
## Активации

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L88)
- [`tensor\ew_hardswish`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L89)
- [`tensor\ew_relu`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L92)
- [`tensor\ew_relu6`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L93)
- [`tensor\ew_sigmoid`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L94)
- [`tensor\ew_tanh`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L96)
- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/catalog/tensors_mint.lmx#L131)
- [`tensor\mt_relu_inplace`](../../docs/core_catalog/catalog/tensors_mint.lmx#L149)
- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/catalog/tensors_mint.lmx#L150)
- [`tensor\mt_softmax`](../../docs/core_catalog/catalog/tensors_mint.lmx#L151)
- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L136)
- [`tensor\ut_hardswish`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L137)
- [`tensor\ut_relu`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L167)
- [`tensor\ut_relu6`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L168)
- [`tensor\ut_sigmoid`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L179)
- [`tensor\ut_softmax`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L180)
- [`tensor\ut_tanh`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L184)

<a id="purpose-convolution"></a>
## Свёртки и pooling

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/catalog/tensors_mint.lmx#L116)
- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/catalog/tensors_mint.lmx#L119)
- [`tensor\mt_convolve_2d`](../../docs/core_catalog/catalog/tensors_mint.lmx#L121)
- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/catalog/tensors_mint.lmx#L125)
- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/catalog/tensors_mint.lmx#L135)
- [`tensor\ut_avgpool2d`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L104)
- [`tensor\ut_col2im`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L112)
- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L113)
- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L115)
- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L116)
- [`tensor\ut_conv1d_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L117)
- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L118)
- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L120)
- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L121)
- [`tensor\ut_conv2d_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L122)
- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L125)
- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L127)
- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L128)
- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L129)
- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L134)
- [`tensor\ut_im2col`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L138)
- [`tensor\ut_maxpool2d`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L159)
- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L161)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L149)
- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L152)
- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L153)
- [`tensor\ut_lstm_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L154)
- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L155)
- [`tensor\ut_lstm_step`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L156)

<a id="purpose-model"></a>
## Построение и выполнение модели

- [`tensor\ut_linear_forward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L147)

<a id="purpose-training"></a>
## Обучение и градиенты

- [`tensor\mt_instance_normalize`](../../docs/core_catalog/catalog/tensors_mint.lmx#L128)
- [`tensor\ut_adam_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L99)
- [`tensor\ut_adam_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L100)
- [`tensor\ut_adam_step`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L101)
- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L105)
- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L107)
- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L114)
- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L119)
- [`tensor\ut_cross_entropy`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L123)
- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L126)
- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L135)
- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L141)
- [`tensor\ut_linear_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L146)
- [`tensor\ut_lstm_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L150)
- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L151)
- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L160)
- [`tensor\ut_relu6_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L169)
- [`tensor\ut_relu_backward`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L170)
- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L174)
- [`tensor\ut_sgd_free`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L175)
- [`tensor\ut_sgd_step`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L176)
- [`tensor\ut_sgd_zero`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L177)

<a id="purpose-utilities"></a>
## Параметры и служебные операции

- [`tensor\ew_binary`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L85)
- [`tensor\ew_unary`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L97)
- [`tensor\ut_index`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L139)
- [`tensor\ut_metal_ctx`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L162)
- [`tensor\ut_mse`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L163)
- [`tensor\ut_randn`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L166)
- [`tensor\ut_retain`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L172)
- [`tensor\ut_scale`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L173)
- [`tensor\ut_sync_cpu`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L182)
- [`tensor\ut_sync_gpu`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L183)
- [`tensor\ut_to_device`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L185)
- [`tensor\ut_view`](../../docs/core_catalog/catalog/tensors_utensil.lmx#L187)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/tensors_utensil.help.lmx)

[Все группы операторов](../operators.ru.md)
