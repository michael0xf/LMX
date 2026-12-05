# Тензоры

Тензоры — библиотеки mint и utensil.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `tensor`.

Тензор сочетает массив значений с формой. Перед операцией проверьте размеры осей и выберите нужное действие: поэлементную арифметику, матричное умножение или свёртку по оси. Операции модели дополнительно используют параметры слоёв и промежуточное состояние.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| mint | [Справка](../../docs/core_catalog/bindings/tensors_mint.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/tensor.lm2#L6) | Компактная реализация тензоров и исполнения нейронных сетей. |
| utensil | [Справка](../../docs/core_catalog/bindings/tensors_utensil.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/tensor.lm2#L1070) | Тензорные операции и утилиты нейронных сетей. |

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

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L3243)
- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L3266)
- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L3264)
- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L3263)
- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L3253)
- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3185)
- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L3193)
- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L3213)
- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L3214)
- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3226)
- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L3229)
- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L3259)

<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Исходный тензор либо массив из `num_inputs` тензоров объединения. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Число осей и размеры новой формы; reshape сохраняет число элементов. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Выбранные оси, их число, границы и шаги среза. |
| `target_height`, `target_width`, `splits`, `n_split` | Размер изображения после resize либо длины частей и их число при split. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L3220)
- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L3268)
- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L3134)
- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L3139)
- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L3173)
- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3175)
- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L3176)
- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L3177)
- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3178)
- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3179)
- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L3252)
- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L3267)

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

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L3128)
- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L3116)
- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L3254)
- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L3115)
- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L3117)
- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L3118)
- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L3121)
- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L3122)
- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L3126)
- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L3131)
- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L3136)
- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L3137)
- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L3140)
- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L3145)
- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L3156)
- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L3161)
- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L3167)
- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L3168)
- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L3169)
- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L3172)
- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L3174)
- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L3180)
- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L3184)
- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L3206)
- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L3212)
- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L3245)
- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L3246)
- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L3262)

<a id="example-capi_8ec8ab463f0558b0"></a>
#### Пример: `tensor\mt_tensor_count_element`

Подсчёт элементов CPU-тензора формы [2,3,4].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: tensor\mint\prepared\mt_tensor_count_element(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/tensors_mint.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/tensors_mint.help.lmx#L64)


<a id="family-nn-matrix"></a>
### Матричные произведения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Две матрицы; число столбцов первой после транспонирования равно числу строк второй. |
| `ta`, `tb` | Признаки транспонирования операндов перед умножением. |
| `m`, `n`, `k`, `c` | В `gemm` результат `c` имеет размер m×n, внутренняя размерность произведения — k. |

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensor.lm2#L3129)
- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L3146)
- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L3238)
- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L3239)


<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `model`, `name` | Модель и имя нужного входа/выхода. |
| `x`, `t`, `w`, `b` | Входной тензор, веса и bias; affine вычисляет матричное произведение и прибавляет bias по выходным координатам. |
| `l`, `cache`, `training` | Слой, сохраняемые промежуточные значения и режим обучения. |
| `callbak`, `data`, `kind` | Callback пользовательского слоя, его данные и вид операции. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L3132)
- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L3142)
- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L3143)
- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L3152)
- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L3154)
- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L3155)
- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3191)


<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `t`, `axis` | Тензор и ось сведения. |
| `keep_dims` | Сохраняет сведённую ось с размером 1. |
| `reduce_op`, `init_val` | Callback объединения двух значений и начальное значение накопителя. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L3147)
- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L3149)
- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L3150)
- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L3157)
- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L3162)


<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `shape`, `ndim` | Массив размеров и число осей создаваемого тензора. |
| `value`, `values` | Общее значение заполнения или массив начальных элементов. |
| `t`, `model`, `l`, `c` | Тензор, модель, слой или cache, ресурсы которых освобождаются. |
| `dev` | Устройство размещения данных тензора. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L3151)
- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3163)
- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L3164)
- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L3165)
- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L3166)
- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L3170)
- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3188)
- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3190)
- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L3192)


<a id="family-data"></a>
### Данные и сериализация

**Аргументы:** `filename` — Файл сериализованной модели для чтения либо записи указанной операцией.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L3153)
- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L3171)


<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `d`, `dev` | Состояние LayerNorm, размер последней оси и устройство хранения параметров. |
| `x`, `cache`, `c` | Входной тензор и cache статистики для последующего backward; `cache_free` освобождает его. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3221)
- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3223)
- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3224)
- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L3225)


<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `t`, `input` | Входной тензор; формы `_inplace` изменяют его данные. |
| `out`, `n` | Выходной массив и число элементов в low-level формах. |
| `alpha` | Наклон отрицательной части LeakyReLU. |
| `axis`, `dim` | Ось нормализации softmax либо размер последнего измерения в векторной форме. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L3119)
- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L3120)
- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L3123)
- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L3124)
- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L3125)
- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L3127)
- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3144)
- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3158)
- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L3159)
- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L3160)
- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L3217)
- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L3218)
- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L3248)
- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L3249)
- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L3260)
- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L3261)
- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L3265)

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

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3130)
- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3133)
- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3135)
- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3138)
- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L3148)
- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L3186)
- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L3194)
- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3195)
- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3197)
- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3198)
- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L3199)
- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3200)
- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3202)
- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3203)
- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L3204)
- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3207)
- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3209)
- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3210)
- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L3211)
- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L3215)
- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L3219)
- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L3240)
- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3242)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | Состояние LSTM, размер входа/скрытого состояния и устройство. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Вход одного шага/последовательности и начальные либо предыдущие скрытое состояние и память. |
| `h_n`, `c_n`, `c_out` | Выходные конечные состояния последовательности либо новая память шага. |
| `cache`, `c` | Сохранённые промежуточные значения для backward; соответствующие `cache_free` освобождают их. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3230)
- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3233)
- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L3234)
- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L3235)
- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L3236)
- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L3237)

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `l` | Линейный слой с матрицей весов и bias. |
| `x` | Входной тензор с последним размером, равным числу входов слоя; результат имеет число выходов слоя. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L3228)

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

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L3244)
- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L3141)
- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3181)
- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L3182)
- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L3183)
- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3187)
- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3189)
- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3196)
- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3201)
- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L3205)
- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3208)
- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3216)
- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3222)
- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3227)
- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3231)
- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L3232)
- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3241)
- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3250)
- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L3251)
- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L3255)
- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L3256)
- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L3257)
- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L3258)

<a id="example-capi_39f1c95ba963d9cb"></a>
### Пример: `tensor\ut_mse`

Сравнение предсказания [1,3] с целью [1,1]: средний квадрат разностей равен 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: tensor\utensil\prepared\ut_mse(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/tensors_utensil.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/tensors_utensil.help.lmx#L70)


<a id="purpose-utilities"></a>
## Генерация случайных значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ndim`, `dim` | Число осей и массив размеров создаваемого тензора. |
| `mean`, `stddev` | Среднее и стандартное отклонение нормального распределения. |
| `dev` | Устройство хранения результата. |

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L3247)

[Все группы операторов](../operators.ru.md)
