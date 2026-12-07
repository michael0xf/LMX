# micro_mlp:afan_neural_network — справка по методам

Закреплённая версия исходников: `pinned snapshot 2024-07-05`. Лицензия: NOASSERTION.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_4740df7b22b29d1d"></a>
## `activation_function`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `func` | `ActivationFunction` | Параметр исходного C-объявления. |

```c
double activation_function ( double x , ActivationFunction func )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
ml\afan_neural_network\activation_function(x := input_x; func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:52](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e329ad92dbc0d2c"></a>
## `activation_function_derivative`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `func` | `ActivationFunction` | Параметр исходного C-объявления. |

```c
double activation_function_derivative ( double x , ActivationFunction func )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
ml\afan_neural_network\activation_function_derivative(x := input_x; func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:53](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e56fc63f281e8470"></a>
## `backward_propagation`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `network` | `NeuralNetwork *` | Параметр исходного C-объявления. |
| `expected_output` | `double *` | Параметр исходного C-объявления. |
| `learning_rate` | `double` | Параметр исходного C-объявления. |

```c
void backward_propagation ( NeuralNetwork * network , double * expected_output , double learning_rate )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\afan_neural_network\backward_propagation(network := input_network; expected_output := input_expected_output; learning_rate := input_learning_rate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:51](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c55981e6d1e00d43"></a>
## `compute_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output` | `double` | Параметр исходного C-объявления. |
| `expected_output` | `double` | Параметр исходного C-объявления. |

```c
double compute_error ( double output , double expected_output )
```

**Native result:** `double`.

**Пример LMX:**

```lm2
ml\afan_neural_network\compute_error(3.0; 1.0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 2.0. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
ml\afan_neural_network\compute_error(output := input_output; expected_output := input_expected_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:56](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c5c719b086d7fe8"></a>
## `compute_loss`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output` | `double *` | Параметр исходного C-объявления. |
| `expected_output` | `double *` | Параметр исходного C-объявления. |
| `length` | `int` | Параметр исходного C-объявления. |
| `loss_function` | `LossFunction` | Параметр исходного C-объявления. |

```c
double compute_loss ( double * output , double * expected_output , int length , LossFunction loss_function )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
ml\afan_neural_network\compute_loss(output := input_output; expected_output := input_expected_output; length := input_length; loss_function := input_loss_function)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:54](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abaccd0c59cda47f"></a>
## `compute_loss_derivative`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output` | `double` | Параметр исходного C-объявления. |
| `expected_output` | `double` | Параметр исходного C-объявления. |
| `loss_function` | `LossFunction` | Параметр исходного C-объявления. |

```c
double compute_loss_derivative ( double output , double expected_output , LossFunction loss_function )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
ml\afan_neural_network\compute_loss_derivative(output := input_output; expected_output := input_expected_output; loss_function := input_loss_function)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:55](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f72c89f5c15a80d2"></a>
## `create_network`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `num_layers` | `int` | Параметр исходного C-объявления. |
| `neurons_per_layer` | `const int *` | Параметр исходного C-объявления. |
| `activation` | `ActivationFunction` | Параметр исходного C-объявления. |
| `lossFunction` | `LossFunction` | Параметр исходного C-объявления. |

```c
NeuralNetwork * create_network ( int num_layers , const int * neurons_per_layer , ActivationFunction activation , LossFunction lossFunction )
```

Создано afan на 2024/7/6.

**Native result:** `NeuralNetwork *`.

**Форма вызова:**

```lm2
ml\afan_neural_network\create_network(num_layers := input_num_layers; neurons_per_layer := input_neurons_per_layer; activation := input_activation; lossFunction := input_lossFunction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.c:1](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.c#L1) · [neural_network.h:47](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L47)


<a id="method-capi_ed0faad8871e1ca0"></a>
## `forward_propagation`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `network` | `NeuralNetwork *` | Параметр исходного C-объявления. |
| `input` | `const double *` | Параметр исходного C-объявления. |

```c
void forward_propagation ( NeuralNetwork * network , const double * input )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\afan_neural_network\forward_propagation(network := input_network; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:50](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8c0c1b569cb694b"></a>
## `free_network`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `network` | `NeuralNetwork *` | Параметр исходного C-объявления. |

```c
void free_network ( NeuralNetwork * network )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\afan_neural_network\free_network(network := input_network)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:48](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a8dea120ad65df6"></a>
## `initialize_weights`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `network` | `NeuralNetwork *` | Параметр исходного C-объявления. |
| `min` | `double` | Параметр исходного C-объявления. |
| `max` | `double` | Параметр исходного C-объявления. |

```c
void initialize_weights ( NeuralNetwork * network , double min , double max )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\afan_neural_network\initialize_weights(network := input_network; min := input_min; max := input_max)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:49](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dd628d2b2abb103"></a>
## `load_network`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |

```c
NeuralNetwork * load_network ( const char * filename )
```

**Native result:** `NeuralNetwork *`.

**Форма вызова:**

```lm2
ml\afan_neural_network\load_network(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:58](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f698e816fb4822c1"></a>
## `save_network`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `network` | `NeuralNetwork *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |

```c
void save_network ( NeuralNetwork * network , const char * filename )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\afan_neural_network\save_network(network := input_network; filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [neural_network.h:57](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
