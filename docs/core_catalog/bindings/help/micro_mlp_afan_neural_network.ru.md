# micro_mlp:afan_neural_network — справка по методам

Закреплённая версия исходников: `pinned snapshot 2024-07-05`. Лицензия: NOASSERTION.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_4740df7b22b29d1d"></a>
## `activation_function`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Скалярное значение до активации для преобразования. † |
| `func` | `ActivationFunction` | Перечисление выбора ReLU, sigmoid, tanh, линейной либо leaky ReLU активации. † |

**Тип результата LMX:** `double`.

```c
double activation_function ( double x , ActivationFunction func )
```

**Нативный результат:** `double`.

**Форма вызова [`activation_function`](../ml.lm2#L72):**

```lm2
ml\afan_neural_network\activation_function(input_x input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-65)

Источник: [neural_network.h:52](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L52)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_2e329ad92dbc0d2c"></a>
## `activation_function_derivative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Выход активации для формул производных sigmoid/tanh; выпрямители используют его знак. † |
| `func` | `ActivationFunction` | Перечисление выбора ReLU, sigmoid, tanh, линейной либо leaky ReLU активации. † |

**Тип результата LMX:** `double`.

```c
double activation_function_derivative ( double x , ActivationFunction func )
```

**Нативный результат:** `double`.

**Форма вызова [`activation_function_derivative`](../ml.lm2#L78):**

```lm2
ml\afan_neural_network\activation_function_derivative(input_x input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-82)

Источник: [neural_network.h:53](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L53)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_e56fc63f281e8470"></a>
## `backward_propagation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `network` | `@NeuralNetwork` | Сеть со слоями нейронов, весами/смещениями, выходами/дельтами и выбранными функциями активации/потерь. † |
| `expected_output` | `@double` | Целевое значение каждого выхода сети для сравнения с предсказанными значениями. † |
| `learning_rate` | `double` | Размер шага обновления весов и смещений по обратным градиентам. † |

```c
void backward_propagation ( NeuralNetwork * network , double * expected_output , double learning_rate )
```

**Нативный результат:** `void`.

**Форма вызова [`backward_propagation`](../ml.lm2#L157):**

```lm2
ml\afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-160)

Источник: [neural_network.h:51](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L51)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_c55981e6d1e00d43"></a>
## `compute_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output` | `double` | Предсказанное значение выхода для вычисления расхождения или производной потерь. † |
| `expected_output` | `double` | Целевое значение, соответствующее предсказанному скалярному выходу. † |

**Тип результата LMX:** `double`.

```c
double compute_error ( double output , double expected_output )
```

**Нативный результат:** `double`.

**Пример LMX:**

```lm2
ml\afan_neural_network\compute_error(3.0 1.0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`compute_error`](../ml.lm2#L60):**

```lm2
ml\afan_neural_network\compute_error(input_output input_expected_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-141)

Источник: [neural_network.h:56](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L56)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_4c5c719b086d7fe8"></a>
## `compute_loss`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output` | `@double` | Предсказанные выходы сети, сравниваемые с целевыми значениями при вычислении ошибки. † |
| `expected_output` | `@double` | Целевое значение каждого выхода сети для сравнения с предсказанными значениями. † |
| `length` | `int` | Число пар предсказание–цель, учитываемых в потерях. † |
| `loss_function` | `LossFunction` | Выбор функции потерь: MSE, перекрёстная энтропия, бинарная перекрёстная энтропия или абсолютная ошибка. † |

**Тип результата LMX:** `double`.

```c
double compute_loss ( double * output , double * expected_output , int length , LossFunction loss_function )
```

**Нативный результат:** `double`.

**Форма вызова [`compute_loss`](../ml.lm2#L173):**

```lm2
ml\afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-99)

Источник: [neural_network.h:54](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L54) · [neural_network.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.c#L99)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_abaccd0c59cda47f"></a>
## `compute_loss_derivative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output` | `double` | Предсказанное значение выхода для вычисления расхождения или производной потерь. † |
| `expected_output` | `double` | Целевое значение, соответствующее предсказанному скалярному выходу. † |
| `loss_function` | `LossFunction` | Выбор функции потерь: MSE, перекрёстная энтропия, бинарная перекрёстная энтропия или абсолютная ошибка. † |

**Тип результата LMX:** `double`.

```c
double compute_loss_derivative ( double output , double expected_output , LossFunction loss_function )
```

**Нативный результат:** `double`.

**Форма вызова [`compute_loss_derivative`](../ml.lm2#L92):**

```lm2
ml\afan_neural_network\compute_loss_derivative(input_output input_expected_output input_loss_function)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-127)

Источник: [neural_network.h:55](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L55)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_f72c89f5c15a80d2"></a>
## `create_network`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_layers` | `int` | Полное число слоёв, включая входной и выходной. † |
| `neurons_per_layer` | `const_int_ptr` | Число нейронов каждого из num_layers слоёв. † |
| `activation` | `ActivationFunction` | Функция активации вычисляемых выходов нейронов сети. † |
| `lossFunction` | `LossFunction` | Выбор функции потерь: MSE, перекрёстная энтропия, бинарная перекрёстная энтропия или абсолютная ошибка. † |

**Тип результата LMX:** `@NeuralNetwork`.

```c
NeuralNetwork * create_network ( int num_layers , const int * neurons_per_layer , ActivationFunction activation , LossFunction lossFunction )
```

Создано afan на 2024/7/6.

**Нативный результат:** `NeuralNetwork *`.

**Форма вызова [`create_network`](../ml.lm2#L109):**

```lm2
ml\afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-7)

Источник: [neural_network.c:1](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.c#L1) · [neural_network.h:47](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L47)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_ed0faad8871e1ca0"></a>
## `forward_propagation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `network` | `@NeuralNetwork` | Сеть со слоями нейронов, весами/смещениями, выходами/дельтами и выбранными функциями активации/потерь. † |
| `input` | `const_double_ptr` | Значения признаков для выходов нейронов входного слоя. † |

```c
void forward_propagation ( NeuralNetwork * network , const double * input )
```

**Нативный результат:** `void`.

**Форма вызова [`forward_propagation`](../ml.lm2#L131):**

```lm2
ml\afan_neural_network\forward_propagation(input_network input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-145)

Источник: [neural_network.h:50](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L50)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_c8c0c1b569cb694b"></a>
## `free_network`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `network` | `@NeuralNetwork` | Сеть со слоями нейронов, весами/смещениями, выходами/дельтами и выбранными функциями активации/потерь. † |

```c
void free_network ( NeuralNetwork * network )
```

**Нативный результат:** `void`.

**Форма вызова [`free_network`](../ml.lm2#L182):**

```lm2
ml\afan_neural_network\free_network(input_network)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-188)

Источник: [neural_network.h:48](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L48)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_6a8dea120ad65df6"></a>
## `initialize_weights`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `network` | `@NeuralNetwork` | Сеть со слоями нейронов, весами/смещениями, выходами/дельтами и выбранными функциями активации/потерь. † |
| `min` | `double` | Нижняя граница случайной инициализации смещений; масштаб весов отдельно выбирается по виду активации. † |
| `max` | `double` | Верхняя граница случайной инициализации смещений; не ограничивает начальные веса. † |

```c
void initialize_weights ( NeuralNetwork * network , double min , double max )
```

**Нативный результат:** `void`.

**Форма вызова [`initialize_weights`](../ml.lm2#L144):**

```lm2
ml\afan_neural_network\initialize_weights(input_network input_min input_max)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-47)

Источник: [neural_network.h:49](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L49) · [neural_network.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.c#L47)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_6dd628d2b2abb103"></a>
## `load_network`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@NeuralNetwork`.

```c
NeuralNetwork * load_network ( const char * filename )
```

**Нативный результат:** `NeuralNetwork *`.

**Форма вызова [`load_network`](../ml.lm2#L48):**

```lm2
ml\afan_neural_network\load_network(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-231)

Источник: [neural_network.h:58](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L58)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_f698e816fb4822c1"></a>
## `save_network`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `network` | `@NeuralNetwork` | Сеть со слоями нейронов, весами/смещениями, выходами/дельтами и выбранными функциями активации/потерь. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
void save_network ( NeuralNetwork * network , const char * filename )
```

**Нативный результат:** `void`.

**Форма вызова [`save_network`](../ml.lm2#L120):**

```lm2
ml\afan_neural_network\save_network(input_network input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [neural_network.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-201)

Источник: [neural_network.h:57](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L57)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)
