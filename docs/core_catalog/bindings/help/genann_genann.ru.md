# genann:genann — справка по методам

Закреплённая версия исходников: `1.1.1`. Лицензия: Zlib.

<a id="example"></a>
## Пример на LMX · `genann_act_linear`

Передадим значение 3,25 линейной функции активации нейрона. В `network` передадим действующую сеть Genann.

```lm2
LinearOutput:
    @ml\genann\const_genann: network
    return: double
    run:
        double: signal 3.25
        return: ml\genann\genann_act_linear(network signal)
```

Линейная функция сохраняет вход. На выходе останется 3,25 даже при значении выше единицы.

[`genann_act_linear`](#method-capi_44616543c9845426)

## Практические примеры

- [Независимая копия нейросети](#scenario-genann-independent-copy)
- [Один шаг обучения линейного нейрона](#scenario-genann-one-learning-step)

## Примеры вызовов

[`genann_free`](#worked-capi_beec36282fb8680b) · [`genann_read`](#worked-capi_1065de2c0e707572)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_44616543c9845426"></a>
## `genann_act_linear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `a` | `double` | Скалярное значение до активации для преобразования выбранной функцией. † |

**Тип результата LMX:** `double`.

```c
double genann_act_linear ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_linear`](../ml.lm2#L324):**

```lm2
ml\genann\genann_act_linear(input_ann input_a)
```

**Реализация C:** [genann.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-88)

Источник: [genann.h:101](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_linear](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)


<a id="method-capi_2d8e8e01ac4b3902"></a>
## `genann_act_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `a` | `double` | Скалярное значение до активации для преобразования выбранной функцией. † |

**Тип результата LMX:** `double`.

```c
double genann_act_relu ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_relu`](../ml.lm2#L330):**

```lm2
ml\genann\genann_act_relu(input_ann input_a)
```

**Реализация C:** [genann.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-100)

Источник: [genann.h:103](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: genann: genann_act_relu](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)


<a id="method-capi_4d937a0997541b3b"></a>
## `genann_act_sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `a` | `double` | Скалярное значение до активации для преобразования выбранной функцией. † |

**Тип результата LMX:** `double`.

```c
double genann_act_sigmoid ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_sigmoid`](../ml.lm2#L336):**

```lm2
ml\genann\genann_act_sigmoid(input_ann input_a)
```

**Реализация C:** [genann.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-58)

Источник: [genann.h:98](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_sigmoid](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)


<a id="method-capi_bb1da0ca84abfe93"></a>
## `genann_act_sigmoid_cached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `a` | `double` | Скалярное значение до активации для преобразования выбранной функцией. † |

**Тип результата LMX:** `double`.

```c
double genann_act_sigmoid_cached ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_sigmoid_cached`](../ml.lm2#L342):**

```lm2
ml\genann\genann_act_sigmoid_cached(input_ann input_a)
```

**Реализация C:** [genann.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-74)

Источник: [genann.h:99](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_sigmoid_cached](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)


<a id="method-capi_6160f40b0554ee01"></a>
## `genann_act_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `a` | `double` | Скалярное значение до активации для преобразования выбранной функцией. † |

**Тип результата LMX:** `double`.

```c
double genann_act_tanh ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_tanh`](../ml.lm2#L348):**

```lm2
ml\genann\genann_act_tanh(input_ann input_a)
```

**Реализация C:** [genann.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-96)

Источник: [genann.h:102](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_tanh](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)


<a id="method-capi_e22b8ec1b9ecb5b1"></a>
## `genann_act_threshold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `a` | `double` | Скалярное значение до активации для преобразования выбранной функцией. † |

**Тип результата LMX:** `double`.

```c
double genann_act_threshold ( const genann * ann , double a )
```

**Нативный результат:** `double`.

**Форма вызова [`genann_act_threshold`](../ml.lm2#L354):**

```lm2
ml\genann\genann_act_threshold(input_ann input_a)
```

**Реализация C:** [genann.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-92)

Источник: [genann.h:100](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_threshold](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)


<a id="method-capi_2abeb2ab6b304ac7"></a>
## `genann_copy`

Возвращает новую копию an.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann_const` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |

**Тип результата LMX:** `@genann`.

```c
genann * genann_copy ( genann const * ann )
```

**Нативный результат:** `genann *`.

**Форма вызова [`genann_copy`](../ml.lm2#L442):**

```lm2
ml\genann\genann_copy(input_ann)
```

**Реализация C:** [genann.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-181)

Источник: [genann.h:82](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L82) · [genann.h:83](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_copy](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)

<a id="scenario-genann-independent-copy"></a>
**Независимая копия нейросети**

Сеть без скрытых слоёв вычисляет y=2x+1: зададим линейную активацию, входной вес 2 и вес смещения −1, поскольку genann умножает его на −1. Скопируем сеть, а у копии заменим входной вес на 3. Проверим обе на x=3.

```lm3
include: "../bindings/ml.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/genann.lm2"

GenannIndependentCopy:
    return: int
    run:
        @ml\genann\genann: original ml\genann_init(1 0 0 1)
        Standard\assert(original != 0)
        GenannNative\useLinearOutput(original)
        original\weight[0] := -1.0
        original\weight[1] := 2.0
        @ml\genann\genann: copied ml\genann_copy(original)
        Standard\assert(copied != 0)
        Standard\assert(copied\weight != original\weight)
        copied\weight[1] := 3.0
        [1]double: input [3.0]
        const_double_ptr: originalResult ml\genann_run(original @input[0])
        double: first originalResult[0]
        const_double_ptr: copiedResult ml\genann_run(copied @input[0])
        double: second copiedResult[0]
        Standard\assert(first = 7.0)
        Standard\assert(second = 10.0)
        Standard\assert(original\weight[1] = 2.0)
        ml\genann_free(copied)
        ml\genann_free(original)
        Standard\puts("original = 7; independent copy = 10")
        return: 0
```

Исходная сеть возвращает 7, копия — 10. Изменение копии не затрагивает веса оригинала; обе сети освобождаются по отдельности.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_beec36282fb8680b"></a>
## `genann_free`

Освобождает memory, используемую ann.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |

```c
void genann_free ( genann * ann )
```

**Нативный результат:** `void`.

**Форма вызова [`genann_free`](../ml.lm2#L425):**

```lm2
ml\genann\genann_free(input_ann)
```

<a id="worked-capi_beec36282fb8680b"></a>
**Пример на LMX · `genann_free`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    ml\genann\genann_free(ann)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `genann_free`.

**Реализация C:** [genann.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-207)

Источник: [genann.h:85](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L85) · [genann.h:86](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_free](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)


<a id="method-capi_43af6dcbdac5233e"></a>
## `genann_init`

Создает и возвращает новую запись.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inputs` | `int` | Число входных признаков. † |
| `hidden_layers` | `int` | Число скрытых слоёв. † |
| `hidden` | `int` | Число нейронов каждого скрытого слоя. † |
| `outputs` | `int` | Число выходных нейронов. † |

**Тип результата LMX:** `@genann`.

```c
genann * genann_init ( int inputs , int hidden_layers , int hidden , int outputs )
```

**Нативный результат:** `genann *`.

**Форма вызова [`genann_init`](../ml.lm2#L312):**

```lm2
ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
```

**Реализация C:** [genann.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-104)

Источник: [genann.h:73](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L73) · [genann.h:74](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_init](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)


<a id="method-capi_8a2901250e3e59f5"></a>
## `genann_init_sigmoid_lookup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |

```c
void genann_init_sigmoid_lookup ( const genann * ann )
```

**Нативный результат:** `void`.

**Форма вызова [`genann_init_sigmoid_lookup`](../ml.lm2#L415):**

```lm2
ml\genann\genann_init_sigmoid_lookup(input_ann)
```

**Реализация C:** [genann.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-64)

Источник: [genann.h:97](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_init_sigmoid_lookup](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)


<a id="method-capi_2b9e20c496f495a8"></a>
## `genann_randomize`

Устанавливает веса случайным образом. Вызывается init.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |

```c
void genann_randomize ( genann * ann )
```

**Нативный результат:** `void`.

**Форма вызова [`genann_randomize`](../ml.lm2#L431):**

```lm2
ml\genann\genann_randomize(input_ann)
```

**Реализация C:** [genann.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-197)

Источник: [genann.h:79](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L79) · [genann.h:80](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_randomize](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)


<a id="method-capi_1065de2c0e707572"></a>
## `genann_read`

Создает ANN из файла, сохраненного с помощью genann_write.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `@genann`.

```c
genann * genann_read ( FILE * in )
```

**Нативный результат:** `genann *`.

**Форма вызова [`genann_read`](../ml.lm2#L406):**

```lm2
ml\genann\genann_read(input_in)
```

<a id="worked-capi_1065de2c0e707572"></a>
**Пример на LMX · `genann_read`**

Сохраним адрес, возвращённый `genann_read`, и проверим его перед обращением к данным.

```lm2
@ml\genann\genann: address ml\genann\genann_read(in)
int: hasAddress address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [genann.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-151)

Источник: [genann.h:76](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L76) · [genann.h:77](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_read](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)


<a id="method-capi_572c79736224574c"></a>
## `genann_run`

Запускает алгоритм прямой связи для вычисления выходных данных ann.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann_const` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `inputs` | `const_double_ptr` | Вектор входных признаков для одного вычисления сети или шага обучения. † |

**Тип результата LMX:** `const_double_ptr`.

```c
double const * genann_run ( genann const * ann , double const * inputs )
```

**Нативный результат:** `double const *`.

**Форма вызова [`genann_run`](../ml.lm2#L367):**

```lm2
ml\genann\genann_run(input_ann input_inputs)
```

**Реализация C:** [genann.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-213)

Источник: [genann.h:88](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L88) · [genann.h:89](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_run](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)


<a id="method-capi_eccad1895adfca02"></a>
## `genann_train`

Выполняет одно резервное обновление.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann_const` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `inputs` | `const_double_ptr` | Вектор входных признаков для одного вычисления сети или шага обучения. † |
| `desired_outputs` | `const_double_ptr` | Требуемое значение каждого выходного нейрона. † |
| `learning_rate` | `double` | Размер шага, масштабирующий обновление весов при обратном распространении. † |

```c
void genann_train ( genann const * ann , double const * inputs , double const * desired_outputs , double learning_rate )
```

**Нативный результат:** `void`.

**Форма вызова [`genann_train`](../ml.lm2#L383):**

```lm2
ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
```

**Реализация C:** [genann.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-291)

Источник: [genann.h:91](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L91) · [genann.h:92](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_train](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)

<a id="scenario-genann-one-learning-step"></a>
**Один шаг обучения линейного нейрона**

Создадим нейрон с одним входом и одним выходом, без скрытых слоёв. Линейная активация возвращает взвешенную сумму без дополнительного преобразования. Начнём с нулевых весов и обучим его на паре x=2, y=4 с шагом 0,1.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/ml.lm2"
include: "../bindings/math.lm2"
include: "../bindings/extensions/genann.lm2"

GenannOneLearningStep:
    return: int
    run:
        @ml\genann\genann: network ml\genann_init(1 0 0 1)
        Standard\assert(network != 0)
        GenannNative\useLinearOutput(network)
        network\weight[0] := 0.0
        network\weight[1] := 0.0
        [1]double: input [2.0]
        [1]double: desired [4.0]
        const_double_ptr: prediction ml\genann_run(network @input[0])
        double: before prediction[0]
        ml\genann_train(network @input[0] @desired[0] 0.1)
        prediction := ml\genann_run(network @input[0])
        double: after prediction[0]
        Standard\assert(before = 0.0)
        Standard\assert(math\fabs(after - 2.0) < 1e-12)
        Standard\assert(math\fabs(desired[0] - after) < math\fabs(desired[0] - before))
        ml\genann_free(network)
        Standard\puts("prediction: 0 -> 2; absolute error: 4 -> 2")
        return: 0
```

До обучения ответ равен 0, после одного шага — 2: абсолютная ошибка уменьшается с 4 до 2. Веса заданы явно, поэтому результат не зависит от случайной инициализации; после проверки сеть освобождается.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_00abdf2bd40c96b0"></a>
## `genann_write`

Спасает Анну.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@genann_const` | Нейросеть прямого распространения с размерами слоёв, весами и состоянием активаций. † |
| `out` | `@FILE` | Файловый поток C, используемый операцией. † |

```c
void genann_write ( genann const * ann , FILE * out )
```

**Нативный результат:** `void`.

**Форма вызова [`genann_write`](../ml.lm2#L395):**

```lm2
ml\genann\genann_write(input_ann input_out)
```

**Реализация C:** [genann.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-408)

Источник: [genann.h:94](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L94) · [genann.h:95](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_write](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)
