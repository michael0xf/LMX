# Тензоры

Тензоры — библиотеки mint и utensil.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `tensor`.

Тензор сочетает массив значений с формой. Перед операцией проверьте размеры осей и выберите нужное действие: поэлементную арифметику, матричное умножение или свёртку по оси. Операции модели дополнительно используют параметры слоёв и промежуточное состояние.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| mint | [Справка](../../docs/core_catalog/bindings/tensors_mint.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/tensor.lm2#L3) | Компактная реализация тензоров и исполнения нейронных сетей. |
| utensil | [Справка](../../docs/core_catalog/bindings/tensors_utensil.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/tensor.lm2#L965) | Тензорные операции и утилиты нейронных сетей. |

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

- [`tensor\ut_metal_ctx`](../../docs/core_catalog/bindings/tensor.lm2#L1493)
- [`tensor\ut_to_device`](../../docs/core_catalog/bindings/tensor.lm2#L1333)
- [`tensor\ut_sync_gpu`](../../docs/core_catalog/bindings/tensor.lm2#L1907)
- [`tensor\ut_sync_cpu`](../../docs/core_catalog/bindings/tensor.lm2#L1902)
- [`tensor\ut_retain`](../../docs/core_catalog/bindings/tensor.lm2#L1897)
- [`tensor\ut_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1101)
- [`tensor\ut_clone`](../../docs/core_catalog/bindings/tensor.lm2#L1887)
- [`tensor\ut_free`](../../docs/core_catalog/bindings/tensor.lm2#L1892)
- [`tensor\ut_from_data`](../../docs/core_catalog/bindings/tensor.lm2#L1115)
- [`tensor\ut_linear_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L974)
- [`tensor\ut_linear_free`](../../docs/core_catalog/bindings/tensor.lm2#L1677)
- [`tensor\ut_shape_new`](../../docs/core_catalog/bindings/tensor.lm2#L1073)

<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `inputs`, `num_inputs` | Исходный тензор либо массив из `num_inputs` тензоров объединения. |
| `ndim`, `dims`, `dim`, `new_shape`, `new_ndim` | Число осей и размеры новой формы; reshape сохраняет число элементов. |
| `axis`, `axes`, `num_axes`, `starts`, `ends`, `steps` | Выбранные оси, их число, границы и шаги среза. |
| `target_height`, `target_width`, `splits`, `n_split` | Размер изображения после resize либо длины частей и их число при split. |

- [`tensor\ut_index`](../../docs/core_catalog/bindings/tensor.lm2#L1127)
- [`tensor\ut_view`](../../docs/core_catalog/bindings/tensor.lm2#L1309)
- [`tensor\mt_concat`](../../docs/core_catalog/bindings/tensor.lm2#L131)
- [`tensor\mt_image_resize`](../../docs/core_catalog/bindings/tensor.lm2#L143)
- [`tensor\mt_tensor_permute_dims`](../../docs/core_catalog/bindings/tensor.lm2#L478)
- [`tensor\mt_tensor_reshape_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L251)
- [`tensor\mt_tensor_slice`](../../docs/core_catalog/bindings/tensor.lm2#L311)
- [`tensor\mt_tensor_split`](../../docs/core_catalog/bindings/tensor.lm2#L225)
- [`tensor\mt_tensor_squeeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L467)
- [`tensor\mt_tensor_unsqueeze_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L63)
- [`tensor\ut_reshape`](../../docs/core_catalog/bindings/tensor.lm2#L1321)
- [`tensor\ut_transpose`](../../docs/core_catalog/bindings/tensor.lm2#L1223)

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

- [`tensor\ew_unary`](../../docs/core_catalog/bindings/tensor.lm2#L1422)
- [`tensor\ew_binary`](../../docs/core_catalog/bindings/tensor.lm2#L1483)
- [`tensor\ut_scale`](../../docs/core_catalog/bindings/tensor.lm2#L1139)
- [`tensor\ew_add`](../../docs/core_catalog/bindings/tensor.lm2#L1436)
- [`tensor\ew_div`](../../docs/core_catalog/bindings/tensor.lm2#L1441)
- [`tensor\ew_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1374)
- [`tensor\ew_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1446)
- [`tensor\ew_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1389)
- [`tensor\ew_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1451)
- [`tensor\mt_add`](../../docs/core_catalog/bindings/tensor.lm2#L344)
- [`tensor\mt_div`](../../docs/core_catalog/bindings/tensor.lm2#L349)
- [`tensor\mt_exp`](../../docs/core_catalog/bindings/tensor.lm2#L333)
- [`tensor\mt_image_standardize`](../../docs/core_catalog/bindings/tensor.lm2#L490)
- [`tensor\mt_local_response_norm`](../../docs/core_catalog/bindings/tensor.lm2#L91)
- [`tensor\mt_mul`](../../docs/core_catalog/bindings/tensor.lm2#L359)
- [`tensor\mt_sub`](../../docs/core_catalog/bindings/tensor.lm2#L364)
- [`tensor\mt_tensor_clone`](../../docs/core_catalog/bindings/tensor.lm2#L442)
- [`tensor\mt_tensor_count_element`](../../docs/core_catalog/bindings/tensor.lm2#L447)
- [`tensor\mt_tensor_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L452)
- [`tensor\mt_tensor_pad`](../../docs/core_catalog/bindings/tensor.lm2#L264)
- [`tensor\mt_tensor_print`](../../docs/core_catalog/bindings/tensor.lm2#L462)
- [`tensor\mt_upsample`](../../docs/core_catalog/bindings/tensor.lm2#L24)
- [`tensor\ut_add`](../../docs/core_catalog/bindings/tensor.lm2#L1550)
- [`tensor\ut_div`](../../docs/core_catalog/bindings/tensor.lm2#L1555)
- [`tensor\ut_exp`](../../docs/core_catalog/bindings/tensor.lm2#L1504)
- [`tensor\ut_mul`](../../docs/core_catalog/bindings/tensor.lm2#L1565)
- [`tensor\ut_neg`](../../docs/core_catalog/bindings/tensor.lm2#L1519)
- [`tensor\ut_sub`](../../docs/core_catalog/bindings/tensor.lm2#L1570)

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

- [`tensor\gemm`](../../docs/core_catalog/bindings/tensor.lm2#L1469)
- [`tensor\mt_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L354)
- [`tensor\ut_matmul`](../../docs/core_catalog/bindings/tensor.lm2#L1560)
- [`tensor\ut_matmul_t`](../../docs/core_catalog/bindings/tensor.lm2#L1347)


<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `model`, `name` | Модель и имя нужного входа/выхода. |
| `x`, `t`, `w`, `b` | Входной тензор, веса и bias; affine вычисляет матричное произведение и прибавляет bias по выходным координатам. |
| `l`, `cache`, `training` | Слой, сохраняемые промежуточные значения и режим обучения. |
| `callbak`, `data`, `kind` | Callback пользовательского слоя, его данные и вид операции. |

- [`tensor\mt_affine`](../../docs/core_catalog/bindings/tensor.lm2#L512)
- [`tensor\mt_layer_debug_info`](../../docs/core_catalog/bindings/tensor.lm2#L389)
- [`tensor\mt_layer_kind_to_string`](../../docs/core_catalog/bindings/tensor.lm2#L322)
- [`tensor\mt_model_get_output`](../../docs/core_catalog/bindings/tensor.lm2#L410)
- [`tensor\mt_model_run`](../../docs/core_catalog/bindings/tensor.lm2#L238)
- [`tensor\mt_model_set_input`](../../docs/core_catalog/bindings/tensor.lm2#L422)
- [`tensor\ut_batchnorm2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1361)


<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `t`, `axis` | Тензор и ось сведения. |
| `keep_dims` | Сохраняет сведённую ось с размером 1. |
| `reduce_op`, `init_val` | Callback объединения двух значений и начальное значение накопителя. |

- [`tensor\mt_max`](../../docs/core_catalog/bindings/tensor.lm2#L104)
- [`tensor\mt_mean`](../../docs/core_catalog/bindings/tensor.lm2#L109)
- [`tensor\mt_min`](../../docs/core_catalog/bindings/tensor.lm2#L114)
- [`tensor\mt_reduce`](../../docs/core_catalog/bindings/tensor.lm2#L197)
- [`tensor\mt_sum`](../../docs/core_catalog/bindings/tensor.lm2#L119)


<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `shape`, `ndim` | Массив размеров и число осей создаваемого тензора. |
| `value`, `values` | Общее значение заполнения или массив начальных элементов. |
| `t`, `model`, `l`, `c` | Тензор, модель, слой или cache, ресурсы которых освобождаются. |
| `dev` | Устройство размещения данных тензора. |

- [`tensor\mt_model_free`](../../docs/core_catalog/bindings/tensor.lm2#L399)
- [`tensor\mt_tensor_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L47)
- [`tensor\mt_tensor_alloc_fill`](../../docs/core_catalog/bindings/tensor.lm2#L76)
- [`tensor\mt_tensor_alloc_random`](../../docs/core_catalog/bindings/tensor.lm2#L52)
- [`tensor\mt_tensor_alloc_values`](../../docs/core_catalog/bindings/tensor.lm2#L210)
- [`tensor\mt_tensor_free`](../../docs/core_catalog/bindings/tensor.lm2#L457)
- [`tensor\ut_batchnorm2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1050)
- [`tensor\ut_batchnorm2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L1580)
- [`tensor\ut_batchnorm2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L1652)


<a id="family-data"></a>
### Данные и сериализация

**Аргументы:** `filename` — Файл сериализованной модели для чтения либо записи указанной операцией.

- [`tensor\mt_model_load`](../../docs/core_catalog/bindings/tensor.lm2#L374)
- [`tensor\mt_tensor_load_image`](../../docs/core_catalog/bindings/tensor.lm2#L379)


<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `d`, `dev` | Состояние LayerNorm, размер последней оси и устройство хранения параметров. |
| `x`, `cache`, `c` | Входной тензор и cache статистики для последующего backward; `cache_free` освобождает его. |

- [`tensor\ut_layernorm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1061)
- [`tensor\ut_layernorm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L1600)
- [`tensor\ut_layernorm_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1788)
- [`tensor\ut_layernorm_free`](../../docs/core_catalog/bindings/tensor.lm2#L1672)


<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `t`, `input` | Входной тензор; формы `_inplace` изменяют его данные. |
| `out`, `n` | Выходной массив и число элементов в low-level формах. |
| `alpha` | Наклон отрицательной части LeakyReLU. |
| `axis`, `dim` | Ось нормализации softmax либо размер последнего измерения в векторной форме. |

- [`tensor\ew_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1379)
- [`tensor\ew_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1384)
- [`tensor\ew_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1394)
- [`tensor\ew_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1399)
- [`tensor\ew_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1404)
- [`tensor\ew_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1409)
- [`tensor\mt_leaky_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L10)
- [`tensor\mt_relu_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L432)
- [`tensor\mt_sigmoid_inplace`](../../docs/core_catalog/bindings/tensor.lm2#L437)
- [`tensor\mt_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L36)
- [`tensor\ut_hardsigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1509)
- [`tensor\ut_hardswish`](../../docs/core_catalog/bindings/tensor.lm2#L1514)
- [`tensor\ut_relu`](../../docs/core_catalog/bindings/tensor.lm2#L1524)
- [`tensor\ut_relu6`](../../docs/core_catalog/bindings/tensor.lm2#L1529)
- [`tensor\ut_sigmoid`](../../docs/core_catalog/bindings/tensor.lm2#L1534)
- [`tensor\ut_softmax`](../../docs/core_catalog/bindings/tensor.lm2#L1167)
- [`tensor\ut_tanh`](../../docs/core_catalog/bindings/tensor.lm2#L1539)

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

- [`tensor\mt_adaptive_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L155)
- [`tensor\mt_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L169)
- [`tensor\mt_convolve_2d`](../../docs/core_catalog/bindings/tensor.lm2#L295)
- [`tensor\mt_global_avg_pool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L500)
- [`tensor\mt_maxpool_2d`](../../docs/core_catalog/bindings/tensor.lm2#L182)
- [`tensor\ut_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L1238)
- [`tensor\ut_col2im`](../../docs/core_catalog/bindings/tensor.lm2#L1262)
- [`tensor\ut_conv1d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1007)
- [`tensor\ut_conv1d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L1585)
- [`tensor\ut_conv1d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1773)
- [`tensor\ut_conv1d_free`](../../docs/core_catalog/bindings/tensor.lm2#L1657)
- [`tensor\ut_conv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1025)
- [`tensor\ut_conv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L1590)
- [`tensor\ut_conv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1778)
- [`tensor\ut_conv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L1662)
- [`tensor\ut_dwconv2d_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L991)
- [`tensor\ut_dwconv2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L1595)
- [`tensor\ut_dwconv2d_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1783)
- [`tensor\ut_dwconv2d_free`](../../docs/core_catalog/bindings/tensor.lm2#L1667)
- [`tensor\ut_global_avgpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L1917)
- [`tensor\ut_im2col`](../../docs/core_catalog/bindings/tensor.lm2#L1243)
- [`tensor\ut_maxpool2d`](../../docs/core_catalog/bindings/tensor.lm2#L1296)
- [`tensor\ut_maxpool2d_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L1615)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `l`, `in`, `hidden`, `dev` | Состояние LSTM, размер входа/скрытого состояния и устройство. |
| `x`, `x_seq`, `h0`, `c0`, `h_prev`, `c_prev` | Вход одного шага/последовательности и начальные либо предыдущие скрытое состояние и память. |
| `h_n`, `c_n`, `c_out` | Выходные конечные состояния последовательности либо новая память шага. |
| `cache`, `c` | Сохранённые промежуточные значения для backward; соответствующие `cache_free` освобождают их. |

- [`tensor\ut_lstm_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1038)
- [`tensor\ut_lstm_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L1605)
- [`tensor\ut_lstm_forward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1833)
- [`tensor\ut_lstm_free`](../../docs/core_catalog/bindings/tensor.lm2#L1682)
- [`tensor\ut_lstm_seq_cache_free`](../../docs/core_catalog/bindings/tensor.lm2#L1610)
- [`tensor\ut_lstm_step`](../../docs/core_catalog/bindings/tensor.lm2#L1817)

<a id="purpose-model"></a>
## Построение и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `l` | Линейный слой с матрицей весов и bias. |
| `x` | Входной тензор с последним размером, равным числу входов слоя; результат имеет число выходов слоя. |

- [`tensor\ut_linear_forward`](../../docs/core_catalog/bindings/tensor.lm2#L1761)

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

- [`tensor\ut_mse`](../../docs/core_catalog/bindings/tensor.lm2#L1877)
- [`tensor\mt_instance_normalize`](../../docs/core_catalog/bindings/tensor.lm2#L278)
- [`tensor\ut_adam_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1198)
- [`tensor\ut_adam_free`](../../docs/core_catalog/bindings/tensor.lm2#L1855)
- [`tensor\ut_adam_step`](../../docs/core_catalog/bindings/tensor.lm2#L1150)
- [`tensor\ut_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1280)
- [`tensor\ut_batchnorm2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1730)
- [`tensor\ut_conv1d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1735)
- [`tensor\ut_conv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1740)
- [`tensor\ut_cross_entropy`](../../docs/core_catalog/bindings/tensor.lm2#L1845)
- [`tensor\ut_dwconv2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1745)
- [`tensor\ut_global_avgpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1211)
- [`tensor\ut_layernorm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1750)
- [`tensor\ut_linear_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1802)
- [`tensor\ut_lstm_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1701)
- [`tensor\ut_lstm_backward_seq`](../../docs/core_catalog/bindings/tensor.lm2#L1716)
- [`tensor\ut_maxpool2d_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1626)
- [`tensor\ut_relu6_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1637)
- [`tensor\ut_relu_backward`](../../docs/core_catalog/bindings/tensor.lm2#L1642)
- [`tensor\ut_sgd_alloc`](../../docs/core_catalog/bindings/tensor.lm2#L1181)
- [`tensor\ut_sgd_free`](../../docs/core_catalog/bindings/tensor.lm2#L1860)
- [`tensor\ut_sgd_step`](../../docs/core_catalog/bindings/tensor.lm2#L1155)
- [`tensor\ut_sgd_zero`](../../docs/core_catalog/bindings/tensor.lm2#L1865)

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

- [`tensor\ut_randn`](../../docs/core_catalog/bindings/tensor.lm2#L1088)

[Все группы операторов](../operators.ru.md)
