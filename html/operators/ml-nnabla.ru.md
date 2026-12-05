# Вычисления нейронных сетей

Вычисления нейронных сетей — библиотека NNabla C Runtime.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память. |
| `data`, `size` | Буфер сериализованной сети и его размер в байтах для чтения/проверки NNB. |
| `context` | Контекст выполнения, который связывается с прочитанной сетью NNB. |

- [`ml\nnabla\allocate_flip_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2202)
- [`ml\nnabla\allocate_identity_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2214)
- [`ml\nnabla\allocate_matrix_diag_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2250)
- [`ml\nnabla\allocate_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2262)
- [`ml\nnabla\allocate_shift_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2502)
- [`ml\nnabla\free_flip_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3690)
- [`ml\nnabla\free_identity_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3702)
- [`ml\nnabla\free_matrix_diag_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3738)
- [`ml\nnabla\free_matrix_diag_part_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3750)
- [`ml\nnabla\free_shift_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3990)
- [`ml\nnabla\lmx_nnabla_initialize_nnb`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4158)

<a id="purpose-training"></a>
<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\free_slice_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4026)
- [`ml\nnabla\allocate_slice_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2538)
- [`ml\nnabla\allocate_concatenate_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2094)
- [`ml\nnabla\allocate_pad_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2370)
- [`ml\nnabla\allocate_reshape_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2466)
- [`ml\nnabla\allocate_split_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2562)
- [`ml\nnabla\allocate_stack_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2574)
- [`ml\nnabla\allocate_transpose_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2646)
- [`ml\nnabla\exec_concatenate`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2838)
- [`ml\nnabla\exec_reshape`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3210)
- [`ml\nnabla\exec_slice`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3282)
- [`ml\nnabla\exec_split`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3306)
- [`ml\nnabla\exec_stack`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3318)
- [`ml\nnabla\exec_transpose`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3390)
- [`ml\nnabla\free_concatenate_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3582)
- [`ml\nnabla\free_pad_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3858)
- [`ml\nnabla\free_reshape_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3954)
- [`ml\nnabla\free_split_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4050)
- [`ml\nnabla\free_stack_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4062)
- [`ml\nnabla\free_transpose_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4134)

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.


<a id="family-nn-pointwise"></a>
### Поэлементные операции

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_abs_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L1926)
- [`ml\nnabla\allocate_add2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L1938)
- [`ml\nnabla\allocate_add_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L1950)
- [`ml\nnabla\allocate_div2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2154)
- [`ml\nnabla\allocate_exp_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2190)
- [`ml\nnabla\allocate_log_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2238)
- [`ml\nnabla\allocate_maximum2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2286)
- [`ml\nnabla\allocate_maximum_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2298)
- [`ml\nnabla\allocate_minimum2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2322)
- [`ml\nnabla\allocate_minimum_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2334)
- [`ml\nnabla\allocate_mul2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2346)
- [`ml\nnabla\allocate_mul_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2358)
- [`ml\nnabla\allocate_pow2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2382)
- [`ml\nnabla\allocate_pow_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2394)
- [`ml\nnabla\allocate_r_div_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2418)
- [`ml\nnabla\allocate_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2430)
- [`ml\nnabla\allocate_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2442)
- [`ml\nnabla\allocate_round_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2478)
- [`ml\nnabla\allocate_sign_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2526)
- [`ml\nnabla\allocate_sub2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2586)
- [`ml\nnabla\exec_abs`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2670)
- [`ml\nnabla\exec_add2`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2682)
- [`ml\nnabla\exec_add_scalar`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2694)
- [`ml\nnabla\exec_div2`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2898)
- [`ml\nnabla\exec_exp`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2934)
- [`ml\nnabla\exec_log`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2982)
- [`ml\nnabla\exec_maximum2`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3030)
- [`ml\nnabla\exec_maximum_scalar`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3042)
- [`ml\nnabla\exec_minimum2`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3066)
- [`ml\nnabla\exec_minimum_scalar`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3078)
- [`ml\nnabla\exec_mul2`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3090)
- [`ml\nnabla\exec_mul_scalar`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3102)
- [`ml\nnabla\exec_pow2`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3126)
- [`ml\nnabla\exec_pow_scalar`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3138)
- [`ml\nnabla\exec_r_div_scalar`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3162)
- [`ml\nnabla\exec_r_pow_scalar`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3174)
- [`ml\nnabla\exec_r_sub_scalar`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3186)
- [`ml\nnabla\exec_round`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3222)
- [`ml\nnabla\exec_sign`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3270)
- [`ml\nnabla\exec_sub2`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3330)
- [`ml\nnabla\free_abs_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3414)
- [`ml\nnabla\free_add2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3426)
- [`ml\nnabla\free_add_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3438)
- [`ml\nnabla\free_div2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3642)
- [`ml\nnabla\free_exp_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3678)
- [`ml\nnabla\free_log_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3726)
- [`ml\nnabla\free_maximum2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3774)
- [`ml\nnabla\free_maximum_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3786)
- [`ml\nnabla\free_minimum2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3810)
- [`ml\nnabla\free_minimum_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3822)
- [`ml\nnabla\free_mul2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3834)
- [`ml\nnabla\free_mul_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3846)
- [`ml\nnabla\free_pow2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3870)
- [`ml\nnabla\free_pow_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3882)
- [`ml\nnabla\free_r_div_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3906)
- [`ml\nnabla\free_r_pow_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3918)
- [`ml\nnabla\free_r_sub_scalar_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3930)
- [`ml\nnabla\free_round_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3966)
- [`ml\nnabla\free_sign_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4014)
- [`ml\nnabla\free_sub2_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4074)


<a id="family-nn-matrix"></a>
### Матричные произведения

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_batch_matmul_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L1986)
- [`ml\nnabla\exec_batch_matmul`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2730)
- [`ml\nnabla\free_batch_matmul_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3474)


<a id="family-nn-normalize"></a>
### Нормализация

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_batch_normalization_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L1998)
- [`ml\nnabla\exec_batch_normalization`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2742)
- [`ml\nnabla\free_batch_normalization_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3486)


<a id="family-nn-context"></a>
### Функции и их контексты

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_mean_subtraction_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2310)
- [`ml\nnabla\exec_mean_subtraction`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3054)
- [`ml\nnabla\free_mean_subtraction_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3798)


<a id="family-nn-reduce"></a>
### Сведение по осям

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_sum_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2598)
- [`ml\nnabla\exec_sum`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3342)
- [`ml\nnabla\free_sum_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4086)


<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.


<a id="family-nn-activation"></a>
### Функции активации

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2034)
- [`ml\nnabla\allocate_binary_tanh_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2046)
- [`ml\nnabla\allocate_crelu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2118)
- [`ml\nnabla\allocate_leaky_relu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2226)
- [`ml\nnabla\allocate_prelu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2406)
- [`ml\nnabla\allocate_relu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2454)
- [`ml\nnabla\allocate_sigmoid_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2514)
- [`ml\nnabla\allocate_tanh_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2634)
- [`ml\nnabla\exec_binary_sigmoid`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2778)
- [`ml\nnabla\exec_binary_tanh`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2790)
- [`ml\nnabla\exec_crelu`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2862)
- [`ml\nnabla\exec_leaky_relu`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2970)
- [`ml\nnabla\exec_prelu`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3150)
- [`ml\nnabla\exec_relu`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3198)
- [`ml\nnabla\exec_sigmoid`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3258)
- [`ml\nnabla\exec_tanh`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3378)
- [`ml\nnabla\free_binary_sigmoid_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3522)
- [`ml\nnabla\free_binary_tanh_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3534)
- [`ml\nnabla\free_crelu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3606)
- [`ml\nnabla\free_leaky_relu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3714)
- [`ml\nnabla\free_prelu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3894)
- [`ml\nnabla\free_relu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3942)
- [`ml\nnabla\free_sigmoid_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4002)
- [`ml\nnabla\free_tanh_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4122)


<a id="family-nn-context-2"></a>
### Функции и их контексты

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_celu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2082)
- [`ml\nnabla\allocate_elu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2178)
- [`ml\nnabla\allocate_selu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2490)
- [`ml\nnabla\allocate_swish_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2622)
- [`ml\nnabla\exec_celu`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2826)
- [`ml\nnabla\exec_elu`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2922)
- [`ml\nnabla\exec_selu`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3234)
- [`ml\nnabla\exec_swish`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3366)
- [`ml\nnabla\free_celu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3570)
- [`ml\nnabla\free_elu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3666)
- [`ml\nnabla\free_selu_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3978)
- [`ml\nnabla\free_swish_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4110)


<a id="family-nn-normalize-2"></a>
### Нормализация

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_softmax_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2550)
- [`ml\nnabla\exec_softmax`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3294)
- [`ml\nnabla\free_softmax_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4038)


<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.

**Аргументы:** `f` — `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память.

- [`ml\nnabla\allocate_average_pooling_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L1974)
- [`ml\nnabla\allocate_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2022)
- [`ml\nnabla\allocate_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2070)
- [`ml\nnabla\allocate_convolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2106)
- [`ml\nnabla\allocate_deconvolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2130)
- [`ml\nnabla\allocate_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2142)
- [`ml\nnabla\allocate_max_pooling_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2274)
- [`ml\nnabla\allocate_sum_pooling_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2610)
- [`ml\nnabla\allocate_unpooling_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2658)
- [`ml\nnabla\exec_average_pooling`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2718)
- [`ml\nnabla\exec_binary_connect_convolution`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2766)
- [`ml\nnabla\exec_binary_weight_convolution`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2814)
- [`ml\nnabla\exec_convolution`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2850)
- [`ml\nnabla\exec_deconvolution`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2874)
- [`ml\nnabla\exec_depthwise_convolution`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2886)
- [`ml\nnabla\exec_max_pooling`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3018)
- [`ml\nnabla\exec_sum_pooling`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3354)
- [`ml\nnabla\exec_unpooling`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3402)
- [`ml\nnabla\free_average_pooling_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3462)
- [`ml\nnabla\free_binary_connect_convolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3510)
- [`ml\nnabla\free_binary_weight_convolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3558)
- [`ml\nnabla\free_convolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3594)
- [`ml\nnabla\free_deconvolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3618)
- [`ml\nnabla\free_depthwise_convolution_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3630)
- [`ml\nnabla\free_max_pooling_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3762)
- [`ml\nnabla\free_sum_pooling_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4098)
- [`ml\nnabla\free_unpooling_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4146)

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `context`, `network` | Контекст выполнения и описание сети NNB. |
| `index`, `shape_index` | Индекс входа/выхода и индекс его оси; `*_size` возвращает число элементов, `*_shape` — размер указанной оси. |
| `f`, `type`, `allocate_local_context` | Объект функции, её тип и callback создания локального состояния для регистрации операции. |
| `user_malloc`, `user_free` | Callback выделения и освобождения памяти переменных runtime. |

- [`ml\nnabla\rt_add_callback`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4185) — Добавить callback в контекст runtime.
- [`ml\nnabla\allocate_affine_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L1962)
- [`ml\nnabla\allocate_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2010)
- [`ml\nnabla\allocate_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2058)
- [`ml\nnabla\allocate_dropout_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2166)
- [`ml\nnabla\exec_affine`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2706)
- [`ml\nnabla\exec_binary_connect_affine`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2754)
- [`ml\nnabla\exec_binary_weight_affine`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2802)
- [`ml\nnabla\exec_dropout`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2910)
- [`ml\nnabla\free_affine_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3450)
- [`ml\nnabla\free_binary_connect_affine_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3498)
- [`ml\nnabla\free_binary_weight_affine_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3546)
- [`ml\nnabla\free_dropout_local_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3654)
- [`ml\nnabla\rt_allocate_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4199)
- [`ml\nnabla\rt_c_runtime_version`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4211) — Получить строку версии нативного runtime.
- [`ml\nnabla\rt_forward`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4222) — Выполнить прямой проход вычислений.
- [`ml\nnabla\rt_free_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4234)
- [`ml\nnabla\rt_initialize_context`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4246) — Инициализировать контекст runtime, разобрав `nn_network_t`.
- [`ml\nnabla\rt_input_buffer`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4259) — Получить входной буфер по индексу.
- [`ml\nnabla\rt_input_dimension`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4272) — Получить размерность входных данных по индексу.
- [`ml\nnabla\rt_input_shape`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4285) — Размер формы с индексом `shape_index`.
- [`ml\nnabla\rt_input_size`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4299) — Размер входных данных по индексу.
- [`ml\nnabla\rt_input_variable`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4312) — Получить описание входной переменной по индексу: тип данных, положение точки и другие свойства. Например, 0.5 соответствует `fp = 1`.
- [`ml\nnabla\rt_nnabla_version`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4325) — Получить строку версии nnabla.
- [`ml\nnabla\rt_nnb_revision`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4336)
- [`ml\nnabla\rt_nnb_version`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L1918) — Получить номер версии nnb.
- [`ml\nnabla\rt_num_of_input`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4347) — Получить число входов сети.
- [`ml\nnabla\rt_num_of_output`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4359) — Получить число выходов сети.
- [`ml\nnabla\rt_output_buffer`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4371) — Получить выходной буфер по индексу.
- [`ml\nnabla\rt_output_dimension`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4384) — Получить размерность выходных данных по индексу.
- [`ml\nnabla\rt_output_shape`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4397) — Размер формы с индексом `shape_index`.
- [`ml\nnabla\rt_output_size`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4411) — Размер выходных данных по индексу.
- [`ml\nnabla\rt_output_variable`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4424) — Получить описание выходной переменной по индексу: тип данных, положение точки и другие свойства. Например, 0.5 соответствует `fp = 1`.
- [`ml\nnabla\rt_set_free`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4437)
- [`ml\nnabla\rt_set_malloc`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4449)
- [`ml\nnabla\rt_set_variable_free`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4461)
- [`ml\nnabla\rt_set_variable_malloc`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4473)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | `rt_function_t`: `inputs`/`outputs` описывают тензоры (`shape`, `type`, `data`), `local_context` хранит параметры операции. `allocate_*` готовит её рабочую память, `exec_*` вычисляет выходы, `free_*` освобождает память. |
| `data`, `size` | Буфер сериализованной сети и его размер в байтах для чтения/проверки NNB. |

- [`ml\nnabla\exec_flip`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2946)
- [`ml\nnabla\exec_identity`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2958)
- [`ml\nnabla\exec_matrix_diag`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L2994)
- [`ml\nnabla\exec_matrix_diag_part`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3006)
- [`ml\nnabla\exec_pad`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3114)
- [`ml\nnabla\exec_shift`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L3246)
- [`ml\nnabla\lmx_nnabla_validate_nnb`](../../docs/core_catalog/bindings/nnabla_c_runtime_nnabla_c_runtime.lm3#L4172)

[Все группы операторов](../operators.ru.md)
