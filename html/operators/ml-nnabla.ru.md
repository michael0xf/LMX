# Вычисления нейронных сетей

Вычисления нейронных сетей — библиотека NNabla C Runtime.

[Все группы операторов](../operators.ru.md)

Группа: `ml\nnabla`.

Для выполнения сети подготовьте контекст, входные тензоры и память, затем запускайте вычисление и читайте выходы. Отдельные операции используют контексты функций; формат сериализованной сети и параметры тензоров описываются отдельно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| NNabla C Runtime | [Справка](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3) | Исполнение сетей NNabla с явными тензорами и контекстами функций. |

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

- `ml\nnabla\allocate_flip_local_context`
- `ml\nnabla\allocate_identity_local_context`
- `ml\nnabla\allocate_matrix_diag_local_context`
- `ml\nnabla\allocate_matrix_diag_part_local_context`
- `ml\nnabla\allocate_shift_local_context`
- `ml\nnabla\free_flip_local_context`
- `ml\nnabla\free_identity_local_context`
- `ml\nnabla\free_matrix_diag_local_context`
- `ml\nnabla\free_matrix_diag_part_local_context`
- `ml\nnabla\free_shift_local_context`
- `ml\nnabla\lmx_nnabla_initialize_nnb`

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

- `ml\nnabla\free_slice_local_context`
- `ml\nnabla\allocate_slice_local_context`
- `ml\nnabla\allocate_concatenate_local_context`
- `ml\nnabla\allocate_pad_local_context`
- `ml\nnabla\allocate_reshape_local_context`
- `ml\nnabla\allocate_split_local_context`
- `ml\nnabla\allocate_stack_local_context`
- `ml\nnabla\allocate_transpose_local_context`
- `ml\nnabla\exec_concatenate`
- `ml\nnabla\exec_reshape`
- `ml\nnabla\exec_slice`
- `ml\nnabla\exec_split`
- `ml\nnabla\exec_stack`
- `ml\nnabla\exec_transpose`
- `ml\nnabla\free_concatenate_local_context`
- `ml\nnabla\free_pad_local_context`
- `ml\nnabla\free_reshape_local_context`
- `ml\nnabla\free_split_local_context`
- `ml\nnabla\free_stack_local_context`
- `ml\nnabla\free_transpose_local_context`

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.


<a id="family-nn-pointwise"></a>
### Поэлементные операции

- `ml\nnabla\allocate_abs_local_context`
- `ml\nnabla\allocate_add2_local_context`
- `ml\nnabla\allocate_add_scalar_local_context`
- `ml\nnabla\allocate_div2_local_context`
- `ml\nnabla\allocate_exp_local_context`
- `ml\nnabla\allocate_log_local_context`
- `ml\nnabla\allocate_maximum2_local_context`
- `ml\nnabla\allocate_maximum_scalar_local_context`
- `ml\nnabla\allocate_minimum2_local_context`
- `ml\nnabla\allocate_minimum_scalar_local_context`
- `ml\nnabla\allocate_mul2_local_context`
- `ml\nnabla\allocate_mul_scalar_local_context`
- `ml\nnabla\allocate_pow2_local_context`
- `ml\nnabla\allocate_pow_scalar_local_context`
- `ml\nnabla\allocate_r_div_scalar_local_context`
- `ml\nnabla\allocate_r_pow_scalar_local_context`
- `ml\nnabla\allocate_r_sub_scalar_local_context`
- `ml\nnabla\allocate_round_local_context`
- `ml\nnabla\allocate_sign_local_context`
- `ml\nnabla\allocate_sub2_local_context`
- `ml\nnabla\exec_abs`
- `ml\nnabla\exec_add2`
- `ml\nnabla\exec_add_scalar`
- `ml\nnabla\exec_div2`
- `ml\nnabla\exec_exp`
- `ml\nnabla\exec_log`
- `ml\nnabla\exec_maximum2`
- `ml\nnabla\exec_maximum_scalar`
- `ml\nnabla\exec_minimum2`
- `ml\nnabla\exec_minimum_scalar`
- `ml\nnabla\exec_mul2`
- `ml\nnabla\exec_mul_scalar`
- `ml\nnabla\exec_pow2`
- `ml\nnabla\exec_pow_scalar`
- `ml\nnabla\exec_r_div_scalar`
- `ml\nnabla\exec_r_pow_scalar`
- `ml\nnabla\exec_r_sub_scalar`
- `ml\nnabla\exec_round`
- `ml\nnabla\exec_sign`
- `ml\nnabla\exec_sub2`
- `ml\nnabla\free_abs_local_context`
- `ml\nnabla\free_add2_local_context`
- `ml\nnabla\free_add_scalar_local_context`
- `ml\nnabla\free_div2_local_context`
- `ml\nnabla\free_exp_local_context`
- `ml\nnabla\free_log_local_context`
- `ml\nnabla\free_maximum2_local_context`
- `ml\nnabla\free_maximum_scalar_local_context`
- `ml\nnabla\free_minimum2_local_context`
- `ml\nnabla\free_minimum_scalar_local_context`
- `ml\nnabla\free_mul2_local_context`
- `ml\nnabla\free_mul_scalar_local_context`
- `ml\nnabla\free_pow2_local_context`
- `ml\nnabla\free_pow_scalar_local_context`
- `ml\nnabla\free_r_div_scalar_local_context`
- `ml\nnabla\free_r_pow_scalar_local_context`
- `ml\nnabla\free_r_sub_scalar_local_context`
- `ml\nnabla\free_round_local_context`
- `ml\nnabla\free_sign_local_context`
- `ml\nnabla\free_sub2_local_context`


<a id="family-nn-matrix"></a>
### Матричные произведения

- `ml\nnabla\allocate_batch_matmul_local_context`
- `ml\nnabla\exec_batch_matmul`
- `ml\nnabla\free_batch_matmul_local_context`


<a id="family-nn-normalize"></a>
### Нормализация

- `ml\nnabla\allocate_batch_normalization_local_context`
- `ml\nnabla\exec_batch_normalization`
- `ml\nnabla\free_batch_normalization_local_context`


<a id="family-nn-context"></a>
### Функции и их контексты

- `ml\nnabla\allocate_mean_subtraction_local_context`
- `ml\nnabla\exec_mean_subtraction`
- `ml\nnabla\free_mean_subtraction_local_context`


<a id="family-nn-reduce"></a>
### Сведение по осям

- `ml\nnabla\allocate_sum_local_context`
- `ml\nnabla\exec_sum`
- `ml\nnabla\free_sum_local_context`


<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.


<a id="family-nn-activation"></a>
### Функции активации

- `ml\nnabla\allocate_binary_sigmoid_local_context`
- `ml\nnabla\allocate_binary_tanh_local_context`
- `ml\nnabla\allocate_crelu_local_context`
- `ml\nnabla\allocate_leaky_relu_local_context`
- `ml\nnabla\allocate_prelu_local_context`
- `ml\nnabla\allocate_relu_local_context`
- `ml\nnabla\allocate_sigmoid_local_context`
- `ml\nnabla\allocate_tanh_local_context`
- `ml\nnabla\exec_binary_sigmoid`
- `ml\nnabla\exec_binary_tanh`
- `ml\nnabla\exec_crelu`
- `ml\nnabla\exec_leaky_relu`
- `ml\nnabla\exec_prelu`
- `ml\nnabla\exec_relu`
- `ml\nnabla\exec_sigmoid`
- `ml\nnabla\exec_tanh`
- `ml\nnabla\free_binary_sigmoid_local_context`
- `ml\nnabla\free_binary_tanh_local_context`
- `ml\nnabla\free_crelu_local_context`
- `ml\nnabla\free_leaky_relu_local_context`
- `ml\nnabla\free_prelu_local_context`
- `ml\nnabla\free_relu_local_context`
- `ml\nnabla\free_sigmoid_local_context`
- `ml\nnabla\free_tanh_local_context`


<a id="family-nn-context-2"></a>
### Функции и их контексты

- `ml\nnabla\allocate_celu_local_context`
- `ml\nnabla\allocate_elu_local_context`
- `ml\nnabla\allocate_selu_local_context`
- `ml\nnabla\allocate_swish_local_context`
- `ml\nnabla\exec_celu`
- `ml\nnabla\exec_elu`
- `ml\nnabla\exec_selu`
- `ml\nnabla\exec_swish`
- `ml\nnabla\free_celu_local_context`
- `ml\nnabla\free_elu_local_context`
- `ml\nnabla\free_selu_local_context`
- `ml\nnabla\free_swish_local_context`


<a id="family-nn-normalize-2"></a>
### Нормализация

- `ml\nnabla\allocate_softmax_local_context`
- `ml\nnabla\exec_softmax`
- `ml\nnabla\free_softmax_local_context`


<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.

- `ml\nnabla\allocate_average_pooling_local_context`
- `ml\nnabla\allocate_binary_connect_convolution_local_context`
- `ml\nnabla\allocate_binary_weight_convolution_local_context`
- `ml\nnabla\allocate_convolution_local_context`
- `ml\nnabla\allocate_deconvolution_local_context`
- `ml\nnabla\allocate_depthwise_convolution_local_context`
- `ml\nnabla\allocate_max_pooling_local_context`
- `ml\nnabla\allocate_sum_pooling_local_context`
- `ml\nnabla\allocate_unpooling_local_context`
- `ml\nnabla\exec_average_pooling`
- `ml\nnabla\exec_binary_connect_convolution`
- `ml\nnabla\exec_binary_weight_convolution`
- `ml\nnabla\exec_convolution`
- `ml\nnabla\exec_deconvolution`
- `ml\nnabla\exec_depthwise_convolution`
- `ml\nnabla\exec_max_pooling`
- `ml\nnabla\exec_sum_pooling`
- `ml\nnabla\exec_unpooling`
- `ml\nnabla\free_average_pooling_local_context`
- `ml\nnabla\free_binary_connect_convolution_local_context`
- `ml\nnabla\free_binary_weight_convolution_local_context`
- `ml\nnabla\free_convolution_local_context`
- `ml\nnabla\free_deconvolution_local_context`
- `ml\nnabla\free_depthwise_convolution_local_context`
- `ml\nnabla\free_max_pooling_local_context`
- `ml\nnabla\free_sum_pooling_local_context`
- `ml\nnabla\free_unpooling_local_context`

<a id="purpose-model"></a>
## Построение и выполнение модели

- `ml\nnabla\rt_add_callback` — Добавить callback в контекст runtime.
- `ml\nnabla\allocate_affine_local_context`
- `ml\nnabla\allocate_binary_connect_affine_local_context`
- `ml\nnabla\allocate_binary_weight_affine_local_context`
- `ml\nnabla\allocate_dropout_local_context`
- `ml\nnabla\exec_affine`
- `ml\nnabla\exec_binary_connect_affine`
- `ml\nnabla\exec_binary_weight_affine`
- `ml\nnabla\exec_dropout`
- `ml\nnabla\free_affine_local_context`
- `ml\nnabla\free_binary_connect_affine_local_context`
- `ml\nnabla\free_binary_weight_affine_local_context`
- `ml\nnabla\free_dropout_local_context`
- `ml\nnabla\rt_allocate_context`
- `ml\nnabla\rt_c_runtime_version` — Получить строку версии нативного runtime.
- `ml\nnabla\rt_forward` — Выполнить прямой проход вычислений.
- `ml\nnabla\rt_free_context`
- `ml\nnabla\rt_initialize_context` — Инициализировать контекст runtime, разобрав `nn_network_t`.
- `ml\nnabla\rt_input_buffer` — Получить входной буфер по индексу.
- `ml\nnabla\rt_input_dimension` — Получить размерность входных данных по индексу.
- `ml\nnabla\rt_input_shape` — Размер формы с индексом `shape_index`.
- `ml\nnabla\rt_input_size` — Размер входных данных по индексу.
- `ml\nnabla\rt_input_variable` — Получить описание входной переменной по индексу: тип данных, положение точки и другие свойства. Например, 0.5 соответствует `fp = 1`.
- `ml\nnabla\rt_nnabla_version` — Получить строку версии nnabla.
- `ml\nnabla\rt_nnb_revision`
- `ml\nnabla\rt_nnb_version` — Получить номер версии nnb.
- `ml\nnabla\rt_num_of_input` — Получить число входов сети.
- `ml\nnabla\rt_num_of_output` — Получить число выходов сети.
- `ml\nnabla\rt_output_buffer` — Получить выходной буфер по индексу.
- `ml\nnabla\rt_output_dimension` — Получить размерность выходных данных по индексу.
- `ml\nnabla\rt_output_shape` — Размер формы с индексом `shape_index`.
- `ml\nnabla\rt_output_size` — Размер выходных данных по индексу.
- `ml\nnabla\rt_output_variable` — Получить описание выходной переменной по индексу: тип данных, положение точки и другие свойства. Например, 0.5 соответствует `fp = 1`.
- `ml\nnabla\rt_set_free`
- `ml\nnabla\rt_set_malloc`
- `ml\nnabla\rt_set_variable_free`
- `ml\nnabla\rt_set_variable_malloc`

<a id="example-capi_ba13fbc7a4db6d45"></a>
### Пример: `ml\nnabla\rt_nnb_version`

Чтение ожидаемой версии бинарного формата перед приёмом сериализованной сети.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_ba13fbc7a4db6d45\invoke()
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_nnabla_c_runtime_nnabla_c_runtime\Examples\usage\run()
```

Результаты по порядку: `3`.


Условия примера:

- Это фиксированное ожидаемое значение относится к используемому снимку runtime с `NN_BINARY_FORMAT_VERSION = 3` и не задаёт версии будущих выпусков.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx#L59)


<a id="purpose-utilities"></a>
## Параметры и служебные операции

- `ml\nnabla\exec_flip`
- `ml\nnabla\exec_identity`
- `ml\nnabla\exec_matrix_diag`
- `ml\nnabla\exec_matrix_diag_part`
- `ml\nnabla\exec_pad`
- `ml\nnabla\exec_shift`
- `ml\nnabla\lmx_nnabla_validate_nnb`

[Все группы операторов](../operators.ru.md)
