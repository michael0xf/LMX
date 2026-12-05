# Тензоры

Тензоры — библиотеки mint и utensil.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `t` | Тензор с формой и хранилищем; `retain` сохраняет ссылку, `clone` копирует данные, `free` освобождает ссылку. |
| `ndim`, `dim` | Число осей и массив их размеров; число элементов равно произведению размеров. |
| `dev` | Устройство хранения/вычисления CPU или GPU для создаваемого/переносимого тензора. |
| `data`, `in`, `out` | Исходные значения либо потоки чтения/записи тензора. |

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2040)
- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2334)
- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2310)
- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2298)
- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2170)
- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1212)
- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1330)
- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1618)
- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1630)
- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1791)
- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1835)
- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2247)

<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Исходный тензор либо массив из `num_inputs` тензоров объединения. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Число осей и размеры новой формы; reshape сохраняет число элементов. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Выбранные оси, их число, границы и шаги среза. |
| `target_height`, `target_width`, `splits`, `n_split` | Размер изображения после resize либо длины частей и их число при split. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1711)
- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2361)
- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensors_mint.lm3#L524)
- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensors_mint.lm3#L593)
- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1045)
- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1070)
- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1084)
- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1101)
- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1117)
- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1129)
- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2156)
- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2347)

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

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1123)
- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L951)
- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2182)
- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L936)
- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L966)
- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L981)
- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1023)
- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1038)
- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1094)
- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensors_mint.lm3#L482)
- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensors_mint.lm3#L556)
- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensors_mint.lm3#L569)
- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensors_mint.lm3#L607)
- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensors_mint.lm3#L673)
- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensors_mint.lm3#L824)
- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensors_mint.lm3#L890)
- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensors_mint.lm3#L971)
- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensors_mint.lm3#L983)
- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensors_mint.lm3#L995)
- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1031)
- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1058)
- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1142)
- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1199)
- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1521)
- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1606)
- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2065)
- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2078)
- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2285)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Две матрицы; число столбцов первой после транспонирования равно числу строк второй. |
| `ta`, `tb` | Признаки транспонирования операндов перед умножением. |
| `m`, `n`, `k`, `c` | В `gemm` результат `c` имеет размер m×n, внутренняя размерность произведения — k. |

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1137)
- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensors_mint.lm3#L689)
- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1970)
- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1983)


<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `model`, `name` | Модель и имя нужного входа/выхода. |
| `x`, `t`, `w`, `b` | Входной тензор, веса и bias; affine вычисляет матричное произведение и прибавляет bias по выходным координатам. |
| `l`, `cache`, `training` | Слой, сохраняемые промежуточные значения и режим обучения. |
| `callbak`, `data`, `kind` | Callback пользовательского слоя, его данные и вид операции. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensors_mint.lm3#L495)
- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensors_mint.lm3#L636)
- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensors_mint.lm3#L648)
- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensors_mint.lm3#L771)
- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensors_mint.lm3#L796)
- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensors_mint.lm3#L810)
- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1303)


<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `t`, `axis` | Тензор и ось сведения. |
| `keep_dims` | Сохраняет сведённую ось с размером 1. |
| `reduce_op`, `init_val` | Callback объединения двух значений и начальное значение накопителя. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensors_mint.lm3#L702)
- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensors_mint.lm3#L731)
- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensors_mint.lm3#L745)
- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensors_mint.lm3#L837)
- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensors_mint.lm3#L903)


<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `shape`, `ndim` | Массив размеров и число осей создаваемого тензора. |
| `value`, `values` | Общее значение заполнения или массив начальных элементов. |
| `t`, `model`, `l`, `c` | Тензор, модель, слой или cache, ресурсы которых освобождаются. |
| `dev` | Устройство размещения данных тензора. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensors_mint.lm3#L759)
- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensors_mint.lm3#L917)
- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensors_mint.lm3#L930)
- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensors_mint.lm3#L944)
- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensors_mint.lm3#L957)
- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1007)
- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1262)
- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1291)
- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1318)


<a id="family-data"></a>
### Данные и сериализация

**Аргументы:** `filename` — Файл сериализованной модели для чтения либо записи указанной операцией.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensors_mint.lm3#L784)
- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensors_mint.lm3#L1019)


<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `d`, `dev` | Состояние LayerNorm, размер последней оси и устройство хранения параметров. |
| `x`, `cache`, `c` | Входной тензор и cache статистики для последующего backward; `cache_free` освобождает его. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1724)
- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1753)
- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1765)
- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1779)


<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `t`, `input` | Входной тензор; формы `_inplace` изменяют его данные. |
| `out`, `n` | Выходной массив и число элементов в low-level формах. |
| `alpha` | Наклон отрицательной части LeakyReLU. |
| `axis`, `dim` | Ось нормализации softmax либо размер последнего измерения в векторной форме. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L995)
- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1009)
- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1052)
- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1066)
- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1080)
- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1109)
- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L660)
- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L853)
- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensors_mint.lm3#L865)
- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensors_mint.lm3#L877)
- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1671)
- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1683)
- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2106)
- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2118)
- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2260)
- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2272)
- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2322)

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

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L468)
- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L509)
- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L538)
- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L581)
- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensors_mint.lm3#L716)
- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1226)
- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1342)
- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1362)
- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1396)
- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1408)
- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1422)
- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1434)
- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1469)
- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1481)
- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1495)
- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1534)
- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1568)
- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1580)
- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1594)
- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1645)
- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1695)
- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1998)
- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2028)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | Состояние LSTM, размер входа/скрытого состояния и устройство. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Вход одного шага/последовательности и начальные либо предыдущие скрытое состояние и память. |
| `h_n`, `c_n`, `c_out` | Выходные конечные состояния последовательности либо новая память шага. |
| `cache`, `c` | Сохранённые промежуточные значения для backward; соответствующие `cache_free` освобождают их. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1847)
- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1899)
- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1911)
- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1929)
- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1941)
- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1953)

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `l` | Линейный слой с матрицей весов и bias. |
| `x` | Входной тензор с последним размером, равным числу входов слоя; результат имеет число выходов слоя. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1822)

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

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2051)
- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensors_mint.lm3#L621)
- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1156)
- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1174)
- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1186)
- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1242)
- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1275)
- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1380)
- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1453)
- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1507)
- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1552)
- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1657)
- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1737)
- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1806)
- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1861)
- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L1882)
- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2015)
- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2130)
- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2143)
- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2195)
- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2210)
- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2222)
- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2235)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `ndim`, `dim` | Число осей и массив размеров создаваемого тензора. |
| `mean`, `stddev` | Среднее и стандартное отклонение нормального распределения. |
| `dev` | Устройство хранения результата. |

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensors_utensil.lm3#L2090)

[Все группы операторов](../operators.ru.md)
