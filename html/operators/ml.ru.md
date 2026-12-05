# Машинное обучение

Машинное обучение — библиотеки Genann, KANN, Neural Network (afan0918), NNoM и Tinn.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ml`.

Работа с моделью состоит из подготовки данных и структуры сети, прямого вычисления, а при обучении — вычисления ошибки и обновления параметров. Формы тензоров, типы значений и память промежуточных результатов задаются конкретной моделью.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Genann | [Справка](../../docs/core_catalog/bindings/genann_genann.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L300) | genann реализует небольшие полносвязные нейронные сети с выбираемыми функциями активации. |
| KANN | [Справка](../../docs/core_catalog/bindings/kann_kann.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L555) | Построение вычислительных графов нейронных сетей и автоматического дифференцирования с явными размерностями узлов. |
| Neural Network (afan0918) | [Справка](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L7) | Построение и обучение полносвязных нейронных сетей. |
| Tinn | [Справка](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L9706) | Обучение сети с одним скрытым слоем. |
| NNoM | [Справка](../../docs/core_catalog/bindings/nnom_nnom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L5853) | Компактное исполнение нейронных сетей для встраиваемых систем. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Вызов `genann_act_linear` с результатом `BridgeData\CallResult`](../../docs/core_catalog/signatures/examples/usage.lm2#L12)
- [Привязка `LinearActivation\apply` к сигнатуре `genann_actfun`](../../docs/core_catalog/signatures/examples/usage.lm2#L32)
- [Создание адаптера callback для `genann_actfun`](../../docs/core_catalog/signatures/examples/usage.lm2#L53)

### Вызов линейной активации

Контекст и указатель `ann` передаются в подготовленном виде. Именованная сигнатура связывает аргументы с методом адаптера; результат возвращается как `BridgeData\CallResult`. Линейная активация сохраняет переданное значение: для `3.25` результат равен `3.25`.

```lmx
TypedSignatureExample:
    @: context
    @BridgeAbi\Pointer: ann
    double: value
    return: @BridgeData\CallResult
    run:
        throws: BridgeLowerError
        @C99Signatures_genann_genann\Facades\genann_act_linear: linear @ml\genann_act_linear
        return: linear(context := context, arg_ann := ann, arg_a := value)
```

### LMX-метод с сигнатурой callback

`LinearActivation\apply` — обычный метод LMX, возвращающий свой числовой аргумент. `CallbackSignatureExample` связывает его с `genann_actfun` и вызывает через это имя.

```lmx
LinearActivation:
    @BridgeAbi\Pointer: arg_ann
    double: arg_a
    return: double
    apply:
        return: arg_a

CallbackSignatureExample:
    @BridgeAbi\Pointer: ann
    double: value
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

| Аргументы | Назначение и использование |
| --- | --- |
| `inputs`, `hidden_layers`, `hidden`, `outputs` | Размеры genann: число входов, скрытых слоёв, нейронов скрытого слоя и выходов. |
| `ann`, `a` | Исходная сеть при копировании либо сеть, к которой привязывают данные. |
| `shape`, `p_in`, `p_out` | Форма H×W×C и буферы перестановки CHW↔HWC с одинаковым числом элементов. |
| `num_dim`, `n_d`, `dim`, `shape`, `dec_bit`, `bitwidth` | Число осей, размеры, число дробных битов и разрядность элементов создаваемого тензора. |
| `src`, `des`, `offset`, `flag`, `x` | Источник/назначение копирования, смещение и флаги; при привязке входов сети `x` содержит адреса данных. |

- [`ml\chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L6018)
- [`ml\genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L371)
- [`ml\genann_init`](../../docs/core_catalog/bindings/ml.lm2#L309)
- [`ml\hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L6023)
- [`ml\kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L917)
- [`ml\kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1022) — Скопировать внутренние значения обратно в узел.
- [`ml\kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1366) — Связать массивы `float` с входными узлами.
- [`ml\kann_new`](../../docs/core_catalog/bindings/ml.lm2#L973) — Создать сеть из вычислительного графа.
- [`ml\kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L561)
- [`ml\kann_new_leaf`](../../docs/core_catalog/bindings/ml.lm2#L1417)
- [`ml\kann_new_leaf2`](../../docs/core_catalog/bindings/ml.lm2#L1334)
- [`ml\kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1403)
- [`ml\kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L607)
- [`ml\new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L6036)
- [`ml\nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7648)
- [`ml\nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L7681)
- [`ml\tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7169)
- [`ml\tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7174)
- [`ml\tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7579)
- [`ml\tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7179)
- [`ml\tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L6207)
- [`ml\tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L6133)
- [`ml\tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7584)
- [`ml\tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7589)


<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `ann`, `a`, `d`, `cell` | Тензор, сеть, набор данных или RNN-cell, ресурсы которых освобождаются. |
| `p`, `size` | Освобождаемый блок либо требуемый размер нового блока в байтах. |

- [`ml\delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7574)
- [`ml\genann_free`](../../docs/core_catalog/bindings/ml.lm2#L376)
- [`ml\kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1516)
- [`ml\kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1438)
- [`ml\kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1443)
- [`ml\nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L7524)
- [`ml\nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7643)
- [`ml\simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7007)
- [`ml\xtfree`](../../docs/core_catalog/bindings/ml.lm2#L9774)


<a id="family-data"></a>
### Данные и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `ann` | Сеть для сохранения; загрузка возвращает созданную сеть. |
| `fn`, `path`, `fp`, `in`, `out` | Имя файла или открытый поток для чтения/записи модели и данных. |

- [`ml\genann_read`](../../docs/core_catalog/bindings/ml.lm2#L418)
- [`ml\genann_write`](../../docs/core_catalog/bindings/ml.lm2#L408)
- [`ml\kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L1526)
- [`ml\kann_load`](../../docs/core_catalog/bindings/ml.lm2#L1531)
- [`ml\kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1552)
- [`ml\kann_save`](../../docs/core_catalog/bindings/ml.lm2#L1542)
- [`ml\kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L1574)
- [`ml\xtload`](../../docs/core_catalog/bindings/ml.lm2#L9785)
- [`ml\xtsave`](../../docs/core_catalog/bindings/ml.lm2#L9737)


<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.


<a id="family-nn-shape"></a>
### Преобразования формы

| Аргументы | Назначение и использование |
| --- | --- |
| `Im_in`, `Im_out` | Входной и выходной массивы изображения; CHW/HWC в имени задаёт порядок осей. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Ширина, высота и число каналов входа, ширина/высота выхода. Буферы вмещают произведение своих размеров. |
| `padding_top`, `padding_bottom`, `padding_left`, `padding_right`, `pad` | Число элементов на каждой границе при дополнении или обрезке изображения. |
| `layer`, `config`, `axis` | Слой, его конфигурация и выбранная ось при преобразовании формы. |

- [`ml\Concat`](../../docs/core_catalog/bindings/ml.lm2#L5956)
- [`ml\Cropping`](../../docs/core_catalog/bindings/ml.lm2#L6930)
- [`ml\Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6857)
- [`ml\ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L6935)
- [`ml\concat_build`](../../docs/core_catalog/bindings/ml.lm2#L7239)
- [`ml\concat_run`](../../docs/core_catalog/bindings/ml.lm2#L7244)
- [`ml\concat_s`](../../docs/core_catalog/bindings/ml.lm2#L7048)
- [`ml\cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L7274)
- [`ml\cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L7279)
- [`ml\cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L7063)
- [`ml\flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L7319)
- [`ml\flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L7324)
- [`ml\flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L7078)
- [`ml\local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L6483)
- [`ml\local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L6488)
- [`ml\local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L6493)
- [`ml\local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L6498)
- [`ml\local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L6503)
- [`ml\local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L6508)
- [`ml\local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L6513)
- [`ml\local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L6518)
- [`ml\reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L7369)
- [`ml\reshape_free`](../../docs/core_catalog/bindings/ml.lm2#L7374)
- [`ml\reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L7379)
- [`ml\reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L7128)
- [`ml\zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L7434)
- [`ml\zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L7439)
- [`ml\zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L7158)


<a id="family-nn-pointwise-2"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `Im_in`, `Im_out` | Входной и выходной массивы изображения; CHW/HWC в имени задаёт порядок осей. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Ширина, высота и число каналов входа, ширина/высота выхода. Буферы вмещают произведение своих размеров. |
| `dim_kernel_x`, `dim_kernel_y` | Коэффициенты повторения по ширине и высоте при upsampling. |
| `bufferA` | Рабочая память low-level операции; размер соответствует выбранной форме q7/q15 и форме изображения. |

- [`ml\local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L6538)
- [`ml\local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L6543)
- [`ml\local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L6548)
- [`ml\local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L6553)


<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.

| Аргументы | Назначение и использование |
| --- | --- |
| `pSrcA`, `pSrcB`, `p_src`, `pV`, `pM` | Входные массивы; в fully-connected/vect-mat формах `pV` имеет `dim_vec` элементов, `pM` — `num_of_rows × dim_vec`. |
| `pDst`, `p_dst`, `pOut` | Буфер результата; матрично-векторная форма пишет `num_of_rows` значений. |
| `blockSize`, `block_size`, `num_block` | Число элементов одного блока и число блоков. |
| `out_shift`, `oshift` | Правый сдвиг результата для выбранного fixed-point масштаба. |
| `layer`, `config` | Слой и его конфигурация в высокоуровневых формах. |

- [`ml\Add`](../../docs/core_catalog/bindings/ml.lm2#L5899)
- [`ml\Mult`](../../docs/core_catalog/bindings/ml.lm2#L5904)
- [`ml\Sub`](../../docs/core_catalog/bindings/ml.lm2#L5909)
- [`ml\add_run`](../../docs/core_catalog/bindings/ml.lm2#L7219)
- [`ml\add_s`](../../docs/core_catalog/bindings/ml.lm2#L7033)
- [`ml\io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L7599)
- [`ml\kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1584)
- [`ml\kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1596)
- [`ml\local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L6300)
- [`ml\local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L6166)
- [`ml\local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L6171)
- [`ml\local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L6271)
- [`ml\local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L6276)
- [`ml\local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L6281)
- [`ml\local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L6286)
- [`ml\local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L6176)
- [`ml\local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L6181)
- [`ml\local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L6051)
- [`ml\local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L6056)
- [`ml\local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L6061)
- [`ml\local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L6066)
- [`ml\local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L6071)
- [`ml\local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L6076)
- [`ml\local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L6186)
- [`ml\local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L6191)
- [`ml\mult_run`](../../docs/core_catalog/bindings/ml.lm2#L7354)
- [`ml\mult_s`](../../docs/core_catalog/bindings/ml.lm2#L7118)
- [`ml\prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7549)
- [`ml\sub_run`](../../docs/core_catalog/bindings/ml.lm2#L7409)
- [`ml\sub_s`](../../docs/core_catalog/bindings/ml.lm2#L7143)

<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.


<a id="family-nn-pointwise-3"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size` | Массив из `size` значений; low-level activation меняет их на месте. |
| `x`, `a`, `ann` | Скалярный аргумент activation либо сеть для activation callback genann. |
| `dec_bit`, `int_width` | Положение двоичной точки: число дробных либо целых битов fixed-point входа. |
| `alpha`, `negative_slope`, `max`, `threshold` | Наклон отрицательной части ReLU, верхний предел и порог. |
| `act`, `layer`, `tensor` | Объект activation, слой или тензор, к которому её применяют. |

- [`ml\Activation`](../../docs/core_catalog/bindings/ml.lm2#L6946)
- [`ml\AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L5876)
- [`ml\LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L5859)
- [`ml\ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6877)
- [`ml\Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L5920)
- [`ml\TanH`](../../docs/core_catalog/bindings/ml.lm2#L5925)
- [`ml\act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L5888)
- [`ml\act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L5982)
- [`ml\act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L5930)
- [`ml\act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L5935)
- [`ml\act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L5864)
- [`ml\act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6887)
- [`ml\act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L5940)
- [`ml\act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L5945)
- [`ml\act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L6962)
- [`ml\activation_function`](../../docs/core_catalog/bindings/ml.lm2#L27)
- [`ml\activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L32)
- [`ml\activation_run`](../../docs/core_catalog/bindings/ml.lm2#L7214)
- [`ml\genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L321)
- [`ml\genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L326)
- [`ml\genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L331)
- [`ml\genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L336)
- [`ml\genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L341)
- [`ml\genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L346)
- [`ml\genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L381)
- [`ml\local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L6117)
- [`ml\local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6103)
- [`ml\local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L6682)
- [`ml\local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6687)
- [`ml\local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L6692)
- [`ml\local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6697)
- [`ml\local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L6146)
- [`ml\local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6151)
- [`ml\local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L6664)
- [`ml\local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6669)
- [`ml\local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L6754)
- [`ml\local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6709)
- [`ml\local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L6759)
- [`ml\local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6714)

<a id="example-capi_44616543c9845426"></a>
#### Пример: `ml\genann_act_linear`

Линейная активация точно сохраняет значение 3.25.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ml\genann\prepared\genann_act_linear(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ann` | Заимствованный указатель на живой объект `genann`. Линейная активация игнорирует этот аргумент; владение не передаётся. |
| `a` | `3.25` — Вход функции активации. |

В проверке примера ожидается: `3.25`.

[Пример на LMX](../../docs/core_catalog/bindings/genann_genann.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/genann_genann.help.lmx#L69)


<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `vec_in`, `dim_vec`, `p_out` | Входной вектор из `dim_vec` элементов и выход такой же длины для softmax. |
| `layer`, `config` | Слой нормализации и его параметры. |

- [`ml\Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6882)
- [`ml\local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L6357)
- [`ml\local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L6727)
- [`ml\softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L7399)
- [`ml\softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L7404)
- [`ml\softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L7138)


<a id="family-allocate-2"></a>
### Подготовка и освобождение памяти

**Аргументы:** `act`, `layer` — Объект activation или слой, выделенные ресурсы которого освобождаются.

- [`ml\act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6951)
- [`ml\activation_free`](../../docs/core_catalog/bindings/ml.lm2#L7209)


<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.


<a id="family-nn-pointwise-4"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `Im_in`, `Im_out` | Входной и выходной массивы изображения; CHW/HWC в имени задаёт порядок осей. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Ширина, высота и число каналов входа, ширина/высота выхода. Буферы вмещают произведение своих размеров. |
| `wt`, `ch_im_out`, `dim_kernel_x`, `dim_kernel_y` | Весовые ядра, число выходных каналов и ширина/высота ядра. |
| `padding_x`, `padding_y`, `stride_x`, `stride_y`, `dilation_x`, `dilation_y` | Дополнение границ, шаг окна и расстояние между элементами ядра по каждой оси. |
| `bias`, `bias_shift`, `out_shift` | Смещения выходных каналов, их левый сдвиг и правый сдвиг результата. |
| `bufferA` | Рабочая память выбранного low-level алгоритма. |

- [`ml\AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6900)
- [`ml\Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6801)
- [`ml\Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L6806)
- [`ml\DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6822)
- [`ml\GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6862)
- [`ml\GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6867)
- [`ml\GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6872)
- [`ml\MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6905)
- [`ml\SumPool`](../../docs/core_catalog/bindings/ml.lm2#L6910)
- [`ml\avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7229)
- [`ml\avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L7038)
- [`ml\conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L7259)
- [`ml\conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L7053)
- [`ml\conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L7269)
- [`ml\conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L7058)
- [`ml\dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L7314)
- [`ml\dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L7073)
- [`ml\global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L7083)
- [`ml\global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L7088)
- [`ml\global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L7093)
- [`ml\kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L596)
- [`ml\kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L584)
- [`ml\local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L6578)
- [`ml\local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L6583)
- [`ml\local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L6588)
- [`ml\local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L6593)
- [`ml\local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6389)
- [`ml\local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6394)
- [`ml\local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6427)
- [`ml\local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6432)
- [`ml\local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6437)
- [`ml\local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6442)
- [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6447)
- [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6452)
- [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6457)
- [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L6462)
- [`ml\local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L6627)
- [`ml\local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L6632)
- [`ml\local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L6637)
- [`ml\local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L6642)
- [`ml\local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L6598)
- [`ml\local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L6603)
- [`ml\local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L6647)
- [`ml\local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L6652)
- [`ml\maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7349)
- [`ml\maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L7113)
- [`ml\sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7419)
- [`ml\sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L7148)


<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `layer`, `in` | Существующий слой либо входной узел при построении слоя свёртки. |
| `n_flt`, `filter_size`, `k_size`, `k_rows`, `k_cols`, `input_length` | Число фильтров, размеры ядра и длина входа. |
| `stride`, `stride_r`, `stride_c`, `padding`, `pad`, `pad_r`, `pad_c`, `dilation` | Шаг, дополнение границ и dilation по соответствующим осям. |

- [`ml\avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7224)
- [`ml\avgpooling_build`](../../docs/core_catalog/bindings/ml.lm2#L7234)
- [`ml\conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L7249)
- [`ml\conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L7264)
- [`ml\conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6837)
- [`ml\conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6842)
- [`ml\dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L7309)
- [`ml\global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L7329)
- [`ml\kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1115)
- [`ml\kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1150)
- [`ml\maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7344)
- [`ml\sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7414)


<a id="family-allocate-3"></a>
### Подготовка и освобождение памяти

**Аргументы:** `layer` — Слой свёртки, рабочая память которого освобождается.

- [`ml\conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L7254)


<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `cell`, `layer`, `config` | Рекуррентная ячейка/слой и её конфигурация. |
| `in`, `h0`, `n1`, `rnn_flag` | Входной узел, начальное скрытое состояние, число нейронов и режим рекуррентной обработки. |
| `offset`, `par` | Смещение и массив параметров при построении слоя из существующих весов. |

- [`ml\gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L6972)
- [`ml\gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L6977)
- [`ml\gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L6982)
- [`ml\gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L7098)
- [`ml\kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1046)
- [`ml\kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1313)
- [`ml\kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1051)
- [`ml\kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1056)
- [`ml\kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1318)
- [`ml\kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1453)
- [`ml\kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1458) — Подготовить RNN к непрерывной подаче данных.
- [`ml\lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L6987)
- [`ml\lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L6992)
- [`ml\lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L6997)
- [`ml\lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L7108)
- [`ml\rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L7384)
- [`ml\rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L7389)
- [`ml\rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L7394)
- [`ml\rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L7023)

<a id="purpose-model"></a>
## Построение и выполнение модели


<a id="family-layer-2"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `network`, `layer`, `pre` | Модель, слой и предшествующий слой/узел графа. |
| `input`, `in`, `input_shape`, `output_shape` | Данные/узел входа и формы входного/выходного тензоров. |
| `output_unit`, `n1`, `w`, `b`, `par`, `offset` | Число нейронов, веса, смещения либо блок параметров с указанной начальной позицией. |
| `p_buf` | Предоставленная память для размещения модели/её рабочих данных. |
| `prob` | Вероятность для dropout-слоя. |

- [`ml\BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6852)
- [`ml\Dense`](../../docs/core_catalog/bindings/ml.lm2#L6772)
- [`ml\Input`](../../docs/core_catalog/bindings/ml.lm2#L5994)
- [`ml\Output`](../../docs/core_catalog/bindings/ml.lm2#L6005)
- [`ml\baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L7043)
- [`ml\check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7672)
- [`ml\default_build`](../../docs/core_catalog/bindings/ml.lm2#L7284)
- [`ml\dense_build`](../../docs/core_catalog/bindings/ml.lm2#L7294)
- [`ml\dense_run`](../../docs/core_catalog/bindings/ml.lm2#L7304)
- [`ml\dense_s`](../../docs/core_catalog/bindings/ml.lm2#L7068)
- [`ml\forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L129)
- [`ml\input_build`](../../docs/core_catalog/bindings/ml.lm2#L7334)
- [`ml\input_run`](../../docs/core_catalog/bindings/ml.lm2#L7339)
- [`ml\input_s`](../../docs/core_catalog/bindings/ml.lm2#L7103)
- [`ml\kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L939)
- [`ml\kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1298)
- [`ml\kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L866)
- [`ml\kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L1284)
- [`ml\kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L571)
- [`ml\model_compile`](../../docs/core_catalog/bindings/ml.lm2#L7491)
- [`ml\model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7459)
- [`ml\model_run`](../../docs/core_catalog/bindings/ml.lm2#L7464)
- [`ml\model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L6088)
- [`ml\model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7469)
- [`ml\new_model`](../../docs/core_catalog/bindings/ml.lm2#L7474)
- [`ml\nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L7503)
- [`ml\output_build`](../../docs/core_catalog/bindings/ml.lm2#L7359)
- [`ml\output_run`](../../docs/core_catalog/bindings/ml.lm2#L7364)
- [`ml\output_s`](../../docs/core_catalog/bindings/ml.lm2#L7123)
- [`ml\prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L6221)
- [`ml\prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7539)
- [`ml\prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7544)
- [`ml\prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L6741)
- [`ml\prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7554)
- [`ml\xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L9726)


<a id="family-nn-pointwise-5"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `ann`, `inputs` | Сеть genann и входной массив длины `ann.inputs`; результат `genann_run` относится к внутреннему буферу сети. |
| `pV`, `pM`, `dim_vec`, `num_of_rows` | Вектор длины `dim_vec` и матрица весов `num_of_rows × dim_vec`. |
| `bias`, `bias_shift`, `out_shift`, `pOut`, `vec_buffer` | Смещения и fixed-point сдвиги, выход из `num_of_rows` значений и рабочий буфер. |
| `run`, `build`, `free`, `parameters` | Callback выполнения, подготовки и освобождения пользовательского слоя Lambda и его данные. |
| `top`, `bottom`, `left`, `right`, `h`, `w` | Размеры границ или пространственных осей, задаваемые конструкторами параметров. |
| `output`, `expected_output` | Полученный и ожидаемый скалярные результаты при вычислении ошибки. |

- [`ml\Lambda`](../../docs/core_catalog/bindings/ml.lm2#L5970)
- [`ml\border`](../../docs/core_catalog/bindings/ml.lm2#L7661)
- [`ml\compute_error`](../../docs/core_catalog/bindings/ml.lm2#L140)
- [`ml\create_network`](../../docs/core_catalog/bindings/ml.lm2#L46)
- [`ml\default_run`](../../docs/core_catalog/bindings/ml.lm2#L7289)
- [`ml\dilation`](../../docs/core_catalog/bindings/ml.lm2#L7611)
- [`ml\genann_run`](../../docs/core_catalog/bindings/ml.lm2#L397)
- [`ml\initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L59)
- [`ml\io_init`](../../docs/core_catalog/bindings/ml.lm2#L7514)
- [`ml\kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1379)
- [`ml\kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1448)
- [`ml\kernel`](../../docs/core_catalog/bindings/ml.lm2#L7616)
- [`ml\local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L6240)
- [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L6245)
- [`ml\local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L6250)
- [`ml\local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L6255)
- [`ml\sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L7479)
- [`ml\simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7012)
- [`ml\stride`](../../docs/core_catalog/bindings/ml.lm2#L7621)
- [`ml\upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L7429)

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
            return: ml\compute_error(output := output; expected_output := expected_output)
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

[Пример на LMX](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx#L63)


<a id="family-allocate-4"></a>
### Подготовка и освобождение памяти

**Аргументы:** `m`, `layer`, `network`, `pre` — Модель, слой или связанное состояние для завершения работы и освобождения памяти.

- [`ml\dense_free`](../../docs/core_catalog/bindings/ml.lm2#L7299)
- [`ml\free_network`](../../docs/core_catalog/bindings/ml.lm2#L107)
- [`ml\model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7449)
- [`ml\model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7454)
- [`ml\prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7534)


<a id="family-data-2"></a>
### Данные и сериализация

**Аргументы:** `network`, `filename` — Сеть и имя файла; сохранение читает сеть, загрузка создаёт её из файла.

- [`ml\load_network`](../../docs/core_catalog/bindings/ml.lm2#L97)
- [`ml\save_network`](../../docs/core_catalog/bindings/ml.lm2#L118)


<a id="family-nn-shape-2"></a>
### Преобразования формы

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `w`, `c` | Высота, ширина и число каналов; размер тензора равен `h × w × c`. |
| `s` | Структура формы, для которой вычисляется число элементов. |

- [`ml\shape`](../../docs/core_catalog/bindings/ml.lm2#L7633)
- [`ml\shape_size`](../../docs/core_catalog/bindings/ml.lm2#L7564)

<a id="example-capi_dc6db9b05e593795"></a>
#### Пример: `ml\shape_size`

Вычисление числа скалярных элементов при высоте 2, ширине 3 и четырёх каналах.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ml\nnom\prepared\shape_size(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_s` | Живой нативный `nnom_3d_shape_t` с `h = 2`, `w = 3`, `c = 4`, созданный через `shape(2,3,4)` или эквивалентный допустимый нативный инициализатор. |

Условия примера:

- Все размеры достаточно малы, чтобы их произведение помещалось в `size_t`.
- `shape_size` заимствует описание формы и не выделяет тензор.

В проверке примера ожидается: `24`.

[Пример на LMX](../../docs/core_catalog/bindings/nnom_nnom.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/nnom_nnom.help.lmx#L63)


<a id="purpose-training"></a>
## Обучение и градиенты

Прямой проход вычисляет результат модели, функция ошибки сравнивает его с целью, а обратный проход получает градиенты. Обновление параметров использует выбранный алгоритм и его состояние.


<a id="family-train"></a>
### Вычисление ошибки и обучение

| Аргументы | Назначение и использование |
| --- | --- |
| `ann`, `network` | Обучаемая сеть; вызов изменяет её веса. |
| `inputs`, `desired_outputs`, `_x`, `_y`, `n`, `length` | Входные примеры, целевые выходы и число примеров; длина каждого вектора соответствует входу/выходу сети. |
| `learning_rate`, `lr`, `mini_size` | Шаг обучения и размер mini-batch. |
| `min_epoch`, `max_epoch`, `max_drop_streak`, `frac_val` | Границы числа эпох, предел ухудшений для остановки и доля validation-выборки. |
| `output`, `expected_output`, `loss_function` | Фактический/ожидаемый выход и выбранная функция ошибки. |

- [`ml\backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L72)
- [`ml\compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L86)
- [`ml\compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L15)
- [`ml\genann_train`](../../docs/core_catalog/bindings/ml.lm2#L360)
- [`ml\kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L885)
- [`ml\kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L905)
- [`ml\xttrain`](../../docs/core_catalog/bindings/ml.lm2#L9751)

<a id="example-capi_4fb2d4d5251fa733"></a>
#### Пример: `ml\xttrain`

Сеть 1-1-1 с нулевыми весами и смещениями предсказывает 0.5; для цели 0.5 ошибка нулевая.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ml\tinn\prepared\xttrain(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx#L62) · [Тест на LMX](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx#L83)


<a id="family-graph"></a>
### Построение графа вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `w` | Входные узлы графа, включая операнды и веса. |
| `n`, `n_d`, `d`, `n_node`, `n_roots`, `batch_size` | Число операндов, осей и их размеры, узлов/корней графа либо примеров batch согласно конструктору. |
| `stride`, `pad`, `kernel_size`, `r_stride`, `c_stride`, `r_pad`, `c_pad` | Шаги, размеры окон и дополнение границ пространственных операций. |
| `v` | Массив данных листового узла; размеры берутся из описанной формы. |
| `fp` | Поток сериализации графа. |

- [`ml\kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1628)
- [`ml\kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1700)
- [`ml\kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L755)
- [`ml\kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1095)
- [`ml\kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1705)
- [`ml\kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1710)
- [`ml\kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1715)
- [`ml\kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1618)
- [`ml\kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L789)
- [`ml\kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L811)
- [`ml\kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1720)
- [`ml\kad_compile`](../../docs/core_catalog/bindings/ml.lm2#L985)
- [`ml\kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L1187) — Скомпилировать и линеаризовать вычислительный граф.
- [`ml\kad_const`](../../docs/core_catalog/bindings/ml.lm2#L997)
- [`ml\kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1254)
- [`ml\kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1270)
- [`ml\kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L701)
- [`ml\kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1501)
- [`ml\kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1506)
- [`ml\kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1689)
- [`ml\kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L794) — Вычислить значение узла.
- [`ml\kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L706)
- [`ml\kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1633)
- [`ml\kad_feed`](../../docs/core_catalog/bindings/ml.lm2#L632)
- [`ml\kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L799)
- [`ml\kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1606)
- [`ml\kad_load`](../../docs/core_catalog/bindings/ml.lm2#L1563)
- [`ml\kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1638)
- [`ml\kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1100)
- [`ml\kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1132)
- [`ml\kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1730)
- [`ml\kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1735)
- [`ml\kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L776)
- [`ml\kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L1163)
- [`ml\kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1511)
- [`ml\kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1643)
- [`ml\kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L960)
- [`ml\kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1427)
- [`ml\kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1648)
- [`ml\kad_save`](../../docs/core_catalog/bindings/ml.lm2#L1175)
- [`ml\kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L663)
- [`ml\kad_select`](../../docs/core_catalog/bindings/ml.lm2#L828)
- [`ml\kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1653)
- [`ml\kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1658)
- [`ml\kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L739)
- [`ml\kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L744)
- [`ml\kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1668)
- [`ml\kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L1391)
- [`ml\kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L765)
- [`ml\kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1673)
- [`ml\kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1740)
- [`ml\kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L717)
- [`ml\kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L816)
- [`ml\kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1678)
- [`ml\kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1748)
- [`ml\kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L842) — Развернуть рекуррентный вычислительный граф.
- [`ml\kad_var`](../../docs/core_catalog/bindings/ml.lm2#L1227)

<a id="example-capi_7ad113e4ebee4519"></a>
#### Пример: `ml\kad_len`

Подсчёт шести элементов узла формы [2,3].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ml\kann\prepared\kad_len(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `p` | Живой `kad_node_t` с `n_d = 2`, `d[0] = 2`, `d[1] = 3`, созданный через допустимый API узлов или проверенный нативный набор данных. |

В проверке примера ожидается: `6`.

[Пример на LMX](../../docs/core_catalog/bindings/kann_kann.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/kann_kann.help.lmx#L65)


<a id="family-nn-shape-3"></a>
### Преобразования формы

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `p` | Входной узел или массив узлов объединения. |
| `axis`, `start`, `end` | Выбранная ось и границы вырезаемого фрагмента. |
| `n`, `n_d`, `d` | Число узлов/осей и массив размеров новой формы. |

- [`ml\kad_concat`](../../docs/core_catalog/bindings/ml.lm2#L676)
- [`ml\kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L689)
- [`ml\kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1199)
- [`ml\kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1082)


<a id="family-nn-matrix"></a>
### Матричные произведения

**Аргументы:** `x`, `y` — Два узла матриц; внутренняя размерность произведения должна совпадать, результатом становится новый узел графа.

- [`ml\kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1725)


<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `axis` | Входной узел и ось, по которой вычисляется сумма или среднее. |
| `n` | Для `kad_max` — число узлов в массиве `x`, среди которых выбирается максимум. |

- [`ml\kad_max`](../../docs/core_catalog/bindings/ml.lm2#L760)
- [`ml\kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L950)
- [`ml\kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L955)


<a id="family-nn-normalize-2"></a>
### Нормализация

**Аргументы:** `x` — Входной узел softmax; нормализация идёт по последнему измерению его формы.

- [`ml\kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1663)


<a id="family-nn-pointwise-6"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `cost_label`, `cal_grad` | Сеть, метка узла ошибки и признак одновременного вычисления градиентов. |
| `x`, `y`, `n` | Массивы входов/целевых выходов из n примеров для оценки ошибки сети. |
| `g`, `thres` | Массив из n градиентов и порог ограничения их нормы. |

- [`ml\kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1010) — Вычислить функцию потерь и при необходимости градиенты.
- [`ml\kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1213)
- [`ml\kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L620)


<a id="family-layer-3"></a>
### Слои и выполнение модели

**Аргументы:** `t`, `n_out`, `cost_type` — Входной узел выходного слоя, число выходов и вид функции ошибки.

- [`ml\kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1068)


<a id="purpose-utilities"></a>
## Параметры и служебные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `ann`, `config` | Сеть или её конфигурация для настройки и запросов свойств. |
| `ext_flag`, `ext_label` | Флаги роли и метка внешнего узла для поиска входов/выходов графа. |
| `src`, `des`, `size`, `base` | Источник/назначение и размер копируемой памяти; `base` — основа области размещения. |
| `n_threads`, `max_batch_size` | Число потоков исполнения и максимальный batch. |
| `h0`, `h`, `decay`, `g` | Предыдущее состояние/накопитель, коэффициент затухания и градиенты в обучающих вспомогательных операциях. |

- [`ml\UpSample`](../../docs/core_catalog/bindings/ml.lm2#L6920)
- [`ml\genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L386)
- [`ml\kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L649)
- [`ml\kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1480)
- [`ml\kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1241)
- [`ml\kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L1491)
- [`ml\kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L1347) — Получить размер входного узла при размере мини-пакета 1.
- [`ml\kann_find`](../../docs/core_catalog/bindings/ml.lm2#L1352)
- [`ml\kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1034) — Включить или выключить многопоточность; требуется pthread.
- [`ml\kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L728)
- [`ml\kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L928) — Переключить сеть между обучением и предсказанием; действует при наличии узлов переключения.
- [`ml\kann_unroll`](../../docs/core_catalog/bindings/ml.lm2#L854)
- [`ml\kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1469)
- [`ml\local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L6332)
- [`ml\local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L6313)
- [`ml\local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L6318)
- [`ml\nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L6784)
- [`ml\nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L7189)
- [`ml\nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L7199)
- [`ml\nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L6344)
- [`ml\simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7002)
- [`ml\simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L7133)
- [`ml\upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L7424)
- [`ml\upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L7153)
- [`ml\xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L9714)
- [`ml\xtprint`](../../docs/core_catalog/bindings/ml.lm2#L9763)

[Все группы операторов](../operators.ru.md)
