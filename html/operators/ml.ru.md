# Машинное обучение

Машинное обучение — библиотеки Genann, KANN, Neural Network (afan0918), NNoM и Tinn.

[Все группы операторов](../operators.ru.md)

Группа: `ml`.

Работа с моделью состоит из подготовки данных и структуры сети, прямого вычисления, а при обучении — вычисления ошибки и обновления параметров. Формы тензоров, типы значений и память промежуточных результатов задаются конкретной моделью.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Genann | [Справка](../../docs/core_catalog/bindings/genann_genann.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/genann_genann.lm3) | genann реализует небольшие полносвязные нейронные сети с выбираемыми функциями активации. |
| KANN | [Справка](../../docs/core_catalog/bindings/kann_kann.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/kann_kann.lm3) | Построение вычислительных графов нейронных сетей и автоматического дифференцирования с явными размерностями узлов. |
| Neural Network (afan0918) | [Справка](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3) | Построение и обучение полносвязных нейронных сетей. |
| Tinn | [Справка](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3) | Обучение сети с одним скрытым слоем. |
| NNoM | [Справка](../../docs/core_catalog/bindings/nnom_nnom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/nnom_nnom.lm3) | Компактное исполнение нейронных сетей для встраиваемых систем. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Вызов `genann_act_linear` с результатом `BridgeData\CallResult`](../../docs/core_catalog/signatures/examples/usage.lm3#L13)
- [Привязка `LinearActivation\apply` к сигнатуре `genann_actfun`](../../docs/core_catalog/signatures/examples/usage.lm3#L35)
- [Создание адаптера callback для `genann_actfun`](../../docs/core_catalog/signatures/examples/usage.lm3#L58)

### Вызов линейной активации

Контекст и указатель `ann` передаются в подготовленном виде. Именованная сигнатура связывает аргументы с методом адаптера; результат возвращается как `BridgeData\CallResult`. Линейная активация сохраняет переданное значение: для `3.25` результат равен `3.25`.

```lmx
TypedSignatureExample:
    @: context
    @BridgeAbi\Pointer: ann
    double: value
    required: context ann value
    return: @BridgeData\CallResult
    run:
        throws: BridgeLowerError
        @C99Signatures_genann_genann\Facades\genann_act_linear: linear @C99Typed_capi_44616543c9845426\invoke
        return: linear(context := context, arg_ann := ann, arg_a := value)
```

### LMX-метод с сигнатурой callback

`LinearActivation\apply` — обычный метод LMX, возвращающий свой числовой аргумент. `CallbackSignatureExample` связывает его с `genann_actfun` и вызывает через это имя.

```lmx
LinearActivation:
    @BridgeAbi\Pointer: arg_ann
    double: arg_a
    required: arg_ann arg_a
    return: double
    apply:
        return: arg_a

CallbackSignatureExample:
    @BridgeAbi\Pointer: ann
    double: value
    required: ann value
    return: double
    run:
        @C99Signatures_genann_genann\Callbacks\genann_actfun: activation @LinearActivation\apply
        return: activation(arg_ann := ann, arg_a := value)
```

### Создание адаптера callback

Тот же метод передаётся адаптеру по адресу. `nativeSignature` задаёт нативную сигнатуру, `owner` и `lifetime` — владение и время жизни callback.

```lmx
CallbackAdapterExample:
    @BridgeAbi\Signature: nativeSignature
    @: context
    @: owner
    []char: lifetime
    required: nativeSignature context owner lifetime
    return: @BridgeSignatureAdapters\Callback
    make:
        throws: BridgeLowerError
        return: C99CallbackAdapter_capi_c92d533d3deca5f1\make(target := @LinearActivation\apply, nativeSignature := nativeSignature, context := context, owner := owner, lifetime := lifetime)
```

## Связанные группы

- [Векторные представления](ml-embedding.ru.md) — `ml\embedding`.
- [Вычисления нейронных сетей](ml-nnabla.ru.md) — `ml\nnabla`.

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


<a id="family-nn-pointwise"></a>
### Поэлементные операции

- `ml\chw2hwc_q7`
- `ml\genann_copy`
- `ml\genann_init`
- `ml\hwc2chw_q7`
- `ml\kann_clone`
- `ml\kann_copy_mt` — Скопировать внутренние значения обратно в узел.
- `ml\kann_feed_bind` — Связать массивы `float` с входными узлами.
- `ml\kann_new` — Создать сеть из вычислительного графа.
- `ml\kann_new_bias`
- `ml\kann_new_leaf`
- `ml\kann_new_leaf2`
- `ml\kann_new_scalar`
- `ml\kann_new_weight`
- `ml\new_tensor`
- `ml\nnom_mem`
- `ml\nnom_mem_stat`
- `ml\tensor_chw2hwc_q7`
- `ml\tensor_cpy_attr`
- `ml\tensor_get_num_channel`
- `ml\tensor_hwc2chw_q7`
- `ml\tensor_set_attr`
- `ml\tensor_set_attr_v`
- `ml\tensor_size`
- `ml\tensor_size_byte`


<a id="family-allocate"></a>
### Подготовка и освобождение памяти

- `ml\delete_tensor`
- `ml\genann_free`
- `ml\kann_data_free`
- `ml\kann_delete`
- `ml\kann_delete_unrolled`
- `ml\nnom_free`
- `ml\nnom_malloc`
- `ml\simple_cell_free`
- `ml\xtfree`


<a id="family-data"></a>
### Данные и сериализация

- `ml\genann_read`
- `ml\genann_write`
- `ml\kann_data_read`
- `ml\kann_load`
- `ml\kann_load_fp`
- `ml\kann_save`
- `ml\kann_save_fp`
- `ml\xtload`
- `ml\xtsave`


<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.


<a id="family-nn-shape"></a>
### Преобразования формы

- `ml\Concat`
- `ml\Cropping`
- `ml\Flatten`
- `ml\ZeroPadding`
- `ml\concat_build`
- `ml\concat_run`
- `ml\concat_s`
- `ml\cropping_build`
- `ml\cropping_run`
- `ml\cropping_s`
- `ml\flatten_build`
- `ml\flatten_run`
- `ml\flatten_s`
- `ml\local_cropping_CHW_q15`
- `ml\local_cropping_CHW_q7`
- `ml\local_cropping_HWC_q15`
- `ml\local_cropping_HWC_q7`
- `ml\local_zero_padding_CHW_q15`
- `ml\local_zero_padding_CHW_q7`
- `ml\local_zero_padding_HWC_q15`
- `ml\local_zero_padding_HWC_q7`
- `ml\reshape_build`
- `ml\reshape_free`
- `ml\reshape_run`
- `ml\reshape_s`
- `ml\zero_padding_build`
- `ml\zero_padding_run`
- `ml\zeropadding_s`


<a id="family-nn-pointwise-2"></a>
### Поэлементные операции

- `ml\local_up_sampling_q15_CHW`
- `ml\local_up_sampling_q15_HWC`
- `ml\local_up_sampling_q7_CHW`
- `ml\local_up_sampling_q7_HWC`


<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.

- `ml\Add`
- `ml\Mult`
- `ml\Sub`
- `ml\add_run`
- `ml\add_s`
- `ml\io_add_aux`
- `ml\kann_layer_layernorm`
- `ml\kann_layer_layernorm2`
- `ml\local_1_minor_z_q15`
- `ml\local_add_q15`
- `ml\local_add_q7`
- `ml\local_dot_q15`
- `ml\local_dot_q15_opt`
- `ml\local_dot_q7`
- `ml\local_dot_q7_opt`
- `ml\local_mult_q15`
- `ml\local_mult_q7`
- `ml\local_multiple_add_q15`
- `ml\local_multiple_add_q7`
- `ml\local_multiple_mult_q15`
- `ml\local_multiple_mult_q7`
- `ml\local_multiple_sub_q15`
- `ml\local_multiple_sub_q7`
- `ml\local_sub_q15`
- `ml\local_sub_q7`
- `ml\mult_run`
- `ml\mult_s`
- `ml\prediction_summary`
- `ml\sub_run`
- `ml\sub_s`

<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.


<a id="family-nn-pointwise-3"></a>
### Поэлементные операции

- `ml\Activation`
- `ml\AdvReLU`
- `ml\LeakyReLU`
- `ml\ReLU`
- `ml\Sigmoid`
- `ml\TanH`
- `ml\act_adv_relu`
- `ml\act_get_dec_bit`
- `ml\act_hard_sigmoid`
- `ml\act_hard_tanh`
- `ml\act_leaky_relu`
- `ml\act_relu`
- `ml\act_sigmoid`
- `ml\act_tanh`
- `ml\act_tensor_run`
- `ml\activation_function`
- `ml\activation_function_derivative`
- `ml\activation_run`
- `ml\genann_act_linear`
- `ml\genann_act_relu`
- `ml\genann_act_sigmoid`
- `ml\genann_act_sigmoid_cached`
- `ml\genann_act_tanh`
- `ml\genann_act_threshold`
- `ml\genann_init_sigmoid_lookup`
- `ml\local_adv_relu_q15`
- `ml\local_adv_relu_q7`
- `ml\local_hard_sigmoid_q15`
- `ml\local_hard_sigmoid_q7`
- `ml\local_hard_tanh_q15`
- `ml\local_hard_tanh_q7`
- `ml\local_leaky_relu_q15`
- `ml\local_leaky_relu_q7`
- `ml\local_relu_q15`
- `ml\local_relu_q7`
- `ml\local_sigmoid_q15`
- `ml\local_sigmoid_q7`
- `ml\local_tanh_q15`
- `ml\local_tanh_q7`

<a id="example-capi_44616543c9845426"></a>
#### Пример: `ml\genann_act_linear`

Линейная активация точно сохраняет значение 3.25.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_genann_genann\capi_44616543c9845426(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ann` | Заимствованный указатель на живой объект `genann`. Линейная активация игнорирует этот аргумент; владение не передаётся. |
| `a` | `3.25` — Вход функции активации. |

В проверке примера ожидается: `3.25`.

[Пример на LMX](../../docs/core_catalog/bindings/genann_genann.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/genann_genann.help.lmx#L68)


<a id="family-nn-normalize"></a>
### Нормализация

- `ml\Softmax`
- `ml\local_softmax_q15`
- `ml\local_softmax_q7`
- `ml\softmax_build`
- `ml\softmax_run`
- `ml\softmax_s`


<a id="family-allocate-2"></a>
### Подготовка и освобождение памяти

- `ml\act_delete`
- `ml\activation_free`


<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.


<a id="family-nn-pointwise-4"></a>
### Поэлементные операции

- `ml\AvgPool`
- `ml\Conv2D`
- `ml\Conv2DTrans`
- `ml\DW_Conv2D`
- `ml\GlobalAvgPool`
- `ml\GlobalMaxPool`
- `ml\GlobalSumPool`
- `ml\MaxPool`
- `ml\SumPool`
- `ml\avgpool_run`
- `ml\avgpool_s`
- `ml\conv2d_run`
- `ml\conv2d_s`
- `ml\conv2d_trans_run`
- `ml\conv2d_trans_s`
- `ml\dw_conv2d_run`
- `ml\dw_conv2d_s`
- `ml\global_avgpool_s`
- `ml\global_maxpool_s`
- `ml\global_sumpool_s`
- `ml\kann_new_weight_conv1d`
- `ml\kann_new_weight_conv2d`
- `ml\local_avepool_q15_CHW`
- `ml\local_avepool_q15_HWC`
- `ml\local_avepool_q7_CHW`
- `ml\local_avepool_q7_HWC`
- `ml\local_conv_trans_HWC_q15_nonsquare`
- `ml\local_conv_trans_HWC_q7_nonsquare`
- `ml\local_convolve_CHW_q15_nonsquare`
- `ml\local_convolve_CHW_q7_nonsquare`
- `ml\local_convolve_HWC_q15_nonsquare`
- `ml\local_convolve_HWC_q7_nonsquare`
- `ml\local_depthwise_separable_conv_CHW_q15_nonsquare`
- `ml\local_depthwise_separable_conv_CHW_q7_nonsquare`
- `ml\local_depthwise_separable_conv_HWC_q15_nonsquare`
- `ml\local_depthwise_separable_conv_HWC_q7_nonsquare`
- `ml\local_maxpool_q15_CHW`
- `ml\local_maxpool_q15_HWC`
- `ml\local_maxpool_q7_CHW`
- `ml\local_maxpool_q7_HWC`
- `ml\local_sumpool_q15_CHW`
- `ml\local_sumpool_q15_HWC`
- `ml\local_sumpool_q7_CHW`
- `ml\local_sumpool_q7_HWC`
- `ml\maxpool_run`
- `ml\maxpool_s`
- `ml\sumpool_run`
- `ml\sumpool_s`


<a id="family-layer"></a>
### Слои и выполнение модели

- `ml\avgpool_build`
- `ml\avgpooling_build`
- `ml\conv2d_build`
- `ml\conv2d_trans_build`
- `ml\conv_output_length`
- `ml\conv_trans_output_length`
- `ml\dw_conv2d_build`
- `ml\global_pool_build`
- `ml\kann_layer_conv1d`
- `ml\kann_layer_conv2d`
- `ml\maxpool_build`
- `ml\sumpool_build`


<a id="family-allocate-3"></a>
### Подготовка и освобождение памяти

- `ml\conv2d_free`


<a id="purpose-recurrent"></a>
## Рекуррентные слои

- `ml\gru_cell_build`
- `ml\gru_cell_free`
- `ml\gru_cell_run`
- `ml\gru_cell_s`
- `ml\kann_layer_gru`
- `ml\kann_layer_gru2`
- `ml\kann_layer_lstm`
- `ml\kann_layer_rnn`
- `ml\kann_layer_rnn2`
- `ml\kann_rnn_end`
- `ml\kann_rnn_start` — Подготовить RNN к непрерывной подаче данных.
- `ml\lstm_cell_free`
- `ml\lstm_cell_q7_q15_build`
- `ml\lstm_cell_q7_q15_run`
- `ml\lstm_cell_s`
- `ml\rnn_build`
- `ml\rnn_free`
- `ml\rnn_run`
- `ml\rnn_s`

<a id="purpose-model"></a>
## Построение и выполнение модели


<a id="family-layer-2"></a>
### Слои и выполнение модели

- `ml\BaseLayer`
- `ml\Dense`
- `ml\Input`
- `ml\Output`
- `ml\baselayer_s`
- `ml\check_model_version`
- `ml\default_build`
- `ml\dense_build`
- `ml\dense_run`
- `ml\dense_s`
- `ml\forward_propagation`
- `ml\input_build`
- `ml\input_run`
- `ml\input_s`
- `ml\kann_layer_dense`
- `ml\kann_layer_dense2`
- `ml\kann_layer_dropout`
- `ml\kann_layer_dropout2`
- `ml\kann_layer_input`
- `ml\model_compile`
- `ml\model_io_format`
- `ml\model_run`
- `ml\model_set_callback`
- `ml\model_stat`
- `ml\new_model`
- `ml\nnom_predict`
- `ml\output_build`
- `ml\output_run`
- `ml\output_s`
- `ml\prediction_create`
- `ml\prediction_end`
- `ml\prediction_matrix`
- `ml\prediction_run`
- `ml\prediction_top_k`
- `ml\xtpredict`


<a id="family-nn-pointwise-5"></a>
### Поэлементные операции

- `ml\Lambda`
- `ml\border`
- `ml\compute_error`
- `ml\create_network`
- `ml\default_run`
- `ml\dilation`
- `ml\genann_run`
- `ml\initialize_weights`
- `ml\io_init`
- `ml\kann_eval`
- `ml\kann_eval_out`
- `ml\kernel`
- `ml\local_fully_connected_mat_q7_vec_q15`
- `ml\local_fully_connected_mat_q7_vec_q15_opt`
- `ml\local_fully_connected_q7`
- `ml\local_fully_connected_q7_opt`
- `ml\sequencial_compile`
- `ml\simple_cell_run`
- `ml\stride`
- `ml\upsample_run`

<a id="example-capi_c55981e6d1e00d43"></a>
#### Пример: `ml\compute_error`

Для выходов 3 и 1 ошибка равна 2; для одинаковых выходов — нулю.

```lmx
Examples:
    usage:
        double: output 3.0
        double: expected_output 1.0
        return: double
        run:
            return: C99Direct_capi_c55981e6d1e00d43\invoke(output := output; expected_output := expected_output)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_micro_mlp_afan_neural_network\Examples\usage\run(3.0, 1.0)
C99Help_micro_mlp_afan_neural_network\Examples\usage\run(0.5, 0.5)
```

Результаты по порядку: `2.0`, `0.0`.


Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `output` | `3.0` — Фактический выход. |
| `expected_output` | `1.0` — Желаемый выход. |

В проверке примера ожидается: `2.0`.

[Пример на LMX](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx#L61)


<a id="family-allocate-4"></a>
### Подготовка и освобождение памяти

- `ml\dense_free`
- `ml\free_network`
- `ml\model_delete`
- `ml\model_delete_callback`
- `ml\prediction_delete`


<a id="family-data-2"></a>
### Данные и сериализация

- `ml\load_network`
- `ml\save_network`


<a id="family-nn-shape-2"></a>
### Преобразования формы

- `ml\shape`
- `ml\shape_size`

<a id="example-capi_dc6db9b05e593795"></a>
#### Пример: `ml\shape_size`

Вычисление числа скалярных элементов при высоте 2, ширине 3 и четырёх каналах.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_nnom_nnom\capi_dc6db9b05e593795(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_s` | Живой нативный `nnom_3d_shape_t` с `h = 2`, `w = 3`, `c = 4`, созданный через `shape(2,3,4)` или эквивалентный допустимый нативный инициализатор. |

Условия примера:

- Все размеры достаточно малы, чтобы их произведение помещалось в `size_t`.
- `shape_size` заимствует описание формы и не выделяет тензор.

В проверке примера ожидается: `24`.

[Пример на LMX](../../docs/core_catalog/bindings/nnom_nnom.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/nnom_nnom.help.lmx#L62)


<a id="purpose-training"></a>
## Обучение и градиенты

Прямой проход вычисляет результат модели, функция ошибки сравнивает его с целью, а обратный проход получает градиенты. Обновление параметров использует выбранный алгоритм и его состояние.


<a id="family-train"></a>
### Вычисление ошибки и обучение

- `ml\backward_propagation`
- `ml\compute_loss`
- `ml\compute_loss_derivative`
- `ml\genann_train`
- `ml\kann_train_fnn1`
- `ml\kann_train_fnn1b`
- `ml\xttrain`

<a id="example-capi_4fb2d4d5251fa733"></a>
#### Пример: `ml\xttrain`

Сеть 1-1-1 с нулевыми весами и смещениями предсказывает 0.5; для цели 0.5 ошибка нулевая.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_micro_mlp_tinn\capi_4fb2d4d5251fa733(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | Передаваемый по значению `Tinn` с `nips = 1`, `nhid = 1`, `nops = 1`, `nb = 2`, `nw = 2`; живые буферы `float`: `w = [0,0]`, `x = w+1`, `b = [0,0]`, `h = [0]`, `o = [0]`. Пример использует фактическое размещение полей структуры с указателями. |
| `in` | Доступный для чтения одноэлементный массив `float` `[0]`. |
| `tg` | Доступный для чтения одноэлементный массив `float` `[0.5]`. |
| `rate` | `0.0` — Используйте нулевую скорость обучения, чтобы проверка не меняла веса. |

Условия примера:

- Инициализируйте данные детерминированно. `xtbuild` задаёт случайные веса и смещения, поэтому неизменённая случайная сеть для этой проверки не подходит.
- Копирование `Tinn` по значению не копирует его массивы; сохраняйте владение ими и освобождайте каждый массив один раз.

В проверке примера ожидается: `0.0`.

[Пример на LMX](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx#L60) · [Тест на LMX](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx#L82)


<a id="family-graph"></a>
### Построение графа вычислений

- `ml\kad_1minus`
- `ml\kad_add`
- `ml\kad_avg`
- `ml\kad_avg1d`
- `ml\kad_ce_bin`
- `ml\kad_ce_bin_neg`
- `ml\kad_ce_multi`
- `ml\kad_ce_multi_weighted`
- `ml\kad_check_grad`
- `ml\kad_clone`
- `ml\kad_cmul`
- `ml\kad_compile`
- `ml\kad_compile_array` — Скомпилировать и линеаризовать вычислительный граф.
- `ml\kad_const`
- `ml\kad_conv1d`
- `ml\kad_conv2d`
- `ml\kad_delete`
- `ml\kad_drand`
- `ml\kad_drand_normal`
- `ml\kad_dropout`
- `ml\kad_eval_at` — Вычислить значение узла.
- `ml\kad_eval_marked`
- `ml\kad_exp`
- `ml\kad_feed`
- `ml\kad_grad`
- `ml\kad_len`
- `ml\kad_load`
- `ml\kad_log`
- `ml\kad_max1d`
- `ml\kad_max2d`
- `ml\kad_mse`
- `ml\kad_mul`
- `ml\kad_n_pivots`
- `ml\kad_print_graph`
- `ml\kad_rand`
- `ml\kad_relu`
- `ml\kad_reverse`
- `ml\kad_rng`
- `ml\kad_sample_normal`
- `ml\kad_save`
- `ml\kad_saxpy`
- `ml\kad_select`
- `ml\kad_sigm`
- `ml\kad_sin`
- `ml\kad_size_const`
- `ml\kad_size_var`
- `ml\kad_square`
- `ml\kad_srand`
- `ml\kad_stack`
- `ml\kad_stdnorm`
- `ml\kad_sub`
- `ml\kad_switch`
- `ml\kad_sync_dim`
- `ml\kad_tanh`
- `ml\kad_trap_fe`
- `ml\kad_unroll` — Развернуть рекуррентный вычислительный граф.
- `ml\kad_var`

<a id="example-capi_7ad113e4ebee4519"></a>
#### Пример: `ml\kad_len`

Подсчёт шести элементов узла формы [2,3].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_kann_kann\capi_7ad113e4ebee4519(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `p` | Живой `kad_node_t` с `n_d = 2`, `d[0] = 2`, `d[1] = 3`, созданный через допустимый API узлов или проверенный нативный набор данных. |

В проверке примера ожидается: `6`.

[Пример на LMX](../../docs/core_catalog/bindings/kann_kann.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/kann_kann.help.lmx#L64)


<a id="family-nn-shape-3"></a>
### Преобразования формы

- `ml\kad_concat`
- `ml\kad_concat_array`
- `ml\kad_reshape`
- `ml\kad_slice`


<a id="family-nn-matrix"></a>
### Матричные произведения

- `ml\kad_matmul`


<a id="family-nn-reduce"></a>
### Сведение по осям

- `ml\kad_max`
- `ml\kad_reduce_mean`
- `ml\kad_reduce_sum`


<a id="family-nn-normalize-2"></a>
### Нормализация

- `ml\kad_softmax`


<a id="family-nn-pointwise-6"></a>
### Поэлементные операции

- `ml\kann_cost` — Вычислить функцию потерь и при необходимости градиенты.
- `ml\kann_cost_fnn1`
- `ml\kann_grad_clip`


<a id="family-layer-3"></a>
### Слои и выполнение модели

- `ml\kann_layer_cost`


<a id="purpose-utilities"></a>
## Параметры и служебные операции

- `ml\UpSample`
- `ml\genann_randomize`
- `ml\kann_RMSprop`
- `ml\kann_apply1`
- `ml\kann_apply1_to`
- `ml\kann_class_error`
- `ml\kann_feed_dim` — Получить размер входного узла при размере мини-пакета 1.
- `ml\kann_find`
- `ml\kann_mt` — Включить или выключить многопоточность; требуется pthread.
- `ml\kann_shuffle`
- `ml\kann_switch` — Переключить сеть между обучением и предсказанием; действует при наличии узлов переключения.
- `ml\kann_unroll`
- `ml\kann_unroll_array`
- `ml\local_q15_to_q7`
- `ml\local_q7_to_q15`
- `ml\local_q7_to_q15_no_shift`
- `ml\nnom_alignto`
- `ml\nnom_hook_length`
- `ml\nnom_io_length`
- `ml\nnom_set_static_buf`
- `ml\simple_cell_build`
- `ml\simple_cell_s`
- `ml\upsample_build`
- `ml\upsample_s`
- `ml\xtbuild`
- `ml\xtprint`

[Все группы операторов](../operators.ru.md)
