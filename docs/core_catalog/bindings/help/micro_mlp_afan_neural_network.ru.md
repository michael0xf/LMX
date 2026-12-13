# micro_mlp:afan_neural_network — справка по методам

Закреплённая версия исходников: `pinned snapshot 2024-07-05`. Лицензия: NOASSERTION.

<a id="example"></a>
## Пример на LMX · `compute_error`

Сеть выдала 3 вместо ожидаемой единицы. Оценим ошибку как половину квадрата разности.

```lm2
PredictionLoss:
    return: double
    run:
        double: prediction := 3.0
        double: target := 1.0
        return: ml\afan_neural_network\compute_error(prediction target)
```

Разность равна 2, а половина её квадрата тоже равна 2. При совпадении прогноза с целью результат был бы нулевым.

[`compute_error`](#method-capi_c55981e6d1e00d43)

## Практические примеры

- [Нейрон с заданными весом и смещением](#scenario-more_science_linear_neuron)

## Примеры вызовов

[`compute_loss_derivative`](#worked-capi_abaccd0c59cda47f) · [`load_network`](#worked-capi_6dd628d2b2abb103)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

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

**Реализация C:** [neural_network.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-65)

Источник: [neural_network.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-65)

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

**Реализация C:** [neural_network.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-82)

Источник: [neural_network.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-65)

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

**Форма вызова [`backward_propagation`](../ml.lm2#L162):**

```lm2
ml\afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
```

**Реализация C:** [neural_network.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-160)

Источник: [neural_network.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-153)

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

Ожидаемый результат — `2.0`.

**Форма вызова [`compute_error`](../ml.lm2#L60):**

```lm2
ml\afan_neural_network\compute_error(input_output input_expected_output)
```

**Реализация C:** [neural_network.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-141)

Источник: [neural_network.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:53](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-53)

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

**Форма вызова [`compute_loss`](../ml.lm2#L178):**

```lm2
ml\afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
```

**Реализация C:** [neural_network.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-99)

Источник: [neural_network.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-54) · [Адаптер LMX: ml.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-167) · [neural_network.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-99)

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

<a id="worked-capi_abaccd0c59cda47f"></a>
**Пример на LMX · `compute_loss_derivative`**

Измерим отклонение результата `compute_loss_derivative` от опорного значения `reference`.

```lm2
double: observed := ml\afan_neural_network\compute_loss_derivative(output expected_output loss_function)
double: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [neural_network.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-127)

Источник: [neural_network.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-55) · [Адаптер LMX: ml.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-83)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_f72c89f5c15a80d2"></a>
## `create_network`

Создано afan на 2024/7/6.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_layers` | `int` | Полное число слоёв, включая входной и выходной. † |
| `neurons_per_layer` | `const: @int` | Число нейронов каждого из num_layers слоёв. † |
| `activation` | `ActivationFunction` | Функция активации вычисляемых выходов нейронов сети. † |
| `lossFunction` | `LossFunction` | Выбор функции потерь: MSE, перекрёстная энтропия, бинарная перекрёстная энтропия или абсолютная ошибка. † |

**Тип результата LMX:** `@NeuralNetwork`.

```c
NeuralNetwork * create_network ( int num_layers , const int * neurons_per_layer , ActivationFunction activation , LossFunction lossFunction )
```

**Нативный результат:** `NeuralNetwork *`.

**Форма вызова [`create_network`](../ml.lm2#L109):**

```lm2
ml\afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
```

**Реализация C:** [neural_network.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-7)

Источник: [neural_network.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-1) · [neural_network.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:97](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-97)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_ed0faad8871e1ca0"></a>
## `forward_propagation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `network` | `@NeuralNetwork` | Сеть со слоями нейронов, весами/смещениями, выходами/дельтами и выбранными функциями активации/потерь. † |
| `input` | `const: @double` | Значения признаков для выходов нейронов входного слоя. † |

```c
void forward_propagation ( NeuralNetwork * network , const double * input )
```

**Нативный результат:** `void`.

**Форма вызова [`forward_propagation`](../ml.lm2#L133):**

```lm2
ml\afan_neural_network\forward_propagation(input_network input_input)
```

**Реализация C:** [neural_network.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-145)

Источник: [neural_network.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-126)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

<a id="scenario-more_science_linear_neuron"></a>
**Нейрон с заданными весом и смещением**

Создадим входной и выходной слои по одному нейрону. Для линейной активации зададим вес 2 и смещение 1, чтобы сеть вычисляла y=2x+1.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/micro_mlp_afan_neural_network.lm2"

LinearNeuron:
    return: int
    run:
        [2]int: sizes := [1, 1]
        [1]double: input := [3]
        @ml\afan_neural_network\NeuralNetwork: net := ml\create_network(2 @sizes[0] AfanNeuralNetworkNative\linearActivation() AfanNeuralNetworkNative\meanSquaredError())
        Standard\assert(net != 0)
        net\layers[1]\neurons[0]\weights[0] := 2
        net\layers[1]\neurons[0]\bias := 1
        ml\forward_propagation(net @input[0])
        Standard\assert(net\layers[1]\neurons[0]\output = 7)
        ml\free_network(net)
        Standard\puts("linear neuron: 2 * 3 + 1 = 7")
        return: 0
```

На входе 3 сеть возвращает 7. Явные параметры делают результат независимым от случайной инициализации; память сети освобождается.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`free_network`](../ml.lm2#L188):**

```lm2
ml\afan_neural_network\free_network(input_network)
```

**Реализация C:** [neural_network.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-188)

Источник: [neural_network.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-183)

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

**Форма вызова [`initialize_weights`](../ml.lm2#L148):**

```lm2
ml\afan_neural_network\initialize_weights(input_network input_min input_max)
```

**Реализация C:** [neural_network.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-47)

Источник: [neural_network.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-138) · [neural_network.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-47)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_6dd628d2b2abb103"></a>
## `load_network`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@NeuralNetwork`.

```c
NeuralNetwork * load_network ( const char * filename )
```

**Нативный результат:** `NeuralNetwork *`.

**Форма вызова [`load_network`](../ml.lm2#L48):**

```lm2
ml\afan_neural_network\load_network(input_filename)
```

<a id="worked-capi_6dd628d2b2abb103"></a>
**Пример на LMX · `load_network`**

Сохраним адрес, возвращённый `load_network`, и проверим его перед обращением к данным.

```lm2
@ml\afan_neural_network\NeuralNetwork: address := ml\afan_neural_network\load_network(filename)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [neural_network.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-231)

Источник: [neural_network.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-58) · [Адаптер LMX: ml.lm2:43](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-43)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_f698e816fb4822c1"></a>
## `save_network`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `network` | `@NeuralNetwork` | Сеть со слоями нейронов, весами/смещениями, выходами/дельтами и выбранными функциями активации/потерь. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
void save_network ( NeuralNetwork * network , const char * filename )
```

**Нативный результат:** `void`.

**Форма вызова [`save_network`](../ml.lm2#L121):**

```lm2
ml\afan_neural_network\save_network(input_network input_filename)
```

**Реализация C:** [neural_network.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-201)

Источник: [neural_network.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-114)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)
