# micro_mlp:tinn — справка по методам

Закреплённая версия исходников: `pinned snapshot 2020-11-27`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `xttrain`

В сети Tinn с одним входом, одним скрытым и одним выходным нейроном обнулим веса и смещения. Вход содержит 0, цель равна 0,5. Нулевая скорость обучения сохраняет веса.

```lm2
FixedPrediction:
    ml\tinn\Tinn: network
    const: @float: inputValues
    const: @float: target
    return: float
    run:
        float: rate := 0.0
        return: ml\tinn\xttrain(network inputValues target rate)
```

Предсказание равно 0,5, поэтому ошибка равна нулю.

[`xttrain`](#method-capi_4fb2d4d5251fa733)

## Практические примеры

- [Два последовательных сигмоидных нейрона](#scenario-more_science_two_stage_sigmoid)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_dc5efa89fe030619"></a>
## `xtbuild`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nips` | `int` | Число входных признаков. † |
| `nhid` | `int` | Число нейронов единственного скрытого слоя. † |
| `nops` | `int` | Число выходных нейронов. † |

**Тип результата LMX:** `Tinn`.

```c
Tinn xtbuild ( int nips , int nhid , int nops )
```

**Нативный результат:** `Tinn`.

**Форма вызова [`xtbuild`](../ml.lm2#L7685):**

```lm2
ml\tinn\xtbuild(input_nips input_nhid input_nops)
```

**Реализация C:** [Tinn.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-112)

Источник: [Tinn.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:7678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7678)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:32 (tinn: xtbuild)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:7678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7678)


<a id="method-capi_d55539903135f7aa"></a>
## `xtfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `Tinn` | Значение сети Tinn с массивами весов/смещений, буферами скрытого/выходного слоёв и размерами слоёв. † |

```c
void xtfree ( Tinn )
```

**Нативный результат:** `void`.

**Форма вызова [`xtfree`](../ml.lm2#L7663):**

```lm2
ml\tinn\xtfree(input_arg1)
```

**Реализация C:** [Tinn.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-161)

Источник: [Tinn.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:7659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7659)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:38 (tinn: xtfree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:7659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7659)


<a id="method-capi_eca9a9b4dece9642"></a>
## `xtload`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `Tinn`.

```c
Tinn xtload ( const char * path )
```

**Нативный результат:** `Tinn`.

**Форма вызова [`xtload`](../ml.lm2#L7673):**

```lm2
ml\tinn\xtload(input_path)
```

**Реализация C:** [Tinn.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-143)

Источник: [Tinn.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:7668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7668)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:36 (tinn: xtload)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:7668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7668)


<a id="method-capi_443aee4db27f1894"></a>
## `xtpredict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `Tinn` | Значение сети Tinn с массивами весов/смещений, буферами скрытого/выходного слоёв и размерами слоёв. † |
| `in` | `const: @float` | Массив входных признаков одного примера. † |

**Тип результата LMX:** `@float`.

```c
float * xtpredict ( Tinn , const float * in )
```

**Нативный результат:** `float *`.

**Форма вызова [`xtpredict`](../ml.lm2#L7708):**

```lm2
ml\tinn\xtpredict(input_arg1 input_in)
```

**Реализация C:** [Tinn.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-97)

Источник: [Tinn.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-28) · [Адаптер LMX: ml.lm2:7701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7701)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:28 (tinn: xtpredict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-28) · [Адаптер LMX: ml.lm2:7701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7701)

<a id="scenario-more_science_two_stage_sigmoid"></a>
**Два последовательных сигмоидных нейрона**

У сети Tinn один вход, один скрытый нейрон и один выход. Зададим веса 0.5 и 2, смещения 0 и −1; каждый нейрон применяет сигмоиду 1/(1+exp(−x)).

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/ml.lm2"
include: "../bindings/math.lm2"

TwoStageSigmoid:
    return: int
    run:
        ml\tinn\Tinn: net := ml\xtbuild(1 1 1)
        Standard\assert(net\w != 0 && net\b != 0 && net\h != 0 && net\o != 0)
        net\w[0] := 0.5
        net\x[0] := 2
        net\b[0] := 0
        net\b[1] := -1
        [1]float: input := [2]
        const: @float: out := ml\xtpredict(net @input[0])
        double:
            hidden := 1 / (1 + math.exp(-1.0))
            expected := 1 / (1 + math.exp(-(2 * hidden - 1)))
        Standard\assert(math.fabs(net\h[0] - hidden) < 1e-6)
        Standard\assert(math.fabs(out[0] - expected) < 1e-6)
        ml\xtfree(net)
        Standard\puts("hidden = 0.731059; output = 0.613516")
        return: 0
```

Для входа 2 скрытый ответ равен приблизительно 0.731059, выход — 0.613516. Независимая формула проверяет оба значения с допуском 10⁻⁶.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_two_stage_sigmoid.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_two_stage_sigmoid.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_6e5e534ece637e10"></a>
## `xtprint`

Печатает array чисел с плавающей запятой. Полезно для печати прогнозов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @float` | Массив float, элементы которого печатаются. † |
| `size` | `const: int` | Число выводимых элементов float. † |

```c
void xtprint ( const float * arr , const int size )
```

**Нативный результат:** `void`.

**Форма вызова [`xtprint`](../ml.lm2#L7735):**

```lm2
ml\tinn\xtprint(input_arr input_size)
```

**Реализация C:** [Tinn.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-170)

Источник: [Tinn.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-169) · [Tinn.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:7728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7728)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:40 (tinn: xtprint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:7728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7728)


<a id="method-capi_9fbc28e9544b86e3"></a>
## `xtsave`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `Tinn` | Значение сети Tinn с массивами весов/смещений, буферами скрытого/выходного слоёв и размерами слоёв. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
void xtsave ( Tinn , const char * path )
```

**Нативный результат:** `void`.

**Форма вызова [`xtsave`](../ml.lm2#L7696):**

```lm2
ml\tinn\xtsave(input_arg1 input_path)
```

**Реализация C:** [Tinn.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-131)

Источник: [Tinn.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:7690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7690)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:34 (tinn: xtsave)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:7690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7690)


<a id="method-capi_4fb2d4d5251fa733"></a>
## `xttrain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `Tinn` | Значение сети Tinn с массивами весов/смещений, буферами скрытого/выходного слоёв и размерами слоёв. † |
| `in` | `const: @float` | Массив входных признаков одного примера. † |
| `tg` | `const: @float` | Массив целевых выходов для вычисления ошибки обучения. † |
| `rate` | `float` | Скорость обучения, масштабирующая обновление весов. † |

**Тип результата LMX:** `float`.

```c
float xttrain ( Tinn , const float * in , const float * tg , float rate )
```

**Нативный результат:** `float`.

**Форма вызова [`xttrain`](../ml.lm2#L7723):**

```lm2
ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
```

**Реализация C:** [Tinn.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-104)

Источник: [Tinn.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-30) · [Адаптер LMX: ml.lm2:7713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7713)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:30 (tinn: xttrain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-30) · [Адаптер LMX: ml.lm2:7713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7713)
