# genann:genann — справка по методам

Закреплённая версия исходников: `1.1.1`. Лицензия: Zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_44616543c9845426"></a>
## `genann_act_linear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | — |
| `a` | `double` | — |

**Тип результата LMX:** `double`.

```c
double genann_act_linear ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_linear`](../ml.lm2#L324):**

```lm2
ml\genann\genann_act_linear(input_ann input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:101](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d8e8e01ac4b3902"></a>
## `genann_act_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | — |
| `a` | `double` | — |

**Тип результата LMX:** `double`.

```c
double genann_act_relu ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_relu`](../ml.lm2#L330):**

```lm2
ml\genann\genann_act_relu(input_ann input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:103](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d937a0997541b3b"></a>
## `genann_act_sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | — |
| `a` | `double` | — |

**Тип результата LMX:** `double`.

```c
double genann_act_sigmoid ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_sigmoid`](../ml.lm2#L336):**

```lm2
ml\genann\genann_act_sigmoid(input_ann input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:98](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb1da0ca84abfe93"></a>
## `genann_act_sigmoid_cached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | — |
| `a` | `double` | — |

**Тип результата LMX:** `double`.

```c
double genann_act_sigmoid_cached ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_sigmoid_cached`](../ml.lm2#L342):**

```lm2
ml\genann\genann_act_sigmoid_cached(input_ann input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:99](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6160f40b0554ee01"></a>
## `genann_act_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | — |
| `a` | `double` | — |

**Тип результата LMX:** `double`.

```c
double genann_act_tanh ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_tanh`](../ml.lm2#L348):**

```lm2
ml\genann\genann_act_tanh(input_ann input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:102](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e22b8ec1b9ecb5b1"></a>
## `genann_act_threshold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | — |
| `a` | `double` | — |

**Тип результата LMX:** `double`.

```c
double genann_act_threshold ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_threshold`](../ml.lm2#L354):**

```lm2
ml\genann\genann_act_threshold(input_ann input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:100](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2abeb2ab6b304ac7"></a>
## `genann_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann_const` | — |

**Тип результата LMX:** `@genann`.

```c
genann * genann_copy ( genann const * ann )
```

Возвращает новую копию an.

**Нативный результат:** `genann *`.

**Форма вызова [`genann_copy`](../ml.lm2#L442):**

```lm2
ml\genann\genann_copy(input_ann)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:82](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L82) · [genann.h:83](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)


<a id="method-capi_beec36282fb8680b"></a>
## `genann_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann` | — |

```c
void genann_free ( genann * ann )
```

Освобождает memory, используемую ann.

**Нативный результат:** `void`.

**Форма вызова [`genann_free`](../ml.lm2#L425):**

```lm2
ml\genann\genann_free(input_ann)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:85](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L85) · [genann.h:86](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)


<a id="method-capi_43af6dcbdac5233e"></a>
## `genann_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inputs` | `int` | — |
| `hidden_layers` | `int` | — |
| `hidden` | `int` | — |
| `outputs` | `int` | — |

**Тип результата LMX:** `@genann`.

```c
genann * genann_init ( int inputs , int hidden_layers , int hidden , int outputs )
```

Создает и возвращает новую запись.

**Нативный результат:** `genann *`.

**Форма вызова [`genann_init`](../ml.lm2#L312):**

```lm2
ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:73](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L73) · [genann.h:74](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)


<a id="method-capi_8a2901250e3e59f5"></a>
## `genann_init_sigmoid_lookup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | — |

```c
void genann_init_sigmoid_lookup ( const genann * ann )
```

**Нативный результат:** `void`.

**Форма вызова [`genann_init_sigmoid_lookup`](../ml.lm2#L415):**

```lm2
ml\genann\genann_init_sigmoid_lookup(input_ann)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:97](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b9e20c496f495a8"></a>
## `genann_randomize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann` | — |

```c
void genann_randomize ( genann * ann )
```

Устанавливает веса случайным образом. Вызывается init.

**Нативный результат:** `void`.

**Форма вызова [`genann_randomize`](../ml.lm2#L431):**

```lm2
ml\genann\genann_randomize(input_ann)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:79](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L79) · [genann.h:80](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)


<a id="method-capi_1065de2c0e707572"></a>
## `genann_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@FILE` | — |

**Тип результата LMX:** `@genann`.

```c
genann * genann_read ( FILE * in )
```

Создает ANN из файла, сохраненного с помощью genann_write.

**Нативный результат:** `genann *`.

**Форма вызова [`genann_read`](../ml.lm2#L406):**

```lm2
ml\genann\genann_read(input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:76](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L76) · [genann.h:77](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)


<a id="method-capi_572c79736224574c"></a>
## `genann_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann_const` | — |
| `inputs` | `const_double_ptr` | — |

**Тип результата LMX:** `const_double_ptr`.

```c
double const * genann_run ( genann const * ann , double const * inputs )
```

Запускает алгоритм прямой связи для вычисления выходных данных ann.

**Нативный результат:** `double const *`.

**Форма вызова [`genann_run`](../ml.lm2#L367):**

```lm2
ml\genann\genann_run(input_ann input_inputs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:88](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L88) · [genann.h:89](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)


<a id="method-capi_eccad1895adfca02"></a>
## `genann_train`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann_const` | — |
| `inputs` | `const_double_ptr` | — |
| `desired_outputs` | `const_double_ptr` | — |
| `learning_rate` | `double` | — |

```c
void genann_train ( genann const * ann , double const * inputs , double const * desired_outputs , double learning_rate )
```

Выполняет одно резервное обновление.

**Нативный результат:** `void`.

**Форма вызова [`genann_train`](../ml.lm2#L383):**

```lm2
ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:91](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L91) · [genann.h:92](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)


<a id="method-capi_00abdf2bd40c96b0"></a>
## `genann_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann_const` | — |
| `out` | `@FILE` | — |

```c
void genann_write ( genann const * ann , FILE * out )
```

Спасает Анну.

**Нативный результат:** `void`.

**Форма вызова [`genann_write`](../ml.lm2#L395):**

```lm2
ml\genann\genann_write(input_ann input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [genann.h:94](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L94) · [genann.h:95](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)
