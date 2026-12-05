# Машинное обучение

Машинное обучение — библиотеки Genann, KANN, Neural Network (afan0918), NNoM и Tinn.

[Все группы операторов](../operators.ru.md)

Группа: `ml`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Genann | [Справка](../../docs/core_catalog/bindings/genann_genann.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/genann_genann.lm3) | [Каталог](../../docs/core_catalog/catalog/genann_genann.lmx) |
| KANN | [Справка](../../docs/core_catalog/bindings/kann_kann.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/kann_kann.lm3) | [Каталог](../../docs/core_catalog/catalog/kann_kann.lmx) |
| Neural Network (afan0918) | [Справка](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3) | [Каталог](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx) |
| Tinn | [Справка](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3) | [Каталог](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx) |
| NNoM | [Справка](../../docs/core_catalog/bindings/nnom_nnom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/nnom_nnom.lm3) | [Каталог](../../docs/core_catalog/catalog/nnom_nnom.lmx) |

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

- [`ml\chw2hwc_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L125)
- [`ml\delete_tensor`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L143)
- [`ml\genann_copy`](../../docs/core_catalog/catalog/genann_genann.lmx#L49)
- [`ml\genann_free`](../../docs/core_catalog/catalog/genann_genann.lmx#L50)
- [`ml\genann_init`](../../docs/core_catalog/catalog/genann_genann.lmx#L51)
- [`ml\genann_read`](../../docs/core_catalog/catalog/genann_genann.lmx#L54)
- [`ml\genann_write`](../../docs/core_catalog/catalog/genann_genann.lmx#L57)
- [`ml\hwc2chw_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L167)
- [`ml\kann_clone`](../../docs/core_catalog/catalog/kann_kann.lmx#L130)
- [`ml\kann_copy_mt`](../../docs/core_catalog/catalog/kann_kann.lmx#L131) — Скопировать внутренние значения обратно в узел.
- [`ml\kann_data_free`](../../docs/core_catalog/catalog/kann_kann.lmx#L134)
- [`ml\kann_data_read`](../../docs/core_catalog/catalog/kann_kann.lmx#L135)
- [`ml\kann_delete`](../../docs/core_catalog/catalog/kann_kann.lmx#L136)
- [`ml\kann_delete_unrolled`](../../docs/core_catalog/catalog/kann_kann.lmx#L137)
- [`ml\kann_feed_bind`](../../docs/core_catalog/catalog/kann_kann.lmx#L143) — Связать массивы `float` с входными узлами.
- [`ml\kann_load`](../../docs/core_catalog/catalog/kann_kann.lmx#L162)
- [`ml\kann_load_fp`](../../docs/core_catalog/catalog/kann_kann.lmx#L163)
- [`ml\kann_new`](../../docs/core_catalog/catalog/kann_kann.lmx#L165) — Создать сеть из вычислительного графа.
- [`ml\kann_new_bias`](../../docs/core_catalog/catalog/kann_kann.lmx#L166)
- [`ml\kann_new_leaf`](../../docs/core_catalog/catalog/kann_kann.lmx#L167)
- [`ml\kann_new_leaf2`](../../docs/core_catalog/catalog/kann_kann.lmx#L168)
- [`ml\kann_new_scalar`](../../docs/core_catalog/catalog/kann_kann.lmx#L169)
- [`ml\kann_new_weight`](../../docs/core_catalog/catalog/kann_kann.lmx#L170)
- [`ml\kann_save`](../../docs/core_catalog/catalog/kann_kann.lmx#L175)
- [`ml\kann_save_fp`](../../docs/core_catalog/catalog/kann_kann.lmx#L176)
- [`ml\new_tensor`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L268)
- [`ml\nnom_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L270)
- [`ml\nnom_malloc`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L273)
- [`ml\nnom_mem`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L274)
- [`ml\nnom_mem_stat`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L275)
- [`ml\simple_cell_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L303)
- [`ml\tensor_chw2hwc_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L315)
- [`ml\tensor_cpy_attr`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L316)
- [`ml\tensor_get_num_channel`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L317)
- [`ml\tensor_hwc2chw_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L318)
- [`ml\tensor_set_attr`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L319)
- [`ml\tensor_set_attr_v`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L320)
- [`ml\tensor_size`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L321)
- [`ml\tensor_size_byte`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L322)
- [`ml\xtfree`](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx#L42)
- [`ml\xtload`](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx#L43)
- [`ml\xtsave`](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx#L46)

<a id="purpose-shape"></a>
## Формы и перестановки осей

- [`ml\Concat`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L67)
- [`ml\Cropping`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L70)
- [`ml\Flatten`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L73)
- [`ml\ZeroPadding`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L95)
- [`ml\concat_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L126)
- [`ml\concat_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L127)
- [`ml\concat_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L128)
- [`ml\cropping_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L138)
- [`ml\cropping_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L139)
- [`ml\cropping_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L140)
- [`ml\flatten_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L152)
- [`ml\flatten_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L153)
- [`ml\flatten_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L154)
- [`ml\local_cropping_CHW_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L190)
- [`ml\local_cropping_CHW_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L191)
- [`ml\local_cropping_HWC_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L192)
- [`ml\local_cropping_HWC_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L193)
- [`ml\local_up_sampling_q15_CHW`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L241)
- [`ml\local_up_sampling_q15_HWC`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L242)
- [`ml\local_up_sampling_q7_CHW`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L243)
- [`ml\local_up_sampling_q7_HWC`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L244)
- [`ml\local_zero_padding_CHW_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L245)
- [`ml\local_zero_padding_CHW_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L246)
- [`ml\local_zero_padding_HWC_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L247)
- [`ml\local_zero_padding_HWC_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L248)
- [`ml\reshape_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L288)
- [`ml\reshape_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L289)
- [`ml\reshape_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L290)
- [`ml\reshape_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L291)
- [`ml\zero_padding_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L326)
- [`ml\zero_padding_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L327)
- [`ml\zeropadding_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L328)

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

- [`ml\Add`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L63)
- [`ml\Mult`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L83)
- [`ml\Sub`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L91)
- [`ml\add_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L113)
- [`ml\add_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L114)
- [`ml\io_add_aux`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L171)
- [`ml\kann_layer_layernorm`](../../docs/core_catalog/catalog/kann_kann.lmx#L157)
- [`ml\kann_layer_layernorm2`](../../docs/core_catalog/catalog/kann_kann.lmx#L158)
- [`ml\local_1_minor_z_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L175)
- [`ml\local_add_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L176)
- [`ml\local_add_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L177)
- [`ml\local_dot_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L198)
- [`ml\local_dot_q15_opt`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L199)
- [`ml\local_dot_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L200)
- [`ml\local_dot_q7_opt`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L201)
- [`ml\local_mult_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L216)
- [`ml\local_mult_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L217)
- [`ml\local_multiple_add_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L218)
- [`ml\local_multiple_add_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L219)
- [`ml\local_multiple_mult_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L220)
- [`ml\local_multiple_mult_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L221)
- [`ml\local_multiple_sub_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L222)
- [`ml\local_multiple_sub_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L223)
- [`ml\local_sub_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L233)
- [`ml\local_sub_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L234)
- [`ml\mult_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L265)
- [`ml\mult_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L266)
- [`ml\prediction_summary`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L286)
- [`ml\sub_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L310)
- [`ml\sub_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L311)

<a id="purpose-activation"></a>
## Активации

- [`ml\Activation`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L62)
- [`ml\AdvReLU`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L64)
- [`ml\LeakyReLU`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L79)
- [`ml\ReLU`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L88)
- [`ml\Sigmoid`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L89)
- [`ml\Softmax`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L90)
- [`ml\TanH`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L93)
- [`ml\act_adv_relu`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L99)
- [`ml\act_delete`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L100)
- [`ml\act_get_dec_bit`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L101)
- [`ml\act_hard_sigmoid`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L102)
- [`ml\act_hard_tanh`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L103)
- [`ml\act_leaky_relu`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L104)
- [`ml\act_relu`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L105)
- [`ml\act_sigmoid`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L106)
- [`ml\act_tanh`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L107)
- [`ml\act_tensor_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L108)
- [`ml\activation_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L109)
- [`ml\activation_function`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L41)
- [`ml\activation_function_derivative`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L42)
- [`ml\activation_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L110)
- [`ml\genann_act_linear`](../../docs/core_catalog/catalog/genann_genann.lmx#L42)
- [`ml\genann_act_relu`](../../docs/core_catalog/catalog/genann_genann.lmx#L43)
- [`ml\genann_act_sigmoid`](../../docs/core_catalog/catalog/genann_genann.lmx#L44)
- [`ml\genann_act_sigmoid_cached`](../../docs/core_catalog/catalog/genann_genann.lmx#L45)
- [`ml\genann_act_tanh`](../../docs/core_catalog/catalog/genann_genann.lmx#L46)
- [`ml\genann_act_threshold`](../../docs/core_catalog/catalog/genann_genann.lmx#L47)
- [`ml\genann_init_sigmoid_lookup`](../../docs/core_catalog/catalog/genann_genann.lmx#L52)
- [`ml\local_adv_relu_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L178)
- [`ml\local_adv_relu_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L179)
- [`ml\local_hard_sigmoid_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L206)
- [`ml\local_hard_sigmoid_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L207)
- [`ml\local_hard_tanh_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L208)
- [`ml\local_hard_tanh_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L209)
- [`ml\local_leaky_relu_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L210)
- [`ml\local_leaky_relu_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L211)
- [`ml\local_relu_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L227)
- [`ml\local_relu_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L228)
- [`ml\local_sigmoid_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L229)
- [`ml\local_sigmoid_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L230)
- [`ml\local_softmax_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L231)
- [`ml\local_softmax_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L232)
- [`ml\local_tanh_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L239)
- [`ml\local_tanh_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L240)
- [`ml\softmax_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L306)
- [`ml\softmax_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L307)
- [`ml\softmax_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L308)

<a id="example-capi_44616543c9845426"></a>
### Пример: `ml\genann_act_linear`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/genann_genann.help.lmx)

<a id="purpose-convolution"></a>
## Свёртки и pooling

- [`ml\AvgPool`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L65)
- [`ml\Conv2D`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L68)
- [`ml\Conv2DTrans`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L69)
- [`ml\DW_Conv2D`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L71)
- [`ml\GlobalAvgPool`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L74)
- [`ml\GlobalMaxPool`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L75)
- [`ml\GlobalSumPool`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L76)
- [`ml\MaxPool`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L82)
- [`ml\SumPool`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L92)
- [`ml\avgpool_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L115)
- [`ml\avgpool_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L116)
- [`ml\avgpool_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L117)
- [`ml\avgpooling_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L118)
- [`ml\conv2d_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L129)
- [`ml\conv2d_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L130)
- [`ml\conv2d_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L131)
- [`ml\conv2d_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L132)
- [`ml\conv2d_trans_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L133)
- [`ml\conv2d_trans_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L134)
- [`ml\conv2d_trans_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L135)
- [`ml\conv_output_length`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L136)
- [`ml\conv_trans_output_length`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L137)
- [`ml\dw_conv2d_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L149)
- [`ml\dw_conv2d_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L150)
- [`ml\dw_conv2d_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L151)
- [`ml\global_avgpool_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L158)
- [`ml\global_maxpool_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L159)
- [`ml\global_pool_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L160)
- [`ml\global_sumpool_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L161)
- [`ml\kann_layer_conv1d`](../../docs/core_catalog/catalog/kann_kann.lmx#L147)
- [`ml\kann_layer_conv2d`](../../docs/core_catalog/catalog/kann_kann.lmx#L148)
- [`ml\kann_new_weight_conv1d`](../../docs/core_catalog/catalog/kann_kann.lmx#L171)
- [`ml\kann_new_weight_conv2d`](../../docs/core_catalog/catalog/kann_kann.lmx#L172)
- [`ml\local_avepool_q15_CHW`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L180)
- [`ml\local_avepool_q15_HWC`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L181)
- [`ml\local_avepool_q7_CHW`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L182)
- [`ml\local_avepool_q7_HWC`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L183)
- [`ml\local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L184)
- [`ml\local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L185)
- [`ml\local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L186)
- [`ml\local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L187)
- [`ml\local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L188)
- [`ml\local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L189)
- [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L194)
- [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L195)
- [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L196)
- [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L197)
- [`ml\local_maxpool_q15_CHW`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L212)
- [`ml\local_maxpool_q15_HWC`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L213)
- [`ml\local_maxpool_q7_CHW`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L214)
- [`ml\local_maxpool_q7_HWC`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L215)
- [`ml\local_sumpool_q15_CHW`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L235)
- [`ml\local_sumpool_q15_HWC`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L236)
- [`ml\local_sumpool_q7_CHW`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L237)
- [`ml\local_sumpool_q7_HWC`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L238)
- [`ml\maxpool_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L253)
- [`ml\maxpool_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L254)
- [`ml\maxpool_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L255)
- [`ml\sumpool_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L312)
- [`ml\sumpool_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L313)
- [`ml\sumpool_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L314)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

- [`ml\gru_cell_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L162)
- [`ml\gru_cell_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L163)
- [`ml\gru_cell_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L164)
- [`ml\gru_cell_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L165)
- [`ml\kann_layer_gru`](../../docs/core_catalog/catalog/kann_kann.lmx#L154)
- [`ml\kann_layer_gru2`](../../docs/core_catalog/catalog/kann_kann.lmx#L155)
- [`ml\kann_layer_lstm`](../../docs/core_catalog/catalog/kann_kann.lmx#L159)
- [`ml\kann_layer_rnn`](../../docs/core_catalog/catalog/kann_kann.lmx#L160)
- [`ml\kann_layer_rnn2`](../../docs/core_catalog/catalog/kann_kann.lmx#L161)
- [`ml\kann_rnn_end`](../../docs/core_catalog/catalog/kann_kann.lmx#L173)
- [`ml\kann_rnn_start`](../../docs/core_catalog/catalog/kann_kann.lmx#L174) — Подготовить RNN к непрерывной подаче данных.
- [`ml\lstm_cell_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L249)
- [`ml\lstm_cell_q7_q15_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L250)
- [`ml\lstm_cell_q7_q15_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L251)
- [`ml\lstm_cell_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L252)
- [`ml\rnn_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L292)
- [`ml\rnn_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L293)
- [`ml\rnn_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L294)
- [`ml\rnn_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L295)

<a id="purpose-model"></a>
## Построение и выполнение модели

- [`ml\BaseLayer`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L66)
- [`ml\Dense`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L72)
- [`ml\Input`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L77)
- [`ml\Lambda`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L78)
- [`ml\Output`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L87)
- [`ml\baselayer_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L119)
- [`ml\border`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L120)
- [`ml\check_model_version`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L124)
- [`ml\compute_error`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L44)
- [`ml\create_network`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L47)
- [`ml\default_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L141)
- [`ml\default_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L142)
- [`ml\dense_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L144)
- [`ml\dense_free`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L145)
- [`ml\dense_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L146)
- [`ml\dense_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L147)
- [`ml\dilation`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L148)
- [`ml\forward_propagation`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L48)
- [`ml\free_network`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L49)
- [`ml\genann_run`](../../docs/core_catalog/catalog/genann_genann.lmx#L55)
- [`ml\initialize_weights`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L50)
- [`ml\input_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L168)
- [`ml\input_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L169)
- [`ml\input_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L170)
- [`ml\io_init`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L172)
- [`ml\kann_eval`](../../docs/core_catalog/catalog/kann_kann.lmx#L141)
- [`ml\kann_eval_out`](../../docs/core_catalog/catalog/kann_kann.lmx#L142)
- [`ml\kann_layer_dense`](../../docs/core_catalog/catalog/kann_kann.lmx#L150)
- [`ml\kann_layer_dense2`](../../docs/core_catalog/catalog/kann_kann.lmx#L151)
- [`ml\kann_layer_dropout`](../../docs/core_catalog/catalog/kann_kann.lmx#L152)
- [`ml\kann_layer_dropout2`](../../docs/core_catalog/catalog/kann_kann.lmx#L153)
- [`ml\kann_layer_input`](../../docs/core_catalog/catalog/kann_kann.lmx#L156)
- [`ml\kernel`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L173)
- [`ml\load_network`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L51)
- [`ml\local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L202)
- [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L203)
- [`ml\local_fully_connected_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L204)
- [`ml\local_fully_connected_q7_opt`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L205)
- [`ml\model_compile`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L258)
- [`ml\model_delete`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L259)
- [`ml\model_delete_callback`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L260)
- [`ml\model_io_format`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L261)
- [`ml\model_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L262)
- [`ml\model_set_callback`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L263)
- [`ml\model_stat`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L264)
- [`ml\new_model`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L267)
- [`ml\nnom_predict`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L276)
- [`ml\output_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L278)
- [`ml\output_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L279)
- [`ml\output_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L280)
- [`ml\prediction_create`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L281)
- [`ml\prediction_delete`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L282)
- [`ml\prediction_end`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L283)
- [`ml\prediction_matrix`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L284)
- [`ml\prediction_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L285)
- [`ml\prediction_top_k`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L287)
- [`ml\save_network`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L52)
- [`ml\sequencial_compile`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L299)
- [`ml\shape`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L300)
- [`ml\shape_size`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L301)
- [`ml\simple_cell_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L304)
- [`ml\stride`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L309)
- [`ml\upsample_run`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L324)
- [`ml\xtpredict`](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx#L44)

<a id="example-capi_c55981e6d1e00d43"></a>
### Пример: `ml\compute_error`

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `output` | `3.0` — Фактический выход. |
| `expected_output` | `1.0` — Желаемый выход. |

В проверке примера ожидается: `2.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx)

<a id="example-capi_dc6db9b05e593795"></a>
### Пример: `ml\shape_size`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/nnom_nnom.help.lmx)

<a id="purpose-training"></a>
## Обучение и градиенты

- [`ml\backward_propagation`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L43)
- [`ml\compute_loss`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L45)
- [`ml\compute_loss_derivative`](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx#L46)
- [`ml\genann_train`](../../docs/core_catalog/catalog/genann_genann.lmx#L56)
- [`ml\kad_1minus`](../../docs/core_catalog/catalog/kann_kann.lmx#L49)
- [`ml\kad_add`](../../docs/core_catalog/catalog/kann_kann.lmx#L50)
- [`ml\kad_avg`](../../docs/core_catalog/catalog/kann_kann.lmx#L51)
- [`ml\kad_avg1d`](../../docs/core_catalog/catalog/kann_kann.lmx#L52)
- [`ml\kad_ce_bin`](../../docs/core_catalog/catalog/kann_kann.lmx#L53)
- [`ml\kad_ce_bin_neg`](../../docs/core_catalog/catalog/kann_kann.lmx#L54)
- [`ml\kad_ce_multi`](../../docs/core_catalog/catalog/kann_kann.lmx#L55)
- [`ml\kad_ce_multi_weighted`](../../docs/core_catalog/catalog/kann_kann.lmx#L56)
- [`ml\kad_check_grad`](../../docs/core_catalog/catalog/kann_kann.lmx#L57)
- [`ml\kad_clone`](../../docs/core_catalog/catalog/kann_kann.lmx#L58)
- [`ml\kad_cmul`](../../docs/core_catalog/catalog/kann_kann.lmx#L59)
- [`ml\kad_compile`](../../docs/core_catalog/catalog/kann_kann.lmx#L60)
- [`ml\kad_compile_array`](../../docs/core_catalog/catalog/kann_kann.lmx#L61) — Скомпилировать и линеаризовать вычислительный граф.
- [`ml\kad_concat`](../../docs/core_catalog/catalog/kann_kann.lmx#L62)
- [`ml\kad_concat_array`](../../docs/core_catalog/catalog/kann_kann.lmx#L63)
- [`ml\kad_const`](../../docs/core_catalog/catalog/kann_kann.lmx#L64)
- [`ml\kad_conv1d`](../../docs/core_catalog/catalog/kann_kann.lmx#L65)
- [`ml\kad_conv2d`](../../docs/core_catalog/catalog/kann_kann.lmx#L66)
- [`ml\kad_delete`](../../docs/core_catalog/catalog/kann_kann.lmx#L67)
- [`ml\kad_drand`](../../docs/core_catalog/catalog/kann_kann.lmx#L68)
- [`ml\kad_drand_normal`](../../docs/core_catalog/catalog/kann_kann.lmx#L69)
- [`ml\kad_dropout`](../../docs/core_catalog/catalog/kann_kann.lmx#L70)
- [`ml\kad_eval_at`](../../docs/core_catalog/catalog/kann_kann.lmx#L71) — Вычислить значение узла.
- [`ml\kad_eval_marked`](../../docs/core_catalog/catalog/kann_kann.lmx#L74)
- [`ml\kad_exp`](../../docs/core_catalog/catalog/kann_kann.lmx#L75)
- [`ml\kad_feed`](../../docs/core_catalog/catalog/kann_kann.lmx#L76)
- [`ml\kad_grad`](../../docs/core_catalog/catalog/kann_kann.lmx#L77)
- [`ml\kad_len`](../../docs/core_catalog/catalog/kann_kann.lmx#L85)
- [`ml\kad_load`](../../docs/core_catalog/catalog/kann_kann.lmx#L86)
- [`ml\kad_log`](../../docs/core_catalog/catalog/kann_kann.lmx#L87)
- [`ml\kad_matmul`](../../docs/core_catalog/catalog/kann_kann.lmx#L88)
- [`ml\kad_max`](../../docs/core_catalog/catalog/kann_kann.lmx#L89)
- [`ml\kad_max1d`](../../docs/core_catalog/catalog/kann_kann.lmx#L90)
- [`ml\kad_max2d`](../../docs/core_catalog/catalog/kann_kann.lmx#L91)
- [`ml\kad_mse`](../../docs/core_catalog/catalog/kann_kann.lmx#L92)
- [`ml\kad_mul`](../../docs/core_catalog/catalog/kann_kann.lmx#L93)
- [`ml\kad_n_pivots`](../../docs/core_catalog/catalog/kann_kann.lmx#L94)
- [`ml\kad_print_graph`](../../docs/core_catalog/catalog/kann_kann.lmx#L96)
- [`ml\kad_rand`](../../docs/core_catalog/catalog/kann_kann.lmx#L97)
- [`ml\kad_reduce_mean`](../../docs/core_catalog/catalog/kann_kann.lmx#L98)
- [`ml\kad_reduce_sum`](../../docs/core_catalog/catalog/kann_kann.lmx#L99)
- [`ml\kad_relu`](../../docs/core_catalog/catalog/kann_kann.lmx#L100)
- [`ml\kad_reshape`](../../docs/core_catalog/catalog/kann_kann.lmx#L101)
- [`ml\kad_reverse`](../../docs/core_catalog/catalog/kann_kann.lmx#L102)
- [`ml\kad_rng`](../../docs/core_catalog/catalog/kann_kann.lmx#L103)
- [`ml\kad_sample_normal`](../../docs/core_catalog/catalog/kann_kann.lmx#L104)
- [`ml\kad_save`](../../docs/core_catalog/catalog/kann_kann.lmx#L105)
- [`ml\kad_saxpy`](../../docs/core_catalog/catalog/kann_kann.lmx#L106)
- [`ml\kad_select`](../../docs/core_catalog/catalog/kann_kann.lmx#L107)
- [`ml\kad_sigm`](../../docs/core_catalog/catalog/kann_kann.lmx#L108)
- [`ml\kad_sin`](../../docs/core_catalog/catalog/kann_kann.lmx#L109)
- [`ml\kad_size_const`](../../docs/core_catalog/catalog/kann_kann.lmx#L110)
- [`ml\kad_size_var`](../../docs/core_catalog/catalog/kann_kann.lmx#L111)
- [`ml\kad_slice`](../../docs/core_catalog/catalog/kann_kann.lmx#L112)
- [`ml\kad_softmax`](../../docs/core_catalog/catalog/kann_kann.lmx#L113)
- [`ml\kad_square`](../../docs/core_catalog/catalog/kann_kann.lmx#L114)
- [`ml\kad_srand`](../../docs/core_catalog/catalog/kann_kann.lmx#L115)
- [`ml\kad_stack`](../../docs/core_catalog/catalog/kann_kann.lmx#L116)
- [`ml\kad_stdnorm`](../../docs/core_catalog/catalog/kann_kann.lmx#L117)
- [`ml\kad_sub`](../../docs/core_catalog/catalog/kann_kann.lmx#L118)
- [`ml\kad_switch`](../../docs/core_catalog/catalog/kann_kann.lmx#L119)
- [`ml\kad_sync_dim`](../../docs/core_catalog/catalog/kann_kann.lmx#L120)
- [`ml\kad_tanh`](../../docs/core_catalog/catalog/kann_kann.lmx#L121)
- [`ml\kad_trap_fe`](../../docs/core_catalog/catalog/kann_kann.lmx#L122)
- [`ml\kad_unroll`](../../docs/core_catalog/catalog/kann_kann.lmx#L123) — Развернуть рекуррентный вычислительный граф.
- [`ml\kad_var`](../../docs/core_catalog/catalog/kann_kann.lmx#L125)
- [`ml\kann_cost`](../../docs/core_catalog/catalog/kann_kann.lmx#L132) — Вычислить функцию потерь и при необходимости градиенты.
- [`ml\kann_cost_fnn1`](../../docs/core_catalog/catalog/kann_kann.lmx#L133)
- [`ml\kann_grad_clip`](../../docs/core_catalog/catalog/kann_kann.lmx#L146)
- [`ml\kann_layer_cost`](../../docs/core_catalog/catalog/kann_kann.lmx#L149)
- [`ml\kann_train_fnn1`](../../docs/core_catalog/catalog/kann_kann.lmx#L183)
- [`ml\kann_train_fnn1b`](../../docs/core_catalog/catalog/kann_kann.lmx#L184)
- [`ml\xttrain`](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx#L47)

<a id="example-capi_7ad113e4ebee4519"></a>
### Пример: `ml\kad_len`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/kann_kann.help.lmx)

<a id="example-capi_4fb2d4d5251fa733"></a>
### Пример: `ml\xttrain`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx)

<a id="purpose-utilities"></a>
## Параметры и служебные операции

- [`ml\UpSample`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L94)
- [`ml\genann_randomize`](../../docs/core_catalog/catalog/genann_genann.lmx#L53)
- [`ml\kann_RMSprop`](../../docs/core_catalog/catalog/kann_kann.lmx#L126)
- [`ml\kann_apply1`](../../docs/core_catalog/catalog/kann_kann.lmx#L127)
- [`ml\kann_apply1_to`](../../docs/core_catalog/catalog/kann_kann.lmx#L128)
- [`ml\kann_class_error`](../../docs/core_catalog/catalog/kann_kann.lmx#L129)
- [`ml\kann_feed_dim`](../../docs/core_catalog/catalog/kann_kann.lmx#L144) — Получить размер входного узла при размере мини-пакета 1.
- [`ml\kann_find`](../../docs/core_catalog/catalog/kann_kann.lmx#L145)
- [`ml\kann_mt`](../../docs/core_catalog/catalog/kann_kann.lmx#L164) — Включить или выключить многопоточность; требуется pthread.
- [`ml\kann_shuffle`](../../docs/core_catalog/catalog/kann_kann.lmx#L178)
- [`ml\kann_switch`](../../docs/core_catalog/catalog/kann_kann.lmx#L182) — Переключить сеть между обучением и предсказанием; действует при наличии узлов переключения.
- [`ml\kann_unroll`](../../docs/core_catalog/catalog/kann_kann.lmx#L185)
- [`ml\kann_unroll_array`](../../docs/core_catalog/catalog/kann_kann.lmx#L186)
- [`ml\local_q15_to_q7`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L224)
- [`ml\local_q7_to_q15`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L225)
- [`ml\local_q7_to_q15_no_shift`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L226)
- [`ml\nnom_alignto`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L269)
- [`ml\nnom_hook_length`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L271)
- [`ml\nnom_io_length`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L272)
- [`ml\nnom_set_static_buf`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L277)
- [`ml\simple_cell_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L302)
- [`ml\simple_cell_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L305)
- [`ml\upsample_build`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L323)
- [`ml\upsample_s`](../../docs/core_catalog/catalog/nnom_nnom.lmx#L325)
- [`ml\xtbuild`](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx#L41)
- [`ml\xtprint`](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx#L45)

[Все группы операторов](../operators.ru.md)
