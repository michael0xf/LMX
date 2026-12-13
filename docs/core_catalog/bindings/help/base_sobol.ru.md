# base:sobol — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lmx_sobol_i4_bit_hi1`

Сколько двоичных разрядов нужно для числа 1024? Позиции считаются с единицы от младшего разряда.

```lm2
BitWidth:
    return: int
    run:
        int: number := 1024
        return: random\sobol\lmx_sobol_i4_bit_hi1(number)
```

1024 равно двум в десятой степени, поэтому старшая единица находится на позиции 11. Для нуля функция возвращает 0.

[`lmx_sobol_i4_bit_hi1`](#method-capi_e2f2b23ce8df5e52)

## Практические примеры

- [Первые точки последовательности Соболя](#scenario-more_science_sobol_square_samples)

## Примеры вызовов

[`lmx_sobol_i4_sobol_generate`](#worked-capi_eaecd999e5c8238f)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e2f2b23ce8df5e52"></a>
## `lmx_sobol_i4_bit_hi1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Измеряемый integer. N должен быть неотрицательным. Если N неположителен, I4_BIT_HI1 всегда равен 0. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i4_bit_hi1 ( int n )
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(1024)
```

Ожидаемый результат — `11`.

**Форма вызова [`lmx_sobol_i4_bit_hi1`](../random.lm2#L3308):**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(input_n)
```

**Реализация C:** [sobol_c99.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-36)

Источник: [lmx_sobol.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-8) · [Адаптер LMX: random.lm2:3302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3302) · [sobol_c99.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-84)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_4293619bb2990ed0"></a>
## `lmx_sobol_i4_bit_lo0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Измеряемый integer. N должен быть неотрицательным. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i4_bit_lo0 ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_i4_bit_lo0`](../random.lm2#L3313):**

```lm2
random\sobol\lmx_sobol_i4_bit_lo0(input_n)
```

**Реализация C:** [sobol_c99.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-105)

Источник: [lmx_sobol.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-9) · [Адаптер LMX: random.lm2:3302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3302) · [sobol_c99.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-153)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_21a3a5887bf50a42"></a>
## `lmx_sobol_i4_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | Размерность каждой точки последовательности Соболя с низкой невязкой распределения. † |
| `seed` | `@int` | Индекс запрашиваемой точки Соболя, обновляемый для следующего вызова; это не seed генератора случайных чисел. † |
| `quasi` | `@[]float` | Выходные координаты точки Соболя: dim_num компонент. † |

```c
void lmx_sobol_i4_sobol ( int dim_num , int * seed , float quasi [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sobol_i4_sobol`](../random.lm2#L3385):**

```lm2
random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
```

**Реализация C:** [sobol_c99.c:28523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28523)

Источник: [lmx_sobol.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-10) · [Адаптер LMX: random.lm2:3376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3376)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

<a id="scenario-more_science_sobol_square_samples"></a>
**Первые точки последовательности Соболя**

Построим четыре двумерные точки Соболя для воспроизводимого обхода единичного квадрата. Начальный индекс 0 включает начало координат.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/random.lm2"

SobolSquareSamples:
    return: int
    run:
        int: seed := 0
        [2]float: point
        [8]float: expected := [0, 0, 0.5, 0.5, 0.75, 0.25, 0.25, 0.75]
        int: i := 0
        while: i < 4
            random\lmx_sobol_i4_sobol(2 @seed @point[0])
            Standard\assert(point[0] = expected[2 * i] && point[1] = expected[2 * i + 1])
            i := i + 1
        Standard\assert(seed = 4)
        Standard\puts("Sobol points = (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75)")
        return: 0
```

Последовательность начинается точками (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75); индекс следующей точки равен 4.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_eaecd999e5c8238f"></a>
## `lmx_sobol_i4_sobol_generate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Число координат каждой генерируемой точки Соболя. † |
| `n` | `int` | Число генерируемых точек Соболя. † |
| `skip` | `int` | Число начальных точек Соболя, пропускаемых перед генерацией набора. † |

**Тип результата LMX:** `@float`.

```c
float * lmx_sobol_i4_sobol_generate ( int m , int n , int skip )
```

**Нативный результат:** `float *`.

**Форма вызова [`lmx_sobol_i4_sobol_generate`](../random.lm2#L3298):**

```lm2
random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
```

<a id="worked-capi_eaecd999e5c8238f"></a>
**Пример на LMX · `lmx_sobol_i4_sobol_generate`**

Сохраним адрес, возвращённый `lmx_sobol_i4_sobol_generate`, и проверим его перед обращением к данным.

```lm2
@float: address := random\sobol\lmx_sobol_i4_sobol_generate(m n skip)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [sobol_c99.c:28537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28537)

Источник: [lmx_sobol.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-11) · [Адаптер LMX: random.lm2:3291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3291)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_1bb9e7eb8ef21eb4"></a>
## `lmx_sobol_i4_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `int` | [in] Границы interval. (Аргумент 1 исходной группы `a, b`.) |
| `c` | `int` | [in] Границы interval. (Аргумент 2 исходной группы `a, b`.) |
| `seed` | `@int` | [in,out] Значение "seed", которое НЕ должно быть 0. На выходе SEED обновлён. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i4_uniform ( int b , int c , int * seed )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_i4_uniform`](../random.lm2#L3371):**

```lm2
random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
```

**Реализация C:** [sobol_c99.c:13893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13893)

Источник: [lmx_sobol.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-12) · [Адаптер LMX: random.lm2:3363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3363) · [sobol_c99.c:13944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13944) · [sobol_c99.c:13946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13946)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_4bf5803722066863"></a>
## `lmx_sobol_i8_bit_hi1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `longlong` | Целое, в котором ищется старший установленный или младший нулевой бит. † |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i8_bit_hi1 ( long long int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_i8_bit_hi1`](../random.lm2#L3339):**

```lm2
random\sobol\lmx_sobol_i8_bit_hi1(input_n)
```

**Реализация C:** [sobol_c99.c:13991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13991)

Источник: [lmx_sobol.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-14) · [Адаптер LMX: random.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3334)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_6aec9f78144493d4"></a>
## `lmx_sobol_i8_bit_lo0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `longlong` | Целое, в котором ищется старший установленный или младший нулевой бит. † |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i8_bit_lo0 ( long long int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_i8_bit_lo0`](../random.lm2#L3344):**

```lm2
random\sobol\lmx_sobol_i8_bit_lo0(input_n)
```

**Реализация C:** [sobol_c99.c:14060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-14060)

Источник: [lmx_sobol.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-15) · [Адаптер LMX: random.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3334)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_5d89d35b53330372"></a>
## `lmx_sobol_i8_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `longlong` | Одно из двух целых, сравниваемых для выбора максимума или минимума. † |
| `i2` | `longlong` | Одно из двух целых, сравниваемых для выбора максимума или минимума. † |

**Тип результата LMX:** `longlong`.

```c
long long int lmx_sobol_i8_max ( long long int i1 , long long int i2 )
```

**Нативный результат:** `long long int`.

**Форма вызова [`lmx_sobol_i8_max`](../random.lm2#L3324):**

```lm2
random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
```

**Реализация C:** [sobol_c99.c:27858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27858)

Источник: [lmx_sobol.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-16) · [Адаптер LMX: random.lm2:3318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3318)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_c7432dabe4d0b62b"></a>
## `lmx_sobol_i8_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `longlong` | Одно из двух целых, сравниваемых для выбора максимума или минимума. † |
| `i2` | `longlong` | Одно из двух целых, сравниваемых для выбора максимума или минимума. † |

**Тип результата LMX:** `longlong`.

```c
long long int lmx_sobol_i8_min ( long long int i1 , long long int i2 )
```

**Нативный результат:** `long long int`.

**Форма вызова [`lmx_sobol_i8_min`](../random.lm2#L3330):**

```lm2
random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
```

**Реализация C:** [sobol_c99.c:27897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27897)

Источник: [lmx_sobol.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-17) · [Адаптер LMX: random.lm2:3318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3318)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_ecc1af41f18c7ad4"></a>
## `lmx_sobol_i8_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | Размерность каждой точки последовательности Соболя с низкой невязкой распределения. † |
| `seed` | `@longlong` | Индекс запрашиваемой точки Соболя, обновляемый для следующего вызова; это не seed генератора случайных чисел. † |
| `quasi` | `@[]double` | Выходные координаты точки Соболя: dim_num компонент. † |

```c
void lmx_sobol_i8_sobol ( int dim_num , long long int * seed , double quasi [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sobol_i8_sobol`](../random.lm2#L3399):**

```lm2
random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
```

**Реализация C:** [sobol_c99.c:28530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28530)

Источник: [lmx_sobol.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-18) · [Адаптер LMX: random.lm2:3390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3390)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_a3d3f56dd0689856"></a>
## `lmx_sobol_i8_sobol_generate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Число координат каждой генерируемой точки Соболя. † |
| `n` | `int` | Число генерируемых точек Соболя. † |
| `skip` | `int` | Число начальных точек Соболя, пропускаемых перед генерацией набора. † |

**Тип результата LMX:** `@double`.

```c
double * lmx_sobol_i8_sobol_generate ( int m , int n , int skip )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sobol_i8_sobol_generate`](../random.lm2#L3287):**

```lm2
random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
```

**Реализация C:** [sobol_c99.c:28546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28546)

Источник: [lmx_sobol.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-19) · [Адаптер LMX: random.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3280)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_1fb22e8da2737599"></a>
## `lmx_sobol_i8_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `longlong` | Один конец включительного диапазона генерируемого псевдослучайного целого; концы могут быть заданы в любом порядке. † |
| `c` | `longlong` | Один конец включительного диапазона генерируемого псевдослучайного целого; концы могут быть заданы в любом порядке. † |
| `seed` | `@int` | [in,out] Значение "seed", которое НЕ должно быть 0. На выходе SEED обновлён. |

**Тип результата LMX:** `longlong`.

```c
long long int lmx_sobol_i8_uniform ( long long int b , long long int c , int * seed )
```

**Нативный результат:** `long long int`.

**Форма вызова [`lmx_sobol_i8_uniform`](../random.lm2#L3414):**

```lm2
random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
```

**Реализация C:** [sobol_c99.c:27936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27936)

Источник: [lmx_sobol.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-20) · [Адаптер LMX: random.lm2:3404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3404) · [sobol_c99.c:27989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27989)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_ee6516435c4caafb"></a>
## `lmx_sobol_r4_nint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | [in] Значение. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_r4_nint ( float x )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_r4_nint`](../random.lm2#L3266):**

```lm2
random\sobol\lmx_sobol_r4_nint(input_x)
```

**Реализация C:** [sobol_c99.c:28034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28034)

Источник: [lmx_sobol.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-22) · [Адаптер LMX: random.lm2:3261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3261) · [sobol_c99.c:28069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28069)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_7b372a982e3c3a3b"></a>
## `lmx_sobol_r4_uniform_01`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `@int` | [in,out] Значение "seed". Обычно оно не должно быть 0. На выходе SEED обновлён. |

**Тип результата LMX:** `float`.

```c
float lmx_sobol_r4_uniform_01 ( int * seed )
```

**Нативный результат:** `float`.

**Форма вызова [`lmx_sobol_r4_uniform_01`](../random.lm2#L3435):**

```lm2
random\sobol\lmx_sobol_r4_uniform_01(input_seed)
```

**Реализация C:** [sobol_c99.c:28089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28089)

Источник: [lmx_sobol.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-23) · [Адаптер LMX: random.lm2:3429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3429) · [sobol_c99.c:28154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28154)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_9703ea58babe1d68"></a>
## `lmx_sobol_r8_nint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | [in] Значение. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_r8_nint ( double x )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_r8_nint`](../random.lm2#L3256):**

```lm2
random\sobol\lmx_sobol_r8_nint(input_x)
```

**Реализация C:** [sobol_c99.c:28190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28190)

Источник: [lmx_sobol.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-25) · [Адаптер LMX: random.lm2:3251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3251) · [sobol_c99.c:28225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28225)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_0de5ce3d6c26ad63"></a>
## `lmx_sobol_r8_uniform_01`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `@int` | [in,out] Значение "seed". Обычно оно не должно быть 0. На выходе SEED обновлён. |

**Тип результата LMX:** `double`.

```c
double lmx_sobol_r8_uniform_01 ( int * seed )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sobol_r8_uniform_01`](../random.lm2#L3425):**

```lm2
random\sobol\lmx_sobol_r8_uniform_01(input_seed)
```

**Реализация C:** [sobol_c99.c:28245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28245)

Источник: [lmx_sobol.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-26) · [Адаптер LMX: random.lm2:3419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3419) · [sobol_c99.c:28310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28310)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_31fbb99a05d7ccf8"></a>
## `lmx_sobol_r8mat_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output_filename` | `const: @char` | [in] Имя выходного файла. |
| `m` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `table` | `@[]double` | [in] Данные table. |

```c
void lmx_sobol_r8mat_write ( const char * output_filename , int m , int n , double table [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sobol_r8mat_write`](../random.lm2#L3358):**

```lm2
random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
```

**Реализация C:** [sobol_c99.c:28346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28346)

Источник: [lmx_sobol.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-28) · [Адаптер LMX: random.lm2:3349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3349) · [sobol_c99.c:28374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28374) · [sobol_c99.c:28376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28376) · [sobol_c99.c:28372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28372) · [sobol_c99.c:28378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28378)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_336debb95638c716"></a>
## `lmx_sobol_tau_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | [in] Spatial dimension. Полезные ответы получаются только для значений от 1 до 13. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_tau_sobol ( int dim_num )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_tau_sobol`](../random.lm2#L3276):**

```lm2
random\sobol\lmx_sobol_tau_sobol(input_dim_num)
```

**Реализация C:** [sobol_c99.c:28398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28398)

Источник: [lmx_sobol.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=ru#line-30) · [Адаптер LMX: random.lm2:3271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3271) · [sobol_c99.c:28468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28468)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)
