# base:wavelib — справка по методам

Закреплённая версия исходников: `snapshot 2025-12-12`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

**Форма вызова [`conv_init`](../math.lm2#L41391):**

```lm2
math\transform\wavelib\conv_init(input_N input_L)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [conv.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fconv.c&lang=ru#line-55)

Источник: [wavelib.h:74](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: conv_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)


<a id="method-capi_d675fb6f8a0a8996"></a>
## `cwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |
| `inp` | `const_double_ptr` | Входные отсчёты сигнала для разложения. † |

```c
void cwt ( cwt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`cwt`](../math.lm2#L41444):**

```lm2
math\transform\wavelib\cwt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1569)

Источник: [wavelib.h:265](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)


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

**Форма вызова [`cwt_free`](../math.lm2#L41332):**

```lm2
math\transform\wavelib\cwt_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4280)

Источник: [wavelib.h:307](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)


<a id="method-capi_de5b76bbc2a5a5df"></a>
## `cwt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `const_char_ptr` | Имя материнского непрерывного вейвлета, например Morlet, Paul или производной Гаусса. † |
| `param` | `double` | Параметр формы/порядка материнского вейвлета; ноль выбирает значение по умолчанию для семейства. † |
| `siglength` | `int` | Число отсчётов исходного сигнала. † |
| `dt` | `double` | Временной интервал между соседними входными отсчётами, задающий единицы масштабов. † |
| `J` | `int` | Число масштабов непрерывного вейвлета; предоставленный вектор должен соответствовать созданному преобразованию. † |

**Тип результата LMX:** `cwt_object`.

```c
cwt_object cwt_init ( const char * wave , double param , int siglength , double dt , int J )
```

**Нативный результат:** `cwt_object`.

**Форма вызова [`cwt_init`](../math.lm2#L41433):**

```lm2
math\transform\wavelib\cwt_init(input_wave input_param input_siglength input_dt input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-274)

Источник: [wavelib.h:169](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)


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

**Форма вызова [`cwt_summary`](../math.lm2#L41340):**

```lm2
math\transform\wavelib\cwt_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4199)

Источник: [wavelib.h:295](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)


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

Источник: [wauxlib.h:37](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L37)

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

Источник: [wauxlib.h:47](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L47)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_db1209f59b05c66c"></a>
## `denoise_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `int` | Число отсчётов сигналов, обрабатываемых этим подавителем шума. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `wname` | `const_char_ptr` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |

**Тип результата LMX:** `denoise_object`.

```c
denoise_object denoise_init ( int length , int J , const char * wname )
```

**Нативный результат:** `denoise_object`.

**Форма вызова `denoise_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:15](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L15)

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

**Форма вызова [`dispWT2Coeffs`](../math.lm2#L41513):**

```lm2
math\transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4047)

Источник: [wavelib.h:285](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dispWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)


<a id="method-capi_43f032a6b968a7fa"></a>
## `dwpt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `inp` | `const_double_ptr` | Входные отсчёты сигнала для разложения. † |

```c
void dwpt ( wpt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`dwpt`](../math.lm2#L41609):**

```lm2
math\transform\wavelib\dwpt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1150)

Источник: [wavelib.h:223](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)


<a id="method-capi_895eada2929b4390"></a>
## `dwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `inp` | `const_double_ptr` | Входные отсчёты сигнала для разложения. † |

```c
void dwt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`dwt`](../math.lm2#L41768):**

```lm2
math\transform\wavelib\dwt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-728)

Источник: [wavelib.h:215](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)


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

**Форма вызова [`dwt2`](../math.lm2#L41672):**

```lm2
math\transform\wavelib\dwt2(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3362)

Источник: [wavelib.h:271](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)


<a id="method-capi_f17cead4809255ae"></a>
## `fft_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Число отсчётов планируемого преобразования Фурье. † |
| `sgn` | `int` | Выбор знака фазы прямого либо обратного преобразования Фурье. † |

**Тип результата LMX:** `fft_object`.

```c
fft_object fft_init ( int N , int sgn )
```

hsfft.c

Создано: апрель 14, 2013
Автор: Рафат Хусейн

**Нативный результат:** `fft_object`.

**Форма вызова [`fft_init`](../math.lm2#L41403):**

```lm2
math\transform\wavelib\fft_init(input_N input_sgn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hsfft.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=ru#line-11)

Источник: [hsfft.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/hsfft.c#L1) · [wavelib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: fft_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)


<a id="method-capi_f9816f5992956126"></a>
## `fft_real_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Число отсчётов планируемого преобразования Фурье. † |
| `sgn` | `int` | Выбор знака фазы прямого либо обратного преобразования Фурье. † |

**Тип результата LMX:** `fft_real_object`.

```c
fft_real_object fft_real_init ( int N , int sgn )
```

реальный.с

Создано: апрель 20, 2013
Автор: Рафат Хусейн

**Нативный результат:** `fft_real_object`.

**Форма вызова [`fft_real_init`](../math.lm2#L41415):**

```lm2
math\transform\wavelib\fft_real_init(input_N input_sgn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [real.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=ru#line-10)

Источник: [real.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/real.c#L1) · [wavelib.h:65](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: fft_real_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)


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
math\transform\wavelib\getCWTScaleLength(8)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 4. Пример не запускался (NOT_RUN).

**Форма вызова [`getCWTScaleLength`](../math.lm2#L41380):**

```lm2
math\transform\wavelib\getCWTScaleLength(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1506)

Источник: [wavelib.h:269](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getCWTScaleLength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)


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

**Форма вызова [`getDWPTCoeffs`](../math.lm2#L41638):**

```lm2
math\transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1455)

Источник: [wavelib.h:257](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWPTCoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)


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

**Форма вызова [`getDWPTNodelength`](../math.lm2#L41621):**

```lm2
math\transform\wavelib\getDWPTNodelength(input_wt input_X)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1400)

Источник: [wavelib.h:255](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWPTNodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)


<a id="method-capi_0c1d0e18a62c03e8"></a>
## `getDWTRecCoeff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coeff` | `@double` | Коэффициенты аппроксимации или деталей выбранного уровня восстановления. † |
| `length` | `@int` | Вектор длин коэффициентов по уровням вейвлет-разложения. † |
| `ctype` | `const_char_ptr` | Вид коэффициентов: appx для аппроксимации либо det для восстановления деталей. † |
| `ext` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |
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

Источник: [wauxlib.h:49](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L49)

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

**Форма вызова [`getDWTmra`](../math.lm2#L41818):**

```lm2
math\transform\wavelib\getDWTmra(input_wt input_wavecoeffs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-986)

Источник: [wavelib.h:219](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986) · [wavelib.c:2468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L2468) · [wavelib.c:2943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L2943)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)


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

**Форма вызова [`getMODWTmra`](../math.lm2#L41824):**

```lm2
math\transform\wavelib\getMODWTmra(input_wt input_wavecoeffs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2943)

Источник: [wavelib.h:237](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986) · [wavelib.c:2468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L2468) · [wavelib.c:2943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L2943)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getMODWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)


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

**Форма вызова [`getSWTmra`](../math.lm2#L41830):**

```lm2
math\transform\wavelib\getSWTmra(input_wt input_wavecoeffs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2468)

Источник: [wavelib.h:231](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986) · [wavelib.c:2468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L2468) · [wavelib.c:2943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L2943)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getSWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)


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

**Форма вызова [`getWT2Coeffs`](../math.lm2#L41704):**

```lm2
math\transform\wavelib\getWT2Coeffs(input_wt input_wcoeffs input_level input_type input_rows input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4001)

Источник: [wavelib.h:283](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)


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

**Форма вызова [`getWTREECoeffs`](../math.lm2#L41881):**

```lm2
math\transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1416)

Источник: [wavelib.h:253](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWTREECoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)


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

**Форма вызова [`getWTREENodelength`](../math.lm2#L41864):**

```lm2
math\transform\wavelib\getWTREENodelength(input_wt input_X)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1384)

Источник: [wavelib.h:251](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWTREENodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)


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

**Форма вызова [`icwt`](../math.lm2#L41500):**

```lm2
math\transform\wavelib\icwt(input_wt input_cwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1601)

Источник: [wavelib.h:267](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: icwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)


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

**Форма вызова [`idwpt`](../math.lm2#L41649):**

```lm2
math\transform\wavelib\idwpt(input_wt input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1894)

Источник: [wavelib.h:225](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)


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

**Форма вызова [`idwt`](../math.lm2#L41791):**

```lm2
math\transform\wavelib\idwt(input_wt input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1677)

Источник: [wavelib.h:217](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)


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

**Форма вызова [`idwt2`](../math.lm2#L41717):**

```lm2
math\transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3509)

Источник: [wavelib.h:273](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)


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

**Форма вызова [`imodwt`](../math.lm2#L41797):**

```lm2
math\transform\wavelib\imodwt(input_wt input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3250)

Источник: [wavelib.h:235](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: imodwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)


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

**Форма вызова [`imodwt2`](../math.lm2#L41724):**

```lm2
math\transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3940)

Источник: [wavelib.h:281](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: imodwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)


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

**Форма вызова [`iswt`](../math.lm2#L41807):**

```lm2
math\transform\wavelib\iswt(input_wt input_swtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2490)

Источник: [wavelib.h:229](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: iswt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)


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

**Форма вызова [`iswt2`](../math.lm2#L41736):**

```lm2
math\transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3764)

Источник: [wavelib.h:277](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: iswt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)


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

Источник: [wauxlib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L52)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4cbfdb077a9212a6"></a>
## `modwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `inp` | `const_double_ptr` | Входные отсчёты сигнала для разложения. † |

```c
void modwt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`modwt`](../math.lm2#L41774):**

```lm2
math\transform\wavelib\modwt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:2852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2852)

Источник: [wavelib.h:233](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: modwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)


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

**Форма вызова [`modwt2`](../math.lm2#L41678):**

```lm2
math\transform\wavelib\modwt2(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3852)

Источник: [wavelib.h:279](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: modwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)


<a id="method-capi_b0e045fa22c4dbad"></a>
## `modwtshrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | Входные отсчёты зашумлённого сигнала. † |
| `N` | `int` | Число входных отсчётов сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `wname` | `const_char_ptr` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |
| `cmethod` | `const_char_ptr` | Выбор реализации свёртки: прямая либо FFT. † |
| `ext` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |
| `thresh` | `const_char_ptr` | Мягкое либо жёсткое пороговое правило для коэффициентов вейвлета. † |
| `denoised` | `@double` | Буфер сигнала, восстановленного после пороговой обработки коэффициентов. † |

```c
void modwtshrink ( double * signal , int N , int J , const char * wname , const char * cmethod , const char * ext , const char * thresh , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `modwtshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:35](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L35)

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

**Форма вызова [`setCWTPadding`](../math.lm2#L41489):**

```lm2
math\transform\wavelib\setCWTPadding(input_wt input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1560)

Источник: [wavelib.h:263](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTPadding](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)


<a id="method-capi_2b8053aa691877ca"></a>
## `setCWTScaleVector`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |
| `scale` | `const_double_ptr` | Явный список масштабов непрерывного вейвлета. † |
| `J` | `int` | Число масштабов непрерывного вейвлета; предоставленный вектор должен соответствовать созданному преобразованию. † |
| `s0` | `double` | Начальный/наименьший масштаб сетки масштабов. † |
| `dj` | `double` | Параметр шага линейной или степенной сетки масштабов. † |

```c
void setCWTScaleVector ( cwt_object wt , const double * scale , int J , double s0 , double dj )
```

**Нативный результат:** `void`.

**Форма вызова [`setCWTScaleVector`](../math.lm2#L41461):**

```lm2
math\transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1544)

Источник: [wavelib.h:261](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTScaleVector](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)


<a id="method-capi_4fc875d5f0ca72b6"></a>
## `setCWTScales`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Состояние непрерывного вейвлет-преобразования с материнским вейвлетом, интервалом отсчётов, масштабами, периодами и комплексными коэффициентами. † |
| `s0` | `double` | Начальный/наименьший масштаб сетки масштабов. † |
| `dj` | `double` | Параметр шага линейной или степенной сетки масштабов. † |
| `type` | `const_char_ptr` | Выбор линейной либо степенной сетки масштабов. † |
| `power` | `int` | Основание степени для степенной сетки масштабов. † |

```c
void setCWTScales ( cwt_object wt , double s0 , double dj , const char * type , int power )
```

**Нативный результат:** `void`.

**Форма вызова [`setCWTScales`](../math.lm2#L41478):**

```lm2
math\transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1518)

Источник: [wavelib.h:259](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTScales](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)


<a id="method-capi_a065b04b72bbe16a"></a>
## `setDWPTEntropy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `entropy` | `const_char_ptr` | Выбор критерия лучшего базиса: энтропия Shannon, порог, норма или логарифмическая энергия. † |
| `eparam` | `double` | Порог либо параметр нормы выбранного критерия пакетов; не используется у критериев без параметра. † |

```c
void setDWPTEntropy ( wpt_object wt , const char * entropy , double eparam )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWPTEntropy`](../math.lm2#L41598):**

```lm2
math\transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3328)

Источник: [wavelib.h:247](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWPTEntropy](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)


<a id="method-capi_4c62ac78d2aa3162"></a>
## `setDWPTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Состояние вейвлет-пакетов с выбором энтропии, оценками лучшего базиса, индексами узлов и коэффициентами пакетов. † |
| `extension` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setDWPTExtension ( wpt_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWPTExtension`](../math.lm2#L41585):**

```lm2
math\transform\wavelib\setDWPTExtension(input_wt input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3290)

Источник: [wavelib.h:243](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWPTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)


<a id="method-capi_a96fe56d3993c3d2"></a>
## `setDWT2Extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Настройки двумерного преобразования: строки/столбцы входа, уровни, фильтры и смещения/размеры поддиапазонов. † |
| `extension` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setDWT2Extension ( wt2_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWT2Extension`](../math.lm2#L41660):**

```lm2
math\transform\wavelib\setDWT2Extension(input_wt input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3303)

Источник: [wavelib.h:245](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWT2Extension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)


<a id="method-capi_b82e62778c552dbe"></a>
## `setDWTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `extension` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setDWTExtension ( wt_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWTExtension`](../math.lm2#L41757):**

```lm2
math\transform\wavelib\setDWTExtension(input_wt input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3264)

Источник: [wavelib.h:239](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)


<a id="method-capi_48c76368f5cc260a"></a>
## `setDenoiseMethod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `dmethod` | `const_char_ptr` | Алгоритм вейвлет-подавления шума, например sureshrink или visushrink. † |

```c
void setDenoiseMethod ( denoise_object obj , const char * dmethod )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:39](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L39)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_91b5dfa30ee38f07"></a>
## `setDenoiseParameters`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `thresh` | `const_char_ptr` | Мягкое либо жёсткое пороговое правило для коэффициентов вейвлета. † |
| `level` | `const_char_ptr` | Политика оценки шума по первому либо всем уровням разложения. † |

```c
void setDenoiseParameters ( denoise_object obj , const char * thresh , const char * level )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseParameters`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:45](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L45)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4c3dca67b4a11b16"></a>
## `setDenoiseWTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `extension` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setDenoiseWTExtension ( denoise_object obj , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseWTExtension`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:43](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L43)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4590f3bda001078f"></a>
## `setDenoiseWTMethod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Настройки подавления шума: длина сигнала, вейвлет/метод преобразования, пороговое правило и оценка шума. † |
| `wmethod` | `const_char_ptr` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |

```c
void setDenoiseWTMethod ( denoise_object obj , const char * wmethod )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseWTMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:41](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L41)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_e417438a54aed4ef"></a>
## `setWTConv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `cmethod` | `const_char_ptr` | Выбор реализации свёртки: прямая либо FFT. † |

```c
void setWTConv ( wt_object wt , const char * cmethod )
```

**Нативный результат:** `void`.

**Форма вызова [`setWTConv`](../math.lm2#L41747):**

```lm2
math\transform\wavelib\setWTConv(input_wt input_cmethod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3349)

Источник: [wavelib.h:249](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setWTConv](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)


<a id="method-capi_d7beeea8e21e2cf4"></a>
## `setWTREEExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Состояние вейвлет-дерева с длинами узлов по уровням и полным деревом коэффициентов разложения. † |
| `extension` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |

```c
void setWTREEExtension ( wtree_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setWTREEExtension`](../math.lm2#L41841):**

```lm2
math\transform\wavelib\setWTREEExtension(input_wt input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3277)

Источник: [wavelib.h:241](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setWTREEExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)


<a id="method-capi_b628ba5f93808aad"></a>
## `sureshrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | Входные отсчёты зашумлённого сигнала. † |
| `N` | `int` | Число входных отсчётов сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `wname` | `const_char_ptr` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |
| `method` | `const_char_ptr` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |
| `ext` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |
| `thresh` | `const_char_ptr` | Мягкое либо жёсткое пороговое правило для коэффициентов вейвлета. † |
| `level` | `const_char_ptr` | Политика оценки шума по первому либо всем уровням разложения. † |
| `denoised` | `@double` | Буфер сигнала, восстановленного после пороговой обработки коэффициентов. † |

```c
void sureshrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `sureshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:33](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L33)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_b772e5a05fcfeb27"></a>
## `swt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | Состояние одномерного вейвлет-преобразования: фильтры, длина сигнала, уровни, граничный режим, длины и хранилище коэффициентов. † |
| `inp` | `const_double_ptr` | Входные отсчёты сигнала для разложения. † |

```c
void swt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`swt`](../math.lm2#L41780):**

```lm2
math\transform\wavelib\swt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-2311)

Источник: [wavelib.h:227](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: swt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)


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

**Форма вызова [`swt2`](../math.lm2#L41684):**

```lm2
math\transform\wavelib\swt2(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:3684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-3684)

Источник: [wavelib.h:275](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: swt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)


<a id="method-capi_70adcb569b4fe9bf"></a>
## `visushrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | Входные отсчёты зашумлённого сигнала. † |
| `N` | `int` | Число входных отсчётов сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |
| `wname` | `const_char_ptr` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |
| `method` | `const_char_ptr` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |
| `ext` | `const_char_ptr` | Режим продолжения границ: периодический (per) или симметричный (sym). † |
| `thresh` | `const_char_ptr` | Мягкое либо жёсткое пороговое правило для коэффициентов вейвлета. † |
| `level` | `const_char_ptr` | Политика оценки шума по первому либо всем уровням разложения. † |
| `denoised` | `@double` | Буфер сигнала, восстановленного после пороговой обработки коэффициентов. † |

```c
void visushrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `visushrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:31](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L31)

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

**Форма вызова [`wave_free`](../math.lm2#L41908):**

```lm2
math\transform\wavelib\wave_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4264)

Источник: [wavelib.h:299](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)


<a id="method-capi_32b928228bb44578"></a>
## `wave_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wname` | `const_char_ptr` | Имя семейства вейвлета для выбора фильтров анализа и восстановления. † |

**Тип результата LMX:** `wave_object`.

```c
wave_object wave_init ( const char * wname )
```

**Нативный результат:** `wave_object`.

**Форма вызова [`wave_init`](../math.lm2#L41303):**

```lm2
math\transform\wavelib\wave_init(input_wname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-14)

Источник: [wavelib.h:29](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)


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

**Форма вызова [`wave_summary`](../math.lm2#L41900):**

```lm2
math\transform\wavelib\wave_summary(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4060)

Источник: [wavelib.h:287](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)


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

**Форма вызова [`wpt_free`](../math.lm2#L41927):**

```lm2
math\transform\wavelib\wpt_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4276)

Источник: [wavelib.h:305](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)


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

**Форма вызова [`wpt_init`](../math.lm2#L41561):**

```lm2
math\transform\wavelib\wpt_init(input_wave input_siglength input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-198)

Источник: [wavelib.h:139](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)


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

**Форма вызова [`wpt_summary`](../math.lm2#L41935):**

```lm2
math\transform\wavelib\wpt_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4158)

Источник: [wavelib.h:293](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)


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

**Форма вызова [`wt2_free`](../math.lm2#L41954):**

```lm2
math\transform\wavelib\wt2_free(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4284)

Источник: [wavelib.h:309](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)


<a id="method-capi_e417b9633363c89d"></a>
## `wt2_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | Банк вейвлет-фильтров с низко- и высокочастотными коэффициентами разложения/восстановления и их длинами. † |
| `method` | `const_char_ptr` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |
| `rows` | `int` | Число строк матрицы. † |
| `cols` | `int` | Число столбцов матрицы. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |

**Тип результата LMX:** `wt2_object`.

```c
wt2_object wt2_init ( wave_object wave , const char * method , int rows , int cols , int J )
```

**Нативный результат:** `wt2_object`.

**Форма вызова [`wt2_init`](../math.lm2#L41547):**

```lm2
math\transform\wavelib\wt2_init(input_wave input_method input_rows input_cols input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-369)

Источник: [wavelib.h:196](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)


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

**Форма вызова [`wt2_summary`](../math.lm2#L41959):**

```lm2
math\transform\wavelib\wt2_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4223)

Источник: [wavelib.h:297](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)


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

**Форма вызова [`wt_free`](../math.lm2#L41978):**

```lm2
math\transform\wavelib\wt_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4268)

Источник: [wavelib.h:301](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)


<a id="method-capi_5376050f6d67c1a1"></a>
## `wt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | Банк вейвлет-фильтров с низко- и высокочастотными коэффициентами разложения/восстановления и их длинами. † |
| `method` | `const_char_ptr` | Вариант вейвлет-преобразования, например DWT, SWT или MODWT, поддерживаемый данной операцией. † |
| `siglength` | `int` | Число отсчётов исходного сигнала. † |
| `J` | `int` | Число уровней вейвлет-разложения. † |

**Тип результата LMX:** `wt_object`.

```c
wt_object wt_init ( wave_object wave , const char * method , int siglength , int J )
```

**Нативный результат:** `wt_object`.

**Форма вызова [`wt_init`](../math.lm2#L41529):**

```lm2
math\transform\wavelib\wt_init(input_wave input_method input_siglength input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-40)

Источник: [wavelib.h:86](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)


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

**Форма вызова [`wt_summary`](../math.lm2#L41986):**

```lm2
math\transform\wavelib\wt_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4093)

Источник: [wavelib.h:289](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)


<a id="method-capi_1728cff4783058d9"></a>
## `wtree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Состояние вейвлет-дерева с длинами узлов по уровням и полным деревом коэффициентов разложения. † |
| `inp` | `const_double_ptr` | Входные отсчёты сигнала для разложения. † |

```c
void wtree ( wtree_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`wtree`](../math.lm2#L41852):**

```lm2
math\transform\wavelib\wtree(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-1008)

Источник: [wavelib.h:221](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)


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

**Форма вызова [`wtree_free`](../math.lm2#L42005):**

```lm2
math\transform\wavelib\wtree_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4272)

Источник: [wavelib.h:303](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)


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

**Форма вызова [`wtree_init`](../math.lm2#L41574):**

```lm2
math\transform\wavelib\wtree_init(input_wave input_siglength input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-136)

Источник: [wavelib.h:112](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)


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

**Форма вызова [`wtree_summary`](../math.lm2#L42013):**

```lm2
math\transform\wavelib\wtree_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [wavelib.c:4126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=ru#line-4126)

Источник: [wavelib.h:291](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)
