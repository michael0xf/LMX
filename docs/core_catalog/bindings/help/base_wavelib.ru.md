# base:wavelib — справка по методам

Закреплённая версия исходников: `snapshot 2025-12-12`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `getCWTScaleLength`

Для восьми отсчётов сигнала оценим размер сетки непрерывного вейвлет-преобразования. Каждый масштаб описывает сигнал с одной степенью детализации.

```lm2
ScalePositions:
    return: int
    run:
        int: samples := 8, scales := math.transform\wavelib\getCWTScaleLength(samples)
        return: scales * samples
```

Библиотека предлагает 4 масштаба. По 8 позиций на масштаб дают 32 позиции в сетке.

[`getCWTScaleLength`](#method-capi_083f8084ae837c48)

## Практические примеры

- [Разложение Хаара и восстановление](#scenario-more_science_haar_reconstruction)

## Примеры вызовов

[`cwt_free`](#worked-capi_bc0457d07f3f13ac) · [`getDWPTNodelength`](#worked-capi_4a1f3d25be4691a1)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_211e472aa0d2e50a"></a>
## `conv_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина первой входной последовательности свёртки. † |
| `L` | `int` | Длина второй входной последовательности свёртки. † |

**Тип результата LMX:** `conv_object`.

```c
conv_object conv_init ( int N , int L )
```

**Нативный результат:** `conv_object`.

**Форма вызова [`conv_init`](../math.lm2#L41167):**

```lm2
math.transform\wavelib\conv_init(input_N input_L)
```

**Реализация C:** [conv.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fconv.c&lang=ru#line-55)

Источник: [wavelib.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:41161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41161)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:74 (wavelib: conv_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:41161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41161)


<a id="method-capi_d675fb6f8a0a8996"></a>
## `cwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |
| `inp` | `const: @double` | Входные отсчёты сигнала для разложения. † |

```c
void cwt ( cwt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`cwt`](../math.lm2#L41220):**

```lm2
math.transform\wavelib\cwt(input_wt input_inp)
```

**Реализация C:** [wavelib.c:1569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1569)

Источник: [wavelib.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:41213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41213)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:265 (wavelib: cwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:41213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41213)


<a id="method-capi_bc0457d07f3f13ac"></a>
## `cwt_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |

```c
void cwt_free ( cwt_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`cwt_free`](../math.lm2#L41102):**

```lm2
math.transform\wavelib\cwt_free(input_object)
```

<a id="worked-capi_bc0457d07f3f13ac"></a>
**Пример на LMX · `cwt_free`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    math.transform\wavelib\cwt_free(object)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `cwt_free`.

**Реализация C:** [wavelib.c:4280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4280)

Источник: [wavelib.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:41097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41097)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:307 (wavelib: cwt_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:41097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41097)


<a id="method-capi_de5b76bbc2a5a5df"></a>
## `cwt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `const: @char` | Имя материнского непрерывного вейвлета, например Morlet, Paul или производной Гаусса. † |
| `param` | `double` | Параметр формы/порядка материнского вейвлета; ноль выбирает значение по умолчанию для семейства. † |
| `siglength` | `int` | Число отсчётов исходного сигнала. † |
| `dt` | `double` | Временной интервал между соседними входными отсчётами, задающий единицы масштабов. † |
| `J` | `int` | Число масштабов непрерывного вейвлета; предоставленный вектор должен соответствовать созданному преобразованию. † |

**Тип результата LMX:** `cwt_object`.

```c
cwt_object cwt_init ( const char * wave , double param , int siglength , double dt , int J )
```

**Нативный результат:** `cwt_object`.

**Форма вызова [`cwt_init`](../math.lm2#L41208):**

```lm2
math.transform\wavelib\cwt_init(input_wave input_param input_siglength input_dt input_J)
```

**Реализация C:** [wavelib.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-274)

Источник: [wavelib.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:41194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41194)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:169 (wavelib: cwt_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:41194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41194)


<a id="method-capi_a89e9ec527fed634"></a>
## `cwt_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |

```c
void cwt_summary ( cwt_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`cwt_summary`](../math.lm2#L41111):**

```lm2
math.transform\wavelib\cwt_summary(input_wt)
```

**Реализация C:** [wavelib.c:4199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4199)

Источник: [wavelib.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:41106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41106)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:295 (wavelib: cwt_summary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:41106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41106)


<a id="method-capi_d610d69a996555e0"></a>
## `denoise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `signal` | `@double` | Входные отсчёты зашумлённого сигнала. † |
| `denoised` | `@double` | Буфер сигнала, восстановленного после пороговой обработки коэффициентов. † |

```c
void denoise ( denoise_object obj , double * signal , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `denoise`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-37) · [Описание LMX: base_wavelib.lmx:51](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-51)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_9642732f986c3705"></a>
## `denoise_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |

```c
void denoise_free ( denoise_object object )
```

**Нативный результат:** `void`.

**Форма вызова `denoise_free`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-47) · [Описание LMX: base_wavelib.lmx:52](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-52)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_db1209f59b05c66c"></a>
## `denoise_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `int` | Число отсчётов сигналов, обрабатываемых этим подавителем шума. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `wname` | `const: @char` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |

**Тип результата LMX:** `denoise_object`.

```c
denoise_object denoise_init ( int length , int J , const char * wname )
```

**Нативный результат:** `denoise_object`.

**Форма вызова `denoise_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-15) · [Описание LMX: base_wavelib.lmx:53](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-53)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_f6555ebbfb3adab5"></a>
## `dispWT2Coeffs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `@double` | Матрица коэффициентов в построчном порядке для вывода. † |
| `row` | `int` | Число строк матрицы. † |
| `col` | `int` | Число столбцов матрицы. † |

```c
void dispWT2Coeffs ( double * A , int row , int col )
```

**Нативный результат:** `void`.

**Форма вызова [`dispWT2Coeffs`](../math.lm2#L41290):**

```lm2
math.transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
```

**Реализация C:** [wavelib.c:4047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4047)

Источник: [wavelib.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:41283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41283)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:285 (wavelib: dispWT2Coeffs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:41283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41283)


<a id="method-capi_43f032a6b968a7fa"></a>
## `dwpt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `inp` | `const: @double` | Входные отсчёты сигнала для разложения. † |

```c
void dwpt ( wpt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`dwpt`](../math.lm2#L41389):**

```lm2
math.transform\wavelib\dwpt(input_wt input_inp)
```

**Реализация C:** [wavelib.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1150)

Источник: [wavelib.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:41382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41382)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:223 (wavelib: dwpt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:41382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41382)


<a id="method-capi_895eada2929b4390"></a>
## `dwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `inp` | `const: @double` | Входные отсчёты сигнала для разложения. † |

```c
void dwt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`dwt`](../math.lm2#L41558):**

```lm2
math.transform\wavelib\dwt(input_wt input_inp)
```

**Реализация C:** [wavelib.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-728)

Источник: [wavelib.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:41551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41551)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:215 (wavelib: dwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:41551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41551)

<a id="scenario-more_science_haar_reconstruction"></a>
**Разложение Хаара и восстановление**

Разложим восемь отсчётов [1,…,8] на один уровень вейвлетом Хаара. Коэффициенты разделяют локальные средние и изменения соседних отсчётов.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

HaarReconstruction:
    return: int
    run:
        [8]double:
            input := [1, 2, 3, 4, 5, 6, 7, 8]
            output
        math.transform\wavelib\wave_object: wave := math.transform\wave_init("haar")
        Standard\assert(wave != 0)
        math.transform\wavelib\wt_object: transform := math.transform\wt_init(wave "dwt" 8 1)
        Standard\assert(transform != 0)
        math.transform\dwt(transform @input[0])
        math.transform\idwt(transform @output[0])
        int: i := 0
        while: i < 8
            Standard\assert(math.fabs(output[i] - input[i]) < 1e-12)
            i := i + 1
        math.transform\wt_free(transform)
        math.transform\wave_free(wave)
        Standard\puts("Haar reconstruction = [1, 2, 3, 4, 5, 6, 7, 8]")
        return: 0
```

Обратное преобразование восстанавливает все восемь чисел с абсолютной ошибкой меньше 10⁻¹². После проверки освободим объект преобразования, затем вейвлет.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_haar_reconstruction.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_haar_reconstruction.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_91055192f2ec3460"></a>
## `dwt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `inp` | `@double` | Входная матрица отсчётов сигнала или изображения в построчном порядке. † |

**Тип результата LMX:** `@double`.

```c
double * dwt2 ( wt2_object wt , double * inp )
```

**Нативный результат:** `double *`.

**Форма вызова [`dwt2`](../math.lm2#L41456):**

```lm2
math.transform\wavelib\dwt2(input_wt input_inp)
```

**Реализация C:** [wavelib.c:3362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3362)

Источник: [wavelib.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-271) · [Адаптер LMX: math.lm2:41448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41448)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:271 (wavelib: dwt2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-271) · [Адаптер LMX: math.lm2:41448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41448)


<a id="method-capi_f17cead4809255ae"></a>
## `fft_init`

hsfft.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Число отсчётов планируемого преобразования Фурье. † |
| `sgn` | `int` | Выбор знака фазы прямого либо обратного преобразования Фурье. † |

**Тип результата LMX:** `fft_object`.

```c
fft_object fft_init ( int N , int sgn )
```

**Нативный результат:** `fft_object`.

**Форма вызова [`fft_init`](../math.lm2#L41178):**

```lm2
math.transform\wavelib\fft_init(input_N input_sgn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создано: апрель 14, 2013
Автор: Рафат Хусейн

</details>

**Реализация C:** [hsfft.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=ru#line-11)

Источник: [hsfft.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=ru#line-1) · [wavelib.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:41171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41171)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:52 (wavelib: fft_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:41171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41171)


<a id="method-capi_f9816f5992956126"></a>
## `fft_real_init`

реальный.с

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Число отсчётов планируемого преобразования Фурье. † |
| `sgn` | `int` | Выбор знака фазы прямого либо обратного преобразования Фурье. † |

**Тип результата LMX:** `fft_real_object`.

```c
fft_real_object fft_real_init ( int N , int sgn )
```

**Нативный результат:** `fft_real_object`.

**Форма вызова [`fft_real_init`](../math.lm2#L41189):**

```lm2
math.transform\wavelib\fft_real_init(input_N input_sgn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создано: апрель 20, 2013
Автор: Рафат Хусейн

</details>

**Реализация C:** [real.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=ru#line-10)

Источник: [real.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=ru#line-1) · [wavelib.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:41182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41182)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:65 (wavelib: fft_real_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:41182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41182)


<a id="method-capi_083f8084ae837c48"></a>
## `getCWTScaleLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Число входных отсчётов сигнала. † |

**Тип результата LMX:** `int`.

```c
int getCWTScaleLength ( int N )
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
math.transform\wavelib\getCWTScaleLength(8)
```

Ожидаемый результат — `4`.

**Форма вызова [`getCWTScaleLength`](../math.lm2#L41157):**

```lm2
math.transform\wavelib\getCWTScaleLength(input_N)
```

**Реализация C:** [wavelib.c:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1506)

Источник: [wavelib.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:41152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:269 (wavelib: getCWTScaleLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:41152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41152)


<a id="method-capi_e570752fc1ab069e"></a>
## `getDWPTCoeffs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `X` | `int` | Уровень разложения, выбирающий ряд иерархии пакетов или дерева. † |
| `Y` | `int` | Индекс узла на уровне разложения X, начиная с нуля. † |
| `coeffs` | `@double` | Буфер коэффициентов выбранного узла дерева. † |
| `N` | `int` | Число коэффициентов, копируемых из выбранного узла. † |

```c
void getDWPTCoeffs ( wpt_object wt , int X , int Y , double * coeffs , int N )
```

**Нативный результат:** `void`.

**Форма вызова [`getDWPTCoeffs`](../math.lm2#L41419):**

```lm2
math.transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
```

**Реализация C:** [wavelib.c:1455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1455)

Источник: [wavelib.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-257) · [Адаптер LMX: math.lm2:41407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41407)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:257 (wavelib: getDWPTCoeffs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-257) · [Адаптер LMX: math.lm2:41407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41407)


<a id="method-capi_4a1f3d25be4691a1"></a>
## `getDWPTNodelength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `X` | `int` | Уровень разложения, выбирающий ряд иерархии пакетов или дерева. † |

**Тип результата LMX:** `int`.

```c
int getDWPTNodelength ( wpt_object wt , int X )
```

**Нативный результат:** `int`.

**Форма вызова [`getDWPTNodelength`](../math.lm2#L41402):**

```lm2
math.transform\wavelib\getDWPTNodelength(input_wt input_X)
```

<a id="worked-capi_4a1f3d25be4691a1"></a>
**Пример на LMX · `getDWPTNodelength`**

Сравним результат `getDWPTNodelength` с порогом 16, включая саму границу.

```lm2
int:
    measured := math.transform\wavelib\getDWPTNodelength(wt X)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [wavelib.c:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1400)

Источник: [wavelib.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:41394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41394)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:255 (wavelib: getDWPTNodelength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:41394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41394)


<a id="method-capi_0c1d0e18a62c03e8"></a>
## `getDWTRecCoeff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coeff` | `@double` | Коэффициенты аппроксимации или деталей выбранного уровня восстановления. † |
| `length` | `@int` | Вектор длин коэффициентов по уровням вейвлет-разложения. † |
| `ctype` | `const: @char` | Вид коэффициентов: appx для аппроксимации либо det для восстановления деталей. † |
| `ext` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |
| `level` | `int` | Уровень разложения для восстановления или доступа к коэффициентам. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `lpr` | `@double` | Коэффициенты низкочастотного фильтра восстановления. † |
| `hpr` | `@double` | Коэффициенты высокочастотного фильтра восстановления. † |
| `lf` | `int` | Число коэффициентов фильтров восстановления. † |
| `siglength` | `int` | Число отсчётов исходного сигнала. † |
| `reccoeff` | `@double` | Буфер восстановленной компоненты сигнала. † |

```c
void getDWTRecCoeff ( double * coeff , int * length , const char * ctype , const char * ext , int level , int J , double * lpr , double * hpr , int lf , int siglength , double * reccoeff )
```

**Нативный результат:** `void`.

**Форма вызова `getDWTRecCoeff`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-49) · [Описание LMX: base_wavelib.lmx:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-63)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_868cb5a788edd286"></a>
## `getDWTmra`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `wavecoeffs` | `@double` | Аргумент совместимости, не используемый сохранённой реализацией; восстановление читает коэффициенты из wt->output. † |

**Тип результата LMX:** `@double`.

```c
double * getDWTmra ( wt_object wt , double * wavecoeffs )
```

**Нативный результат:** `double *`.

**Форма вызова [`getDWTmra`](../math.lm2#L41615):**

```lm2
math.transform\wavelib\getDWTmra(input_wt input_wavecoeffs)
```

**Реализация C:** [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986)

Источник: [wavelib.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:41606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41606) · [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986) · [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2468) · [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2943)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:219 (wavelib: getDWTmra)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:41606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41606)


<a id="method-capi_4e368fa64c89e437"></a>
## `getMODWTmra`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `wavecoeffs` | `@double` | Аргумент совместимости, не используемый сохранённой реализацией; восстановление читает коэффициенты из wt->output. † |

**Тип результата LMX:** `@double`.

```c
double * getMODWTmra ( wt_object wt , double * wavecoeffs )
```

**Нативный результат:** `double *`.

**Форма вызова [`getMODWTmra`](../math.lm2#L41623):**

```lm2
math.transform\wavelib\getMODWTmra(input_wt input_wavecoeffs)
```

**Реализация C:** [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2943)

Источник: [wavelib.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-237) · [Адаптер LMX: math.lm2:41606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41606) · [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986) · [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2468) · [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2943)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:237 (wavelib: getMODWTmra)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-237) · [Адаптер LMX: math.lm2:41606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41606)


<a id="method-capi_b2f5e120252935c9"></a>
## `getSWTmra`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `wavecoeffs` | `@double` | Аргумент совместимости, не используемый сохранённой реализацией; восстановление читает коэффициенты из wt->output. † |

**Тип результата LMX:** `@double`.

```c
double * getSWTmra ( wt_object wt , double * wavecoeffs )
```

**Нативный результат:** `double *`.

**Форма вызова [`getSWTmra`](../math.lm2#L41631):**

```lm2
math.transform\wavelib\getSWTmra(input_wt input_wavecoeffs)
```

**Реализация C:** [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2468)

Источник: [wavelib.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:41606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41606) · [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986) · [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2468) · [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2943)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:231 (wavelib: getSWTmra)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:41606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41606)


<a id="method-capi_7decb97f79f1ddb0"></a>
## `getWT2Coeffs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `wcoeffs` | `@double` | Полное хранилище коэффициентов двумерного преобразования. † |
| `level` | `int` | Уровень разложения для восстановления или доступа к коэффициентам. † |
| `type` | `@char` | Выбор поддиапазона A, H, V или D для аппроксимации либо направленных деталей. † |
| `rows` | `@int` | Принимает число строк выбранного поддиапазона. † |
| `cols` | `@int` | Принимает число столбцов выбранного поддиапазона. † |

**Тип результата LMX:** `@double`.

```c
double * getWT2Coeffs ( wt2_object wt , double * wcoeffs , int level , char * type , int * rows , int * cols )
```

**Нативный результат:** `double *`.

**Форма вызова [`getWT2Coeffs`](../math.lm2#L41490):**

```lm2
math.transform\wavelib\getWT2Coeffs(input_wt input_wcoeffs input_level input_type input_rows input_cols)
```

**Реализация C:** [wavelib.c:4001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4001)

Источник: [wavelib.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:41475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41475)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:283 (wavelib: getWT2Coeffs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:41475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41475)


<a id="method-capi_60ebd134b37cc450"></a>
## `getWTREECoeffs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Состояние вейвлет-дерева с длинами узлов по уровням и полным деревом коэффициентов разложения. † |
| `X` | `int` | Уровень разложения, выбирающий ряд иерархии пакетов или дерева. † |
| `Y` | `int` | Индекс узла на уровне разложения X, начиная с нуля. † |
| `coeffs` | `@double` | Буфер коэффициентов выбранного узла дерева. † |
| `N` | `int` | Число коэффициентов, копируемых из выбранного узла. † |

```c
void getWTREECoeffs ( wtree_object wt , int X , int Y , double * coeffs , int N )
```

**Нативный результат:** `void`.

**Форма вызова [`getWTREECoeffs`](../math.lm2#L41685):**

```lm2
math.transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
```

**Реализация C:** [wavelib.c:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1416)

Источник: [wavelib.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:41673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41673)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:253 (wavelib: getWTREECoeffs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:41673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41673)


<a id="method-capi_beeaeb65e382cfa3"></a>
## `getWTREENodelength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Состояние вейвлет-дерева с длинами узлов по уровням и полным деревом коэффициентов разложения. † |
| `X` | `int` | Уровень разложения, выбирающий ряд иерархии пакетов или дерева. † |

**Тип результата LMX:** `int`.

```c
int getWTREENodelength ( wtree_object wt , int X )
```

**Нативный результат:** `int`.

**Форма вызова [`getWTREENodelength`](../math.lm2#L41668):**

```lm2
math.transform\wavelib\getWTREENodelength(input_wt input_X)
```

**Реализация C:** [wavelib.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1384)

Источник: [wavelib.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-251) · [Адаптер LMX: math.lm2:41660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41660)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:251 (wavelib: getWTREENodelength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-251) · [Адаптер LMX: math.lm2:41660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41660)


<a id="method-capi_d6cd8b2ded2a6820"></a>
## `icwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |
| `cwtop` | `@double` | Буфер восстановленного сигнала во временной области. † |

```c
void icwt ( cwt_object wt , double * cwtop )
```

**Нативный результат:** `void`.

**Форма вызова [`icwt`](../math.lm2#L41278):**

```lm2
math.transform\wavelib\icwt(input_wt input_cwtop)
```

**Реализация C:** [wavelib.c:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1601)

Источник: [wavelib.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:41271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41271)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:267 (wavelib: icwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:41271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41271)


<a id="method-capi_9db07e5a0b125fec"></a>
## `idwpt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `dwtop` | `@double` | Буфер восстановленного сигнала во временной области. † |

```c
void idwpt ( wpt_object wt , double * dwtop )
```

**Нативный результат:** `void`.

**Форма вызова [`idwpt`](../math.lm2#L41431):**

```lm2
math.transform\wavelib\idwpt(input_wt input_dwtop)
```

**Реализация C:** [wavelib.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1894)

Источник: [wavelib.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-225) · [Адаптер LMX: math.lm2:41424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41424)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:225 (wavelib: idwpt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-225) · [Адаптер LMX: math.lm2:41424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41424)


<a id="method-capi_5279029d14eeb6b2"></a>
## `idwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `dwtop` | `@double` | Буфер восстановленного сигнала во временной области. † |

```c
void idwt ( wt_object wt , double * dwtop )
```

**Нативный результат:** `void`.

**Форма вызова [`idwt`](../math.lm2#L41584):**

```lm2
math.transform\wavelib\idwt(input_wt input_dwtop)
```

**Реализация C:** [wavelib.c:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1677)

Источник: [wavelib.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:41577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41577)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:217 (wavelib: idwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:41577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41577)


<a id="method-capi_f4b9fc531a026ab8"></a>
## `idwt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `wavecoeff` | `@double` | Коэффициенты вейвлет-поддиапазонов для восстановления согласно размещению преобразования. † |
| `oup` | `@double` | Буфер восстановленной матрицы в построчном порядке. † |

```c
void idwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Нативный результат:** `void`.

**Форма вызова [`idwt2`](../math.lm2#L41503):**

```lm2
math.transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
```

**Реализация C:** [wavelib.c:3509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3509)

Источник: [wavelib.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:41495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41495)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:273 (wavelib: idwt2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:41495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41495)


<a id="method-capi_a8e56604ba74221f"></a>
## `imodwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `dwtop` | `@double` | Буфер восстановленного сигнала во временной области. † |

```c
void imodwt ( wt_object wt , double * dwtop )
```

**Нативный результат:** `void`.

**Форма вызова [`imodwt`](../math.lm2#L41591):**

```lm2
math.transform\wavelib\imodwt(input_wt input_dwtop)
```

**Реализация C:** [wavelib.c:3250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3250)

Источник: [wavelib.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:41577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41577)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:235 (wavelib: imodwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:41577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41577)


<a id="method-capi_eb8b5adcab67359f"></a>
## `imodwt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `wavecoeff` | `@double` | Коэффициенты вейвлет-поддиапазонов для восстановления согласно размещению преобразования. † |
| `oup` | `@double` | Буфер восстановленной матрицы в построчном порядке. † |

```c
void imodwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Нативный результат:** `void`.

**Форма вызова [`imodwt2`](../math.lm2#L41511):**

```lm2
math.transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
```

**Реализация C:** [wavelib.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3940)

Источник: [wavelib.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:41495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41495)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:281 (wavelib: imodwt2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:41495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41495)


<a id="method-capi_d5e7efd9b40849da"></a>
## `iswt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `swtop` | `@double` | Буфер восстановленного сигнала во временной области. † |

```c
void iswt ( wt_object wt , double * swtop )
```

**Нативный результат:** `void`.

**Форма вызова [`iswt`](../math.lm2#L41602):**

```lm2
math.transform\wavelib\iswt(input_wt input_swtop)
```

**Реализация C:** [wavelib.c:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2490)

Источник: [wavelib.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:41595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41595)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:229 (wavelib: iswt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:41595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41595)


<a id="method-capi_5f9fa70e79c28176"></a>
## `iswt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `wavecoeffs` | `@double` | Коэффициенты вейвлет-поддиапазонов для восстановления согласно размещению преобразования. † |
| `oup` | `@double` | Буфер восстановленной матрицы в построчном порядке. † |

```c
void iswt2 ( wt2_object wt , double * wavecoeffs , double * oup )
```

**Нативный результат:** `void`.

**Форма вызова [`iswt2`](../math.lm2#L41523):**

```lm2
math.transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
```

**Реализация C:** [wavelib.c:3764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3764)

Источник: [wavelib.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:41515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41515)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:277 (wavelib: iswt2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:41515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41515)


<a id="method-capi_953e0b2b1aed8f89"></a>
## `mad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@double` | Значения выборки для оценки медианного абсолютного отклонения. † |
| `N` | `int` | Число входных отсчётов сигнала. † |

**Тип результата LMX:** `double`.

```c
double mad ( double * x , int N )
```

**Нативный результат:** `double`.

**Форма вызова `mad`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-52) · [Описание LMX: base_wavelib.lmx:78](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-78)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4cbfdb077a9212a6"></a>
## `modwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `inp` | `const: @double` | Входные отсчёты сигнала для разложения. † |

```c
void modwt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`modwt`](../math.lm2#L41565):**

```lm2
math.transform\wavelib\modwt(input_wt input_inp)
```

**Реализация C:** [wavelib.c:2852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2852)

Источник: [wavelib.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:41551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41551)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:233 (wavelib: modwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:41551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41551)


<a id="method-capi_93500a763908665b"></a>
## `modwt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `inp` | `@double` | Входная матрица отсчётов сигнала или изображения в построчном порядке. † |

**Тип результата LMX:** `@double`.

```c
double * modwt2 ( wt2_object wt , double * inp )
```

**Нативный результат:** `double *`.

**Форма вызова [`modwt2`](../math.lm2#L41463):**

```lm2
math.transform\wavelib\modwt2(input_wt input_inp)
```

**Реализация C:** [wavelib.c:3852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3852)

Источник: [wavelib.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-279) · [Адаптер LMX: math.lm2:41448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41448)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:279 (wavelib: modwt2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-279) · [Адаптер LMX: math.lm2:41448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41448)


<a id="method-capi_b0e045fa22c4dbad"></a>
## `modwtshrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | Входные отсчёты зашумлённого сигнала. † |
| `N` | `int` | Число входных отсчётов сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `wname` | `const: @char` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |
| `cmethod` | `const: @char` | Выбор реализации свёртки: прямая либо FFT. † |
| `ext` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |
| `thresh` | `const: @char` | Мягкое либо жёсткое пороговое правило для коэффициентов вейвлета. † |
| `denoised` | `@double` | Буфер сигнала, восстановленного после пороговой обработки коэффициентов. † |

```c
void modwtshrink ( double * signal , int N , int J , const char * wname , const char * cmethod , const char * ext , const char * thresh , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `modwtshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-35) · [Описание LMX: base_wavelib.lmx:81](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-81)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_6480121d76a261bc"></a>
## `setCWTPadding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |
| `pad` | `int` | Включает или отключает дополнение сигнала при непрерывном вейвлет-преобразовании. † |

```c
void setCWTPadding ( cwt_object wt , int pad )
```

**Нативный результат:** `void`.

**Форма вызова [`setCWTPadding`](../math.lm2#L41266):**

```lm2
math.transform\wavelib\setCWTPadding(input_wt input_pad)
```

**Реализация C:** [wavelib.c:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1560)

Источник: [wavelib.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:41259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41259)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:263 (wavelib: setCWTPadding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:41259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41259)


<a id="method-capi_2b8053aa691877ca"></a>
## `setCWTScaleVector`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |
| `scale` | `const: @double` | Явный список масштабов непрерывного вейвлета. † |
| `J` | `int` | Число масштабов непрерывного вейвлета; предоставленный вектор должен соответствовать созданному преобразованию. † |
| `s0` | `double` | Начальный/наименьший масштаб сетки масштабов. † |
| `dj` | `double` | Параметр шага линейной или степенной сетки масштабов. † |

```c
void setCWTScaleVector ( cwt_object wt , const double * scale , int J , double s0 , double dj )
```

**Нативный результат:** `void`.

**Форма вызова [`setCWTScaleVector`](../math.lm2#L41237):**

```lm2
math.transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
```

**Реализация C:** [wavelib.c:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1544)

Источник: [wavelib.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:41225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41225)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:261 (wavelib: setCWTScaleVector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:41225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41225)


<a id="method-capi_4fc875d5f0ca72b6"></a>
## `setCWTScales`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |
| `s0` | `double` | Начальный/наименьший масштаб сетки масштабов. † |
| `dj` | `double` | Параметр шага линейной или степенной сетки масштабов. † |
| `type` | `const: @char` | Выбор линейной либо степенной сетки масштабов. † |
| `power` | `int` | Основание степени для степенной сетки масштабов. † |

```c
void setCWTScales ( cwt_object wt , double s0 , double dj , const char * type , int power )
```

**Нативный результат:** `void`.

**Форма вызова [`setCWTScales`](../math.lm2#L41254):**

```lm2
math.transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
```

**Реализация C:** [wavelib.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1518)

Источник: [wavelib.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-259) · [Адаптер LMX: math.lm2:41242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41242)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:259 (wavelib: setCWTScales)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-259) · [Адаптер LMX: math.lm2:41242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41242)


<a id="method-capi_a065b04b72bbe16a"></a>
## `setDWPTEntropy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `entropy` | `const: @char` | Выбор критерия лучшего базиса: энтропия Shannon, порог, норма или логарифмическая энергия. † |
| `eparam` | `double` | Порог либо параметр нормы выбранного критерия пакетов; не используется у критериев без параметра. † |

```c
void setDWPTEntropy ( wpt_object wt , const char * entropy , double eparam )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWPTEntropy`](../math.lm2#L41377):**

```lm2
math.transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
```

**Реализация C:** [wavelib.c:3328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3328)

Источник: [wavelib.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:41367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41367)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:247 (wavelib: setDWPTEntropy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:41367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41367)


<a id="method-capi_4c62ac78d2aa3162"></a>
## `setDWPTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `extension` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setDWPTExtension ( wpt_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWPTExtension`](../math.lm2#L41362):**

```lm2
math.transform\wavelib\setDWPTExtension(input_wt input_extension)
```

**Реализация C:** [wavelib.c:3290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3290)

Источник: [wavelib.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-243) · [Адаптер LMX: math.lm2:41355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41355)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:243 (wavelib: setDWPTExtension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-243) · [Адаптер LMX: math.lm2:41355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41355)


<a id="method-capi_a96fe56d3993c3d2"></a>
## `setDWT2Extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `extension` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setDWT2Extension ( wt2_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWT2Extension`](../math.lm2#L41443):**

```lm2
math.transform\wavelib\setDWT2Extension(input_wt input_extension)
```

**Реализация C:** [wavelib.c:3303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3303)

Источник: [wavelib.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-245) · [Адаптер LMX: math.lm2:41436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41436)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:245 (wavelib: setDWT2Extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-245) · [Адаптер LMX: math.lm2:41436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41436)


<a id="method-capi_b82e62778c552dbe"></a>
## `setDWTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `extension` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setDWTExtension ( wt_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWTExtension`](../math.lm2#L41546):**

```lm2
math.transform\wavelib\setDWTExtension(input_wt input_extension)
```

**Реализация C:** [wavelib.c:3264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3264)

Источник: [wavelib.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:41539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:239 (wavelib: setDWTExtension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:41539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41539)


<a id="method-capi_48c76368f5cc260a"></a>
## `setDenoiseMethod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `dmethod` | `const: @char` | Алгоритм вейвлет-подавления шума, например sureshrink или visushrink. † |

```c
void setDenoiseMethod ( denoise_object obj , const char * dmethod )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-39) · [Описание LMX: base_wavelib.lmx:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-89)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_91b5dfa30ee38f07"></a>
## `setDenoiseParameters`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `thresh` | `const: @char` | Мягкое либо жёсткое пороговое правило для коэффициентов вейвлета. † |
| `level` | `const: @char` | Политика оценки шума по первому либо всем уровням разложения. † |

```c
void setDenoiseParameters ( denoise_object obj , const char * thresh , const char * level )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseParameters`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-45) · [Описание LMX: base_wavelib.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-90)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4c3dca67b4a11b16"></a>
## `setDenoiseWTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `extension` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setDenoiseWTExtension ( denoise_object obj , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseWTExtension`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-43) · [Описание LMX: base_wavelib.lmx:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-91)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4590f3bda001078f"></a>
## `setDenoiseWTMethod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `wmethod` | `const: @char` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |

```c
void setDenoiseWTMethod ( denoise_object obj , const char * wmethod )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseWTMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-41) · [Описание LMX: base_wavelib.lmx:92](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-92)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_e417438a54aed4ef"></a>
## `setWTConv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `cmethod` | `const: @char` | Выбор реализации свёртки: прямая либо FFT. † |

```c
void setWTConv ( wt_object wt , const char * cmethod )
```

**Нативный результат:** `void`.

**Форма вызова [`setWTConv`](../math.lm2#L41535):**

```lm2
math.transform\wavelib\setWTConv(input_wt input_cmethod)
```

**Реализация C:** [wavelib.c:3349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3349)

Источник: [wavelib.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-249) · [Адаптер LMX: math.lm2:41528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41528)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:249 (wavelib: setWTConv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-249) · [Адаптер LMX: math.lm2:41528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41528)


<a id="method-capi_d7beeea8e21e2cf4"></a>
## `setWTREEExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Состояние вейвлет-дерева с длинами узлов по уровням и полным деревом коэффициентов разложения. † |
| `extension` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setWTREEExtension ( wtree_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setWTREEExtension`](../math.lm2#L41643):**

```lm2
math.transform\wavelib\setWTREEExtension(input_wt input_extension)
```

**Реализация C:** [wavelib.c:3277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3277)

Источник: [wavelib.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:41636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41636)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:241 (wavelib: setWTREEExtension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:41636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41636)


<a id="method-capi_b628ba5f93808aad"></a>
## `sureshrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | Входные отсчёты зашумлённого сигнала. † |
| `N` | `int` | Число входных отсчётов сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `wname` | `const: @char` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |
| `method` | `const: @char` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |
| `ext` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |
| `thresh` | `const: @char` | Мягкое либо жёсткое пороговое правило для коэффициентов вейвлета. † |
| `level` | `const: @char` | Политика оценки шума по первому либо всем уровням разложения. † |
| `denoised` | `@double` | Буфер сигнала, восстановленного после пороговой обработки коэффициентов. † |

```c
void sureshrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `sureshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-33) · [Описание LMX: base_wavelib.lmx:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-95)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_b772e5a05fcfeb27"></a>
## `swt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `inp` | `const: @double` | Входные отсчёты сигнала для разложения. † |

```c
void swt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`swt`](../math.lm2#L41572):**

```lm2
math.transform\wavelib\swt(input_wt input_inp)
```

**Реализация C:** [wavelib.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2311)

Источник: [wavelib.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:41551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41551)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:227 (wavelib: swt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:41551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41551)


<a id="method-capi_9c91e9acabef4a4c"></a>
## `swt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `inp` | `@double` | Входная матрица отсчётов сигнала или изображения в построчном порядке. † |

**Тип результата LMX:** `@double`.

```c
double * swt2 ( wt2_object wt , double * inp )
```

**Нативный результат:** `double *`.

**Форма вызова [`swt2`](../math.lm2#L41470):**

```lm2
math.transform\wavelib\swt2(input_wt input_inp)
```

**Реализация C:** [wavelib.c:3684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3684)

Источник: [wavelib.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-275) · [Адаптер LMX: math.lm2:41448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41448)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:275 (wavelib: swt2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-275) · [Адаптер LMX: math.lm2:41448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41448)


<a id="method-capi_70adcb569b4fe9bf"></a>
## `visushrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | Входные отсчёты зашумлённого сигнала. † |
| `N` | `int` | Число входных отсчётов сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `wname` | `const: @char` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |
| `method` | `const: @char` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |
| `ext` | `const: @char` | Режим продолжения границ: периодический (per) или симметричный (sym). † |
| `thresh` | `const: @char` | Мягкое либо жёсткое пороговое правило для коэффициентов вейвлета. † |
| `level` | `const: @char` | Политика оценки шума по первому либо всем уровням разложения. † |
| `denoised` | `@double` | Буфер сигнала, восстановленного после пороговой обработки коэффициентов. † |

```c
void visushrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `visushrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=ru#line-31) · [Описание LMX: base_wavelib.lmx:98](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=ru#line-98)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_a03d2a1a7379fb65"></a>
## `wave_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `wave_object` | Банк вейвлет-фильтров с низко- и высокочастотными коэффициентами разложения/восстановления и их длинами. † |

```c
void wave_free ( wave_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`wave_free`](../math.lm2#L41716):**

```lm2
math.transform\wavelib\wave_free(input_object)
```

**Реализация C:** [wavelib.c:4264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4264)

Источник: [wavelib.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-299) · [Адаптер LMX: math.lm2:41711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41711)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:299 (wavelib: wave_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-299) · [Адаптер LMX: math.lm2:41711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41711)


<a id="method-capi_32b928228bb44578"></a>
## `wave_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wname` | `const: @char` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |

**Тип результата LMX:** `wave_object`.

```c
wave_object wave_init ( const char * wname )
```

**Нативный результат:** `wave_object`.

**Форма вызова [`wave_init`](../math.lm2#L41068):**

```lm2
math.transform\wavelib\wave_init(input_wname)
```

**Реализация C:** [wavelib.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-14)

Источник: [wavelib.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:41063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41063)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:29 (wavelib: wave_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:41063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41063)


<a id="method-capi_8769c93ac9a85ba3"></a>
## `wave_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `wave_object` | Банк вейвлет-фильтров с низко- и высокочастотными коэффициентами разложения/восстановления и их длинами. † |

```c
void wave_summary ( wave_object obj )
```

**Нативный результат:** `void`.

**Форма вызова [`wave_summary`](../math.lm2#L41707):**

```lm2
math.transform\wavelib\wave_summary(input_obj)
```

**Реализация C:** [wavelib.c:4060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4060)

Источник: [wavelib.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:41702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41702)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:287 (wavelib: wave_summary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:41702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41702)


<a id="method-capi_163639cb77e47a2a"></a>
## `wpt_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |

```c
void wpt_free ( wpt_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`wpt_free`](../math.lm2#L41738):**

```lm2
math.transform\wavelib\wpt_free(input_object)
```

**Реализация C:** [wavelib.c:4276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4276)

Источник: [wavelib.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:41733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41733)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:305 (wavelib: wpt_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:41733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41733)


<a id="method-capi_6b5751ec676b5fc7"></a>
## `wpt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | Банк вейвлет-фильтров с низко- и высокочастотными коэффициентами разложения/восстановления и их длинами. † |
| `siglength` | `int` | Число отсчётов исходного сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |

**Тип результата LMX:** `wpt_object`.

```c
wpt_object wpt_init ( wave_object wave , int siglength , int J )
```

**Нативный результат:** `wpt_object`.

**Форма вызова [`wpt_init`](../math.lm2#L41337):**

```lm2
math.transform\wavelib\wpt_init(input_wave input_siglength input_J)
```

**Реализация C:** [wavelib.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-198)

Источник: [wavelib.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:41328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41328)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:139 (wavelib: wpt_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:41328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41328)


<a id="method-capi_acd1d5ad4a3e735e"></a>
## `wpt_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |

```c
void wpt_summary ( wpt_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wpt_summary`](../math.lm2#L41747):**

```lm2
math.transform\wavelib\wpt_summary(input_wt)
```

**Реализация C:** [wavelib.c:4158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4158)

Источник: [wavelib.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:41742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41742)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:293 (wavelib: wpt_summary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:41742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41742)


<a id="method-capi_496716d982e9e6dc"></a>
## `wt2_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |

```c
void wt2_free ( wt2_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wt2_free`](../math.lm2#L41769):**

```lm2
math.transform\wavelib\wt2_free(input_wt)
```

**Реализация C:** [wavelib.c:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4284)

Источник: [wavelib.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:41764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41764)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:309 (wavelib: wt2_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:41764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41764)


<a id="method-capi_e417b9633363c89d"></a>
## `wt2_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | Банк вейвлет-фильтров с низко- и высокочастотными коэффициентами разложения/восстановления и их длинами. † |
| `method` | `const: @char` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |
| `rows` | `int` | Число строк матрицы. † |
| `cols` | `int` | Число столбцов матрицы. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |

**Тип результата LMX:** `wt2_object`.

```c
wt2_object wt2_init ( wave_object wave , const char * method , int rows , int cols , int J )
```

**Нативный результат:** `wt2_object`.

**Форма вызова [`wt2_init`](../math.lm2#L41323):**

```lm2
math.transform\wavelib\wt2_init(input_wave input_method input_rows input_cols input_J)
```

**Реализация C:** [wavelib.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-369)

Источник: [wavelib.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:41311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41311)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:196 (wavelib: wt2_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:41311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41311)


<a id="method-capi_21eee4040705c64e"></a>
## `wt2_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |

```c
void wt2_summary ( wt2_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wt2_summary`](../math.lm2#L41775):**

```lm2
math.transform\wavelib\wt2_summary(input_wt)
```

**Реализация C:** [wavelib.c:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4223)

Источник: [wavelib.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:41764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41764)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:297 (wavelib: wt2_summary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:41764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41764)


<a id="method-capi_b2b384b494bafc16"></a>
## `wt_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |

```c
void wt_free ( wt_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`wt_free`](../math.lm2#L41797):**

```lm2
math.transform\wavelib\wt_free(input_object)
```

**Реализация C:** [wavelib.c:4268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4268)

Источник: [wavelib.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-301) · [Адаптер LMX: math.lm2:41792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41792)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:301 (wavelib: wt_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-301) · [Адаптер LMX: math.lm2:41792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41792)


<a id="method-capi_5376050f6d67c1a1"></a>
## `wt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | Банк вейвлет-фильтров с низко- и высокочастотными коэффициентами разложения/восстановления и их длинами. † |
| `method` | `const: @char` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |
| `siglength` | `int` | Число отсчётов исходного сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |

**Тип результата LMX:** `wt_object`.

```c
wt_object wt_init ( wave_object wave , const char * method , int siglength , int J )
```

**Нативный результат:** `wt_object`.

**Форма вызова [`wt_init`](../math.lm2#L41306):**

```lm2
math.transform\wavelib\wt_init(input_wave input_method input_siglength input_J)
```

**Реализация C:** [wavelib.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-40)

Источник: [wavelib.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:41295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41295)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:86 (wavelib: wt_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:41295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41295)


<a id="method-capi_32fcd698d8ec8ca5"></a>
## `wt_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |

```c
void wt_summary ( wt_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wt_summary`](../math.lm2#L41806):**

```lm2
math.transform\wavelib\wt_summary(input_wt)
```

**Реализация C:** [wavelib.c:4093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4093)

Источник: [wavelib.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:41801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41801)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:289 (wavelib: wt_summary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:41801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41801)


<a id="method-capi_1728cff4783058d9"></a>
## `wtree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Состояние вейвлет-дерева с длинами узлов по уровням и полным деревом коэффициентов разложения. † |
| `inp` | `const: @double` | Входные отсчёты сигнала для разложения. † |

```c
void wtree ( wtree_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`wtree`](../math.lm2#L41655):**

```lm2
math.transform\wavelib\wtree(input_wt input_inp)
```

**Реализация C:** [wavelib.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1008)

Источник: [wavelib.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-221) · [Адаптер LMX: math.lm2:41648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41648)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:221 (wavelib: wtree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-221) · [Адаптер LMX: math.lm2:41648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41648)


<a id="method-capi_4c69c8588e95ea15"></a>
## `wtree_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `wtree_object` | Состояние вейвлет-дерева с длинами узлов по уровням и полным деревом коэффициентов разложения. † |

```c
void wtree_free ( wtree_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`wtree_free`](../math.lm2#L41828):**

```lm2
math.transform\wavelib\wtree_free(input_object)
```

**Реализация C:** [wavelib.c:4272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4272)

Источник: [wavelib.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-303) · [Адаптер LMX: math.lm2:41823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41823)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:303 (wavelib: wtree_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-303) · [Адаптер LMX: math.lm2:41823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41823)


<a id="method-capi_3cdd0875904a0ed8"></a>
## `wtree_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | Банк вейвлет-фильтров с низко- и высокочастотными коэффициентами разложения/восстановления и их длинами. † |
| `siglength` | `int` | Число отсчётов исходного сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |

**Тип результата LMX:** `wtree_object`.

```c
wtree_object wtree_init ( wave_object wave , int siglength , int J )
```

**Нативный результат:** `wtree_object`.

**Форма вызова [`wtree_init`](../math.lm2#L41350):**

```lm2
math.transform\wavelib\wtree_init(input_wave input_siglength input_J)
```

**Реализация C:** [wavelib.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-136)

Источник: [wavelib.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:41341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41341)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:112 (wavelib: wtree_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:41341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41341)


<a id="method-capi_d1a6083cb1671f35"></a>
## `wtree_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Состояние вейвлет-дерева с длинами узлов по уровням и полным деревом коэффициентов разложения. † |

```c
void wtree_summary ( wtree_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wtree_summary`](../math.lm2#L41837):**

```lm2
math.transform\wavelib\wtree_summary(input_wt)
```

**Реализация C:** [wavelib.c:4126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4126)

Источник: [wavelib.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:41832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41832)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: wavelib.h:291 (wavelib: wtree_summary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:41832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-41832)
