# Вычисления нейронных сетей

Вычисления нейронных сетей — библиотека NNabla C Runtime.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ml\nnabla`.

Для выполнения сети подготовьте контекст, входные тензоры и память, затем запускайте вычисление и читайте выходы. Отдельные операции используют контексты функций; формат сериализованной сети и параметры тензоров описываются отдельно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| NNabla C Runtime | [Справка](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L3088) | Исполнение сетей NNabla с явными тензорами и контекстами функций. |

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

- [`ml\nnabla\allocate_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6387)
- [`ml\nnabla\allocate_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6388)
- [`ml\nnabla\allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6391)
- [`ml\nnabla\allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6392)
- [`ml\nnabla\allocate_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6412)
- [`ml\nnabla\free_flip_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6511)
- [`ml\nnabla\free_identity_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6512)
- [`ml\nnabla\free_matrix_diag_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6515)
- [`ml\nnabla\free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6516)
- [`ml\nnabla\free_shift_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6536)
- [`ml\nnabla\lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/ml.lm2#L6550)

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\free_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6539)
- [`ml\nnabla\allocate_slice_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6415)
- [`ml\nnabla\allocate_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6378)
- [`ml\nnabla\allocate_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6401)
- [`ml\nnabla\allocate_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6409)
- [`ml\nnabla\allocate_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6417)
- [`ml\nnabla\allocate_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6418)
- [`ml\nnabla\allocate_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6424)
- [`ml\nnabla\exec_concatenate`](../../docs/core_catalog/bindings/ml.lm2#L6440)
- [`ml\nnabla\exec_reshape`](../../docs/core_catalog/bindings/ml.lm2#L6471)
- [`ml\nnabla\exec_slice`](../../docs/core_catalog/bindings/ml.lm2#L6477)
- [`ml\nnabla\exec_split`](../../docs/core_catalog/bindings/ml.lm2#L6479)
- [`ml\nnabla\exec_stack`](../../docs/core_catalog/bindings/ml.lm2#L6480)
- [`ml\nnabla\exec_transpose`](../../docs/core_catalog/bindings/ml.lm2#L6486)
- [`ml\nnabla\free_concatenate_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6502)
- [`ml\nnabla\free_pad_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6525)
- [`ml\nnabla\free_reshape_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6533)
- [`ml\nnabla\free_split_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6541)
- [`ml\nnabla\free_stack_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6542)
- [`ml\nnabla\free_transpose_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6548)

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.


<a id="family-nn-pointwise"></a>
### Поэлементные операции

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6364)
- [`ml\nnabla\allocate_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6365)
- [`ml\nnabla\allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6366)
- [`ml\nnabla\allocate_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6383)
- [`ml\nnabla\allocate_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6386)
- [`ml\nnabla\allocate_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6390)
- [`ml\nnabla\allocate_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6394)
- [`ml\nnabla\allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6395)
- [`ml\nnabla\allocate_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6397)
- [`ml\nnabla\allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6398)
- [`ml\nnabla\allocate_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6399)
- [`ml\nnabla\allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6400)
- [`ml\nnabla\allocate_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6402)
- [`ml\nnabla\allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6403)
- [`ml\nnabla\allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6405)
- [`ml\nnabla\allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6406)
- [`ml\nnabla\allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6407)
- [`ml\nnabla\allocate_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6410)
- [`ml\nnabla\allocate_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6414)
- [`ml\nnabla\allocate_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6419)
- [`ml\nnabla\exec_abs`](../../docs/core_catalog/bindings/ml.lm2#L6426)
- [`ml\nnabla\exec_add2`](../../docs/core_catalog/bindings/ml.lm2#L6427)
- [`ml\nnabla\exec_add_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6428)
- [`ml\nnabla\exec_div2`](../../docs/core_catalog/bindings/ml.lm2#L6445)
- [`ml\nnabla\exec_exp`](../../docs/core_catalog/bindings/ml.lm2#L6448)
- [`ml\nnabla\exec_log`](../../docs/core_catalog/bindings/ml.lm2#L6452)
- [`ml\nnabla\exec_maximum2`](../../docs/core_catalog/bindings/ml.lm2#L6456)
- [`ml\nnabla\exec_maximum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6457)
- [`ml\nnabla\exec_minimum2`](../../docs/core_catalog/bindings/ml.lm2#L6459)
- [`ml\nnabla\exec_minimum_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6460)
- [`ml\nnabla\exec_mul2`](../../docs/core_catalog/bindings/ml.lm2#L6461)
- [`ml\nnabla\exec_mul_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6462)
- [`ml\nnabla\exec_pow2`](../../docs/core_catalog/bindings/ml.lm2#L6464)
- [`ml\nnabla\exec_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6465)
- [`ml\nnabla\exec_r_div_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6467)
- [`ml\nnabla\exec_r_pow_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6468)
- [`ml\nnabla\exec_r_sub_scalar`](../../docs/core_catalog/bindings/ml.lm2#L6469)
- [`ml\nnabla\exec_round`](../../docs/core_catalog/bindings/ml.lm2#L6472)
- [`ml\nnabla\exec_sign`](../../docs/core_catalog/bindings/ml.lm2#L6476)
- [`ml\nnabla\exec_sub2`](../../docs/core_catalog/bindings/ml.lm2#L6481)
- [`ml\nnabla\free_abs_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6488)
- [`ml\nnabla\free_add2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6489)
- [`ml\nnabla\free_add_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6490)
- [`ml\nnabla\free_div2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6507)
- [`ml\nnabla\free_exp_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6510)
- [`ml\nnabla\free_log_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6514)
- [`ml\nnabla\free_maximum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6518)
- [`ml\nnabla\free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6519)
- [`ml\nnabla\free_minimum2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6521)
- [`ml\nnabla\free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6522)
- [`ml\nnabla\free_mul2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6523)
- [`ml\nnabla\free_mul_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6524)
- [`ml\nnabla\free_pow2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6526)
- [`ml\nnabla\free_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6527)
- [`ml\nnabla\free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6529)
- [`ml\nnabla\free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6530)
- [`ml\nnabla\free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6531)
- [`ml\nnabla\free_round_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6534)
- [`ml\nnabla\free_sign_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6538)
- [`ml\nnabla\free_sub2_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6543)


<a id="family-nn-matrix"></a>
### Матричные произведения

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6369)
- [`ml\nnabla\exec_batch_matmul`](../../docs/core_catalog/bindings/ml.lm2#L6431)
- [`ml\nnabla\free_batch_matmul_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6493)


<a id="family-nn-normalize"></a>
### Нормализация

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6370)
- [`ml\nnabla\exec_batch_normalization`](../../docs/core_catalog/bindings/ml.lm2#L6432)
- [`ml\nnabla\free_batch_normalization_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6494)


<a id="family-nn-context"></a>
### Функции и их контексты

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6396)
- [`ml\nnabla\exec_mean_subtraction`](../../docs/core_catalog/bindings/ml.lm2#L6458)
- [`ml\nnabla\free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6520)


<a id="family-nn-reduce"></a>
### Сведение по осям

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6420)
- [`ml\nnabla\exec_sum`](../../docs/core_catalog/bindings/ml.lm2#L6482)
- [`ml\nnabla\free_sum_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6544)


<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.


<a id="family-nn-activation"></a>
### Функции активации

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6373)
- [`ml\nnabla\allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6374)
- [`ml\nnabla\allocate_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6380)
- [`ml\nnabla\allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6389)
- [`ml\nnabla\allocate_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6404)
- [`ml\nnabla\allocate_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6408)
- [`ml\nnabla\allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6413)
- [`ml\nnabla\allocate_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6423)
- [`ml\nnabla\exec_binary_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L6435)
- [`ml\nnabla\exec_binary_tanh`](../../docs/core_catalog/bindings/ml.lm2#L6436)
- [`ml\nnabla\exec_crelu`](../../docs/core_catalog/bindings/ml.lm2#L6442)
- [`ml\nnabla\exec_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L6451)
- [`ml\nnabla\exec_prelu`](../../docs/core_catalog/bindings/ml.lm2#L6466)
- [`ml\nnabla\exec_relu`](../../docs/core_catalog/bindings/ml.lm2#L6470)
- [`ml\nnabla\exec_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L6475)
- [`ml\nnabla\exec_tanh`](../../docs/core_catalog/bindings/ml.lm2#L6485)
- [`ml\nnabla\free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6497)
- [`ml\nnabla\free_binary_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6498)
- [`ml\nnabla\free_crelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6504)
- [`ml\nnabla\free_leaky_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6513)
- [`ml\nnabla\free_prelu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6528)
- [`ml\nnabla\free_relu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6532)
- [`ml\nnabla\free_sigmoid_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6537)
- [`ml\nnabla\free_tanh_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6547)


<a id="family-nn-context-2"></a>
### Функции и их контексты

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6377)
- [`ml\nnabla\allocate_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6385)
- [`ml\nnabla\allocate_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6411)
- [`ml\nnabla\allocate_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6422)
- [`ml\nnabla\exec_celu`](../../docs/core_catalog/bindings/ml.lm2#L6439)
- [`ml\nnabla\exec_elu`](../../docs/core_catalog/bindings/ml.lm2#L6447)
- [`ml\nnabla\exec_selu`](../../docs/core_catalog/bindings/ml.lm2#L6473)
- [`ml\nnabla\exec_swish`](../../docs/core_catalog/bindings/ml.lm2#L6484)
- [`ml\nnabla\free_celu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6501)
- [`ml\nnabla\free_elu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6509)
- [`ml\nnabla\free_selu_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6535)
- [`ml\nnabla\free_swish_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6546)


<a id="family-nn-normalize-2"></a>
### Нормализация

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6416)
- [`ml\nnabla\exec_softmax`](../../docs/core_catalog/bindings/ml.lm2#L6478)
- [`ml\nnabla\free_softmax_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6540)


<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6368)
- [`ml\nnabla\allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6372)
- [`ml\nnabla\allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6376)
- [`ml\nnabla\allocate_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6379)
- [`ml\nnabla\allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6381)
- [`ml\nnabla\allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6382)
- [`ml\nnabla\allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6393)
- [`ml\nnabla\allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6421)
- [`ml\nnabla\allocate_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6425)
- [`ml\nnabla\exec_average_pooling`](../../docs/core_catalog/bindings/ml.lm2#L6430)
- [`ml\nnabla\exec_binary_connect_convolution`](../../docs/core_catalog/bindings/ml.lm2#L6434)
- [`ml\nnabla\exec_binary_weight_convolution`](../../docs/core_catalog/bindings/ml.lm2#L6438)
- [`ml\nnabla\exec_convolution`](../../docs/core_catalog/bindings/ml.lm2#L6441)
- [`ml\nnabla\exec_deconvolution`](../../docs/core_catalog/bindings/ml.lm2#L6443)
- [`ml\nnabla\exec_depthwise_convolution`](../../docs/core_catalog/bindings/ml.lm2#L6444)
- [`ml\nnabla\exec_max_pooling`](../../docs/core_catalog/bindings/ml.lm2#L6455)
- [`ml\nnabla\exec_sum_pooling`](../../docs/core_catalog/bindings/ml.lm2#L6483)
- [`ml\nnabla\exec_unpooling`](../../docs/core_catalog/bindings/ml.lm2#L6487)
- [`ml\nnabla\free_average_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6492)
- [`ml\nnabla\free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6496)
- [`ml\nnabla\free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6500)
- [`ml\nnabla\free_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6503)
- [`ml\nnabla\free_deconvolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6505)
- [`ml\nnabla\free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6506)
- [`ml\nnabla\free_max_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6517)
- [`ml\nnabla\free_sum_pooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6545)
- [`ml\nnabla\free_unpooling_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6549)

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `context`, `network` | Контекст выполнения и описание сети NNB. |
| `index`, `shape_index` | Индекс входа/выхода и индекс его оси; `*_size` возвращает число элементов, `*_shape` — размер указанной оси. |
| `f`, `type`, `allocate_local_context` | Объект функции, её тип и callback создания локального состояния для регистрации операции. |
| `user_malloc`, `user_free` | Callback выделения и освобождения памяти переменных runtime. |

- [`ml\nnabla\rt_add_callback`](../../docs/core_catalog/bindings/ml.lm2#L6552) — Добавить callback в контекст runtime.
- [`ml\nnabla\allocate_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6367)
- [`ml\nnabla\allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6371)
- [`ml\nnabla\allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6375)
- [`ml\nnabla\allocate_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6384)
- [`ml\nnabla\exec_affine`](../../docs/core_catalog/bindings/ml.lm2#L6429)
- [`ml\nnabla\exec_binary_connect_affine`](../../docs/core_catalog/bindings/ml.lm2#L6433)
- [`ml\nnabla\exec_binary_weight_affine`](../../docs/core_catalog/bindings/ml.lm2#L6437)
- [`ml\nnabla\exec_dropout`](../../docs/core_catalog/bindings/ml.lm2#L6446)
- [`ml\nnabla\free_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6491)
- [`ml\nnabla\free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6495)
- [`ml\nnabla\free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6499)
- [`ml\nnabla\free_dropout_local_context`](../../docs/core_catalog/bindings/ml.lm2#L6508)
- [`ml\nnabla\rt_allocate_context`](../../docs/core_catalog/bindings/ml.lm2#L6553)
- [`ml\nnabla\rt_c_runtime_version`](../../docs/core_catalog/bindings/ml.lm2#L6554) — Получить строку версии нативного runtime.
- [`ml\nnabla\rt_forward`](../../docs/core_catalog/bindings/ml.lm2#L6555) — Выполнить прямой проход вычислений.
- [`ml\nnabla\rt_free_context`](../../docs/core_catalog/bindings/ml.lm2#L6556)
- [`ml\nnabla\rt_initialize_context`](../../docs/core_catalog/bindings/ml.lm2#L6557) — Инициализировать контекст runtime, разобрав `nn_network_t`.
- [`ml\nnabla\rt_input_buffer`](../../docs/core_catalog/bindings/ml.lm2#L6558) — Получить входной буфер по индексу.
- [`ml\nnabla\rt_input_dimension`](../../docs/core_catalog/bindings/ml.lm2#L6559) — Получить размерность входных данных по индексу.
- [`ml\nnabla\rt_input_shape`](../../docs/core_catalog/bindings/ml.lm2#L6560) — Размер формы с индексом `shape_index`.
- [`ml\nnabla\rt_input_size`](../../docs/core_catalog/bindings/ml.lm2#L6561) — Размер входных данных по индексу.
- [`ml\nnabla\rt_input_variable`](../../docs/core_catalog/bindings/ml.lm2#L6562) — Получить описание входной переменной по индексу: тип данных, положение точки и другие свойства. Например, 0.5 соответствует `fp = 1`.
- [`ml\nnabla\rt_nnabla_version`](../../docs/core_catalog/bindings/ml.lm2#L6563) — Получить строку версии nnabla.
- [`ml\nnabla\rt_nnb_revision`](../../docs/core_catalog/bindings/ml.lm2#L6564)
- [`ml\nnabla\rt_nnb_version`](../../docs/core_catalog/bindings/ml.lm2#L6565) — Получить номер версии nnb.
- [`ml\nnabla\rt_num_of_input`](../../docs/core_catalog/bindings/ml.lm2#L6566) — Получить число входов сети.
- [`ml\nnabla\rt_num_of_output`](../../docs/core_catalog/bindings/ml.lm2#L6567) — Получить число выходов сети.
- [`ml\nnabla\rt_output_buffer`](../../docs/core_catalog/bindings/ml.lm2#L6568) — Получить выходной буфер по индексу.
- [`ml\nnabla\rt_output_dimension`](../../docs/core_catalog/bindings/ml.lm2#L6569) — Получить размерность выходных данных по индексу.
- [`ml\nnabla\rt_output_shape`](../../docs/core_catalog/bindings/ml.lm2#L6570) — Размер формы с индексом `shape_index`.
- [`ml\nnabla\rt_output_size`](../../docs/core_catalog/bindings/ml.lm2#L6571) — Размер выходных данных по индексу.
- [`ml\nnabla\rt_output_variable`](../../docs/core_catalog/bindings/ml.lm2#L6572) — Получить описание выходной переменной по индексу: тип данных, положение точки и другие свойства. Например, 0.5 соответствует `fp = 1`.
- [`ml\nnabla\rt_set_free`](../../docs/core_catalog/bindings/ml.lm2#L6573)
- [`ml\nnabla\rt_set_malloc`](../../docs/core_catalog/bindings/ml.lm2#L6574)
- [`ml\nnabla\rt_set_variable_free`](../../docs/core_catalog/bindings/ml.lm2#L6575)
- [`ml\nnabla\rt_set_variable_malloc`](../../docs/core_catalog/bindings/ml.lm2#L6576)

<a id="example-capi_ba13fbc7a4db6d45"></a>
### Пример: `ml\nnabla\rt_nnb_version`

Чтение ожидаемой версии бинарного формата перед приёмом сериализованной сети.

```lmx
Examples:
    usage:
        return: int
        run:
            return: ml\nnabla\rt_nnb_version()
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_nnabla_c_runtime_nnabla_c_runtime\Examples\usage\run()
```

Результаты по порядку: `3`.


Условия примера:

- Это фиксированное ожидаемое значение относится к используемому снимку runtime с `NN_BINARY_FORMAT_VERSION = 3` и не задаёт версии будущих выпусков.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.help.lmx#L61)


<a id="purpose-utilities"></a>
## Параметры и служебные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память. |
| `data`, `size` | Буфер сериализованной сети и его размер в байтах для чтения/проверки NNB. |

- [`ml\nnabla\exec_flip`](../../docs/core_catalog/bindings/ml.lm2#L6449)
- [`ml\nnabla\exec_identity`](../../docs/core_catalog/bindings/ml.lm2#L6450)
- [`ml\nnabla\exec_matrix_diag`](../../docs/core_catalog/bindings/ml.lm2#L6453)
- [`ml\nnabla\exec_matrix_diag_part`](../../docs/core_catalog/bindings/ml.lm2#L6454)
- [`ml\nnabla\exec_pad`](../../docs/core_catalog/bindings/ml.lm2#L6463)
- [`ml\nnabla\exec_shift`](../../docs/core_catalog/bindings/ml.lm2#L6474)
- [`ml\nnabla\lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/ml.lm2#L6551)

[Все группы операторов](../operators.ru.md)
