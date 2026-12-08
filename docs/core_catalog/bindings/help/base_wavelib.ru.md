# base:wavelib — справка по методам

Закреплённая версия исходников: `snapshot 2025-12-12`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_211e472aa0d2e50a"></a>
## `conv_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | — |
| `L` | `int` | — |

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

Источник: [wavelib.h:74](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: conv_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)


<a id="method-capi_d675fb6f8a0a8996"></a>
## `cwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void cwt ( cwt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`cwt`](../math.lm2#L41444):**

```lm2
math\transform\wavelib\cwt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:265](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)


<a id="method-capi_bc0457d07f3f13ac"></a>
## `cwt_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cwt_object` | — |

```c
void cwt_free ( cwt_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`cwt_free`](../math.lm2#L41332):**

```lm2
math\transform\wavelib\cwt_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:307](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)


<a id="method-capi_de5b76bbc2a5a5df"></a>
## `cwt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `const_char_ptr` | — |
| `param` | `double` | — |
| `siglength` | `int` | — |
| `dt` | `double` | — |
| `J` | `int` | — |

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

Источник: [wavelib.h:169](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)


<a id="method-capi_a89e9ec527fed634"></a>
## `cwt_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | — |

```c
void cwt_summary ( cwt_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`cwt_summary`](../math.lm2#L41340):**

```lm2
math\transform\wavelib\cwt_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:295](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: cwt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)


<a id="method-capi_d610d69a996555e0"></a>
## `denoise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | — |
| `signal` | `@double` | — |
| `denoised` | `@double` | — |

```c
void denoise ( denoise_object obj , double * signal , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `denoise`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:37](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_9642732f986c3705"></a>
## `denoise_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `denoise_object` | — |

```c
void denoise_free ( denoise_object object )
```

**Нативный результат:** `void`.

**Форма вызова `denoise_free`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:47](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_db1209f59b05c66c"></a>
## `denoise_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `int` | — |
| `J` | `int` | — |
| `wname` | `const_char_ptr` | — |

**Тип результата LMX:** `denoise_object`.

```c
denoise_object denoise_init ( int length , int J , const char * wname )
```

**Нативный результат:** `denoise_object`.

**Форма вызова `denoise_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:15](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_f6555ebbfb3adab5"></a>
## `dispWT2Coeffs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `@double` | — |
| `row` | `int` | — |
| `col` | `int` | — |

```c
void dispWT2Coeffs ( double * A , int row , int col )
```

**Нативный результат:** `void`.

**Форма вызова [`dispWT2Coeffs`](../math.lm2#L41513):**

```lm2
math\transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:285](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dispWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)


<a id="method-capi_43f032a6b968a7fa"></a>
## `dwpt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void dwpt ( wpt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`dwpt`](../math.lm2#L41609):**

```lm2
math\transform\wavelib\dwpt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:223](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)


<a id="method-capi_895eada2929b4390"></a>
## `dwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void dwt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`dwt`](../math.lm2#L41768):**

```lm2
math\transform\wavelib\dwt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:215](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)


<a id="method-capi_91055192f2ec3460"></a>
## `dwt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |
| `inp` | `@double` | — |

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

Источник: [wavelib.h:271](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: dwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)


<a id="method-capi_f17cead4809255ae"></a>
## `fft_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | — |
| `sgn` | `int` | — |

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

Источник: [hsfft.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/hsfft.c#L1) · [wavelib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: fft_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)


<a id="method-capi_f9816f5992956126"></a>
## `fft_real_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | — |
| `sgn` | `int` | — |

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

Источник: [real.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/real.c#L1) · [wavelib.h:65](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: fft_real_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)


<a id="method-capi_083f8084ae837c48"></a>
## `getCWTScaleLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | — |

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

Источник: [wavelib.h:269](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getCWTScaleLength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)


<a id="method-capi_e570752fc1ab069e"></a>
## `getDWPTCoeffs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | — |
| `X` | `int` | — |
| `Y` | `int` | — |
| `coeffs` | `@double` | — |
| `N` | `int` | — |

```c
void getDWPTCoeffs ( wpt_object wt , int X , int Y , double * coeffs , int N )
```

**Нативный результат:** `void`.

**Форма вызова [`getDWPTCoeffs`](../math.lm2#L41638):**

```lm2
math\transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:257](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWPTCoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)


<a id="method-capi_4a1f3d25be4691a1"></a>
## `getDWPTNodelength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | — |
| `X` | `int` | — |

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

Источник: [wavelib.h:255](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWPTNodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)


<a id="method-capi_0c1d0e18a62c03e8"></a>
## `getDWTRecCoeff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coeff` | `@double` | — |
| `length` | `@int` | — |
| `ctype` | `const_char_ptr` | — |
| `ext` | `const_char_ptr` | — |
| `level` | `int` | — |
| `J` | `int` | — |
| `lpr` | `@double` | — |
| `hpr` | `@double` | — |
| `lf` | `int` | — |
| `siglength` | `int` | — |
| `reccoeff` | `@double` | — |

```c
void getDWTRecCoeff ( double * coeff , int * length , const char * ctype , const char * ext , int level , int J , double * lpr , double * hpr , int lf , int siglength , double * reccoeff )
```

**Нативный результат:** `void`.

**Форма вызова `getDWTRecCoeff`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:49](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_868cb5a788edd286"></a>
## `getDWTmra`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `wavecoeffs` | `@double` | — |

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

Источник: [wavelib.h:219](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getDWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)


<a id="method-capi_4e368fa64c89e437"></a>
## `getMODWTmra`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `wavecoeffs` | `@double` | — |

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

Источник: [wavelib.h:237](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getMODWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)


<a id="method-capi_b2f5e120252935c9"></a>
## `getSWTmra`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `wavecoeffs` | `@double` | — |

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

Источник: [wavelib.h:231](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getSWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)


<a id="method-capi_7decb97f79f1ddb0"></a>
## `getWT2Coeffs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |
| `wcoeffs` | `@double` | — |
| `level` | `int` | — |
| `type` | `@char` | — |
| `rows` | `@int` | — |
| `cols` | `@int` | — |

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

Источник: [wavelib.h:283](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)


<a id="method-capi_60ebd134b37cc450"></a>
## `getWTREECoeffs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | — |
| `X` | `int` | — |
| `Y` | `int` | — |
| `coeffs` | `@double` | — |
| `N` | `int` | — |

```c
void getWTREECoeffs ( wtree_object wt , int X , int Y , double * coeffs , int N )
```

**Нативный результат:** `void`.

**Форма вызова [`getWTREECoeffs`](../math.lm2#L41881):**

```lm2
math\transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:253](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWTREECoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)


<a id="method-capi_beeaeb65e382cfa3"></a>
## `getWTREENodelength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | — |
| `X` | `int` | — |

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

Источник: [wavelib.h:251](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: getWTREENodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)


<a id="method-capi_d6cd8b2ded2a6820"></a>
## `icwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | — |
| `cwtop` | `@double` | — |

```c
void icwt ( cwt_object wt , double * cwtop )
```

**Нативный результат:** `void`.

**Форма вызова [`icwt`](../math.lm2#L41500):**

```lm2
math\transform\wavelib\icwt(input_wt input_cwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:267](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: icwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)


<a id="method-capi_9db07e5a0b125fec"></a>
## `idwpt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | — |
| `dwtop` | `@double` | — |

```c
void idwpt ( wpt_object wt , double * dwtop )
```

**Нативный результат:** `void`.

**Форма вызова [`idwpt`](../math.lm2#L41649):**

```lm2
math\transform\wavelib\idwpt(input_wt input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:225](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)


<a id="method-capi_5279029d14eeb6b2"></a>
## `idwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `dwtop` | `@double` | — |

```c
void idwt ( wt_object wt , double * dwtop )
```

**Нативный результат:** `void`.

**Форма вызова [`idwt`](../math.lm2#L41791):**

```lm2
math\transform\wavelib\idwt(input_wt input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:217](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)


<a id="method-capi_f4b9fc531a026ab8"></a>
## `idwt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |
| `wavecoeff` | `@double` | — |
| `oup` | `@double` | — |

```c
void idwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Нативный результат:** `void`.

**Форма вызова [`idwt2`](../math.lm2#L41717):**

```lm2
math\transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:273](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: idwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)


<a id="method-capi_a8e56604ba74221f"></a>
## `imodwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `dwtop` | `@double` | — |

```c
void imodwt ( wt_object wt , double * dwtop )
```

**Нативный результат:** `void`.

**Форма вызова [`imodwt`](../math.lm2#L41797):**

```lm2
math\transform\wavelib\imodwt(input_wt input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:235](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: imodwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)


<a id="method-capi_eb8b5adcab67359f"></a>
## `imodwt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |
| `wavecoeff` | `@double` | — |
| `oup` | `@double` | — |

```c
void imodwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Нативный результат:** `void`.

**Форма вызова [`imodwt2`](../math.lm2#L41724):**

```lm2
math\transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:281](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: imodwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)


<a id="method-capi_d5e7efd9b40849da"></a>
## `iswt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `swtop` | `@double` | — |

```c
void iswt ( wt_object wt , double * swtop )
```

**Нативный результат:** `void`.

**Форма вызова [`iswt`](../math.lm2#L41807):**

```lm2
math\transform\wavelib\iswt(input_wt input_swtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:229](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: iswt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)


<a id="method-capi_5f9fa70e79c28176"></a>
## `iswt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |
| `wavecoeffs` | `@double` | — |
| `oup` | `@double` | — |

```c
void iswt2 ( wt2_object wt , double * wavecoeffs , double * oup )
```

**Нативный результат:** `void`.

**Форма вызова [`iswt2`](../math.lm2#L41736):**

```lm2
math\transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:277](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: iswt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)


<a id="method-capi_953e0b2b1aed8f89"></a>
## `mad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@double` | — |
| `N` | `int` | — |

**Тип результата LMX:** `double`.

```c
double mad ( double * x , int N )
```

**Нативный результат:** `double`.

**Форма вызова `mad`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4cbfdb077a9212a6"></a>
## `modwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void modwt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`modwt`](../math.lm2#L41774):**

```lm2
math\transform\wavelib\modwt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:233](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: modwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)


<a id="method-capi_93500a763908665b"></a>
## `modwt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |
| `inp` | `@double` | — |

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

Источник: [wavelib.h:279](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: modwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)


<a id="method-capi_b0e045fa22c4dbad"></a>
## `modwtshrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | — |
| `N` | `int` | — |
| `J` | `int` | — |
| `wname` | `const_char_ptr` | — |
| `cmethod` | `const_char_ptr` | — |
| `ext` | `const_char_ptr` | — |
| `thresh` | `const_char_ptr` | — |
| `denoised` | `@double` | — |

```c
void modwtshrink ( double * signal , int N , int J , const char * wname , const char * cmethod , const char * ext , const char * thresh , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `modwtshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:35](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_6480121d76a261bc"></a>
## `setCWTPadding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | — |
| `pad` | `int` | — |

```c
void setCWTPadding ( cwt_object wt , int pad )
```

**Нативный результат:** `void`.

**Форма вызова [`setCWTPadding`](../math.lm2#L41489):**

```lm2
math\transform\wavelib\setCWTPadding(input_wt input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:263](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTPadding](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)


<a id="method-capi_2b8053aa691877ca"></a>
## `setCWTScaleVector`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | — |
| `scale` | `const_double_ptr` | — |
| `J` | `int` | — |
| `s0` | `double` | — |
| `dj` | `double` | — |

```c
void setCWTScaleVector ( cwt_object wt , const double * scale , int J , double s0 , double dj )
```

**Нативный результат:** `void`.

**Форма вызова [`setCWTScaleVector`](../math.lm2#L41461):**

```lm2
math\transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:261](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTScaleVector](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)


<a id="method-capi_4fc875d5f0ca72b6"></a>
## `setCWTScales`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `cwt_object` | — |
| `s0` | `double` | — |
| `dj` | `double` | — |
| `type` | `const_char_ptr` | — |
| `power` | `int` | — |

```c
void setCWTScales ( cwt_object wt , double s0 , double dj , const char * type , int power )
```

**Нативный результат:** `void`.

**Форма вызова [`setCWTScales`](../math.lm2#L41478):**

```lm2
math\transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:259](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setCWTScales](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)


<a id="method-capi_a065b04b72bbe16a"></a>
## `setDWPTEntropy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | — |
| `entropy` | `const_char_ptr` | — |
| `eparam` | `double` | — |

```c
void setDWPTEntropy ( wpt_object wt , const char * entropy , double eparam )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWPTEntropy`](../math.lm2#L41598):**

```lm2
math\transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:247](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWPTEntropy](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)


<a id="method-capi_4c62ac78d2aa3162"></a>
## `setDWPTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setDWPTExtension ( wpt_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWPTExtension`](../math.lm2#L41585):**

```lm2
math\transform\wavelib\setDWPTExtension(input_wt input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:243](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWPTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)


<a id="method-capi_a96fe56d3993c3d2"></a>
## `setDWT2Extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setDWT2Extension ( wt2_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWT2Extension`](../math.lm2#L41660):**

```lm2
math\transform\wavelib\setDWT2Extension(input_wt input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:245](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWT2Extension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)


<a id="method-capi_b82e62778c552dbe"></a>
## `setDWTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setDWTExtension ( wt_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setDWTExtension`](../math.lm2#L41757):**

```lm2
math\transform\wavelib\setDWTExtension(input_wt input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:239](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setDWTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)


<a id="method-capi_48c76368f5cc260a"></a>
## `setDenoiseMethod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | — |
| `dmethod` | `const_char_ptr` | — |

```c
void setDenoiseMethod ( denoise_object obj , const char * dmethod )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:39](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_91b5dfa30ee38f07"></a>
## `setDenoiseParameters`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | — |
| `thresh` | `const_char_ptr` | — |
| `level` | `const_char_ptr` | — |

```c
void setDenoiseParameters ( denoise_object obj , const char * thresh , const char * level )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseParameters`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:45](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4c3dca67b4a11b16"></a>
## `setDenoiseWTExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setDenoiseWTExtension ( denoise_object obj , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseWTExtension`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:43](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4590f3bda001078f"></a>
## `setDenoiseWTMethod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `denoise_object` | — |
| `wmethod` | `const_char_ptr` | — |

```c
void setDenoiseWTMethod ( denoise_object obj , const char * wmethod )
```

**Нативный результат:** `void`.

**Форма вызова `setDenoiseWTMethod`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:41](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_e417438a54aed4ef"></a>
## `setWTConv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `cmethod` | `const_char_ptr` | — |

```c
void setWTConv ( wt_object wt , const char * cmethod )
```

**Нативный результат:** `void`.

**Форма вызова [`setWTConv`](../math.lm2#L41747):**

```lm2
math\transform\wavelib\setWTConv(input_wt input_cmethod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:249](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setWTConv](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)


<a id="method-capi_d7beeea8e21e2cf4"></a>
## `setWTREEExtension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setWTREEExtension ( wtree_object wt , const char * extension )
```

**Нативный результат:** `void`.

**Форма вызова [`setWTREEExtension`](../math.lm2#L41841):**

```lm2
math\transform\wavelib\setWTREEExtension(input_wt input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:241](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: setWTREEExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)


<a id="method-capi_b628ba5f93808aad"></a>
## `sureshrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | — |
| `N` | `int` | — |
| `J` | `int` | — |
| `wname` | `const_char_ptr` | — |
| `method` | `const_char_ptr` | — |
| `ext` | `const_char_ptr` | — |
| `thresh` | `const_char_ptr` | — |
| `level` | `const_char_ptr` | — |
| `denoised` | `@double` | — |

```c
void sureshrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `sureshrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:33](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_b772e5a05fcfeb27"></a>
## `swt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void swt ( wt_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`swt`](../math.lm2#L41780):**

```lm2
math\transform\wavelib\swt(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:227](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: swt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)


<a id="method-capi_9c91e9acabef4a4c"></a>
## `swt2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |
| `inp` | `@double` | — |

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

Источник: [wavelib.h:275](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: swt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)


<a id="method-capi_70adcb569b4fe9bf"></a>
## `visushrink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal` | `@double` | — |
| `N` | `int` | — |
| `J` | `int` | — |
| `wname` | `const_char_ptr` | — |
| `method` | `const_char_ptr` | — |
| `ext` | `const_char_ptr` | — |
| `thresh` | `const_char_ptr` | — |
| `level` | `const_char_ptr` | — |
| `denoised` | `@double` | — |

```c
void visushrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Нативный результат:** `void`.

**Форма вызова `visushrink`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:31](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_a03d2a1a7379fb65"></a>
## `wave_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `wave_object` | — |

```c
void wave_free ( wave_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`wave_free`](../math.lm2#L41908):**

```lm2
math\transform\wavelib\wave_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:299](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)


<a id="method-capi_32b928228bb44578"></a>
## `wave_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wname` | `const_char_ptr` | — |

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

Источник: [wavelib.h:29](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)


<a id="method-capi_8769c93ac9a85ba3"></a>
## `wave_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `wave_object` | — |

```c
void wave_summary ( wave_object obj )
```

**Нативный результат:** `void`.

**Форма вызова [`wave_summary`](../math.lm2#L41900):**

```lm2
math\transform\wavelib\wave_summary(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:287](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wave_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)


<a id="method-capi_163639cb77e47a2a"></a>
## `wpt_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `wpt_object` | — |

```c
void wpt_free ( wpt_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`wpt_free`](../math.lm2#L41927):**

```lm2
math\transform\wavelib\wpt_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:305](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)


<a id="method-capi_6b5751ec676b5fc7"></a>
## `wpt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | — |
| `siglength` | `int` | — |
| `J` | `int` | — |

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

Источник: [wavelib.h:139](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)


<a id="method-capi_acd1d5ad4a3e735e"></a>
## `wpt_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wpt_object` | — |

```c
void wpt_summary ( wpt_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wpt_summary`](../math.lm2#L41935):**

```lm2
math\transform\wavelib\wpt_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:293](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wpt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)


<a id="method-capi_496716d982e9e6dc"></a>
## `wt2_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |

```c
void wt2_free ( wt2_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wt2_free`](../math.lm2#L41954):**

```lm2
math\transform\wavelib\wt2_free(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:309](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)


<a id="method-capi_e417b9633363c89d"></a>
## `wt2_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | — |
| `method` | `const_char_ptr` | — |
| `rows` | `int` | — |
| `cols` | `int` | — |
| `J` | `int` | — |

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

Источник: [wavelib.h:196](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)


<a id="method-capi_21eee4040705c64e"></a>
## `wt2_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt2_object` | — |

```c
void wt2_summary ( wt2_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wt2_summary`](../math.lm2#L41959):**

```lm2
math\transform\wavelib\wt2_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:297](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt2_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)


<a id="method-capi_b2b384b494bafc16"></a>
## `wt_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `wt_object` | — |

```c
void wt_free ( wt_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`wt_free`](../math.lm2#L41978):**

```lm2
math\transform\wavelib\wt_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:301](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)


<a id="method-capi_5376050f6d67c1a1"></a>
## `wt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | — |
| `method` | `const_char_ptr` | — |
| `siglength` | `int` | — |
| `J` | `int` | — |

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

Источник: [wavelib.h:86](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)


<a id="method-capi_32fcd698d8ec8ca5"></a>
## `wt_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wt_object` | — |

```c
void wt_summary ( wt_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wt_summary`](../math.lm2#L41986):**

```lm2
math\transform\wavelib\wt_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:289](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)


<a id="method-capi_1728cff4783058d9"></a>
## `wtree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void wtree ( wtree_object wt , const double * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`wtree`](../math.lm2#L41852):**

```lm2
math\transform\wavelib\wtree(input_wt input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:221](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)


<a id="method-capi_4c69c8588e95ea15"></a>
## `wtree_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `wtree_object` | — |

```c
void wtree_free ( wtree_object object )
```

**Нативный результат:** `void`.

**Форма вызова [`wtree_free`](../math.lm2#L42005):**

```lm2
math\transform\wavelib\wtree_free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:303](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)


<a id="method-capi_3cdd0875904a0ed8"></a>
## `wtree_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wave` | `wave_object` | — |
| `siglength` | `int` | — |
| `J` | `int` | — |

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

Источник: [wavelib.h:112](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)


<a id="method-capi_d1a6083cb1671f35"></a>
## `wtree_summary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `wt` | `wtree_object` | — |

```c
void wtree_summary ( wtree_object wt )
```

**Нативный результат:** `void`.

**Форма вызова [`wtree_summary`](../math.lm2#L42013):**

```lm2
math\transform\wavelib\wtree_summary(input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:291](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вейвлет-преобразование](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%B9%D0%B2%D0%BB%D0%B5%D1%82-%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: wavelib: wtree_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)
