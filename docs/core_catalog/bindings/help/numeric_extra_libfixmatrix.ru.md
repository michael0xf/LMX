# numeric_extra:libfixmatrix — справка по методам

Закреплённая версия исходников: `snapshot a8d583e4fe1f`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `v2d_dot`

Запишем векторы (1, 2) и (3, 4) в формате Q16.16. Для каждой координаты её целое представление в 65536 раз больше значения.

```lm2
DotProduct:
    const: @math\linear\libfixmatrix\v2d: first
    const: @math\linear\libfixmatrix\v2d: second
    return: math\linear\libfixmatrix\fix16_t
    run:
        return: math\linear\libfixmatrix\v2d_dot(first second)
```

Скалярное произведение равно 1 × 3 + 2 × 4, то есть 11. В том же формате результат записывается как 720896.

[`v2d_dot`](#method-capi_0200870c1a405c7c)

## Практические примеры

- [Масштабирование точки матрицей](#scenario-more_science_fixed_matrix_scale)

## Примеры вызовов

[`fa16_norm`](#worked-capi_c894517d45a4f507) · [`mf16_fill`](#worked-capi_d47daf5b099cb261) · [`v2d_norm`](#worked-capi_116d8407d7e2e312)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_b300240bbb38e718"></a>
## `fa16_dot`

Вычисляет скалярное произведение двух векторов размера n. Если происходит переполнение, возвращается fix16_overflow.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @fix16_t` | Вектор с фиксированной точкой и заданным шагом для скалярного произведения или нормы. † |
| `a_stride` | `uint_fast8_t` | Шаг между последовательными элементами соответствующего вектора в элементах fix16_t. † |
| `b` | `const: @fix16_t` | Вектор с фиксированной точкой и заданным шагом для скалярного произведения или нормы. † |
| `b_stride` | `uint_fast8_t` | Шаг между последовательными элементами соответствующего вектора в элементах fix16_t. † |
| `n` | `uint_fast8_t` | Число элементов вектора, участвующих в скалярном произведении или норме. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t fa16_dot ( const fix16_t * a , uint_fast8_t a_stride , const fix16_t * b , uint_fast8_t b_stride , uint_fast8_t n )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fa16_dot`](../math.lm2#L33215):**

```lm2
math\linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
```

**Реализация C — варианты исходников:** [fixarray.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-8) · [fixarray.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-40)

Источник: [fixarray.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-8) · [Адаптер LMX: math.lm2:33199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33199) · [fixarray.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-10) · [Адаптер LMX: math.lm2:33199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33199)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_c894517d45a4f507"></a>
## `fa16_norm`

Вычисляет норму вектора размера n.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @fix16_t` | Вектор с фиксированной точкой и заданным шагом для скалярного произведения или нормы. † |
| `a_stride` | `uint_fast8_t` | Шаг между последовательными элементами соответствующего вектора в элементах fix16_t. † |
| `n` | `uint_fast8_t` | Число элементов вектора, участвующих в скалярном произведении или норме. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t fa16_norm ( const fix16_t * a , uint_fast8_t a_stride , uint_fast8_t n )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fa16_norm`](../math.lm2#L33231):**

```lm2
math\linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
```

<a id="worked-capi_c894517d45a4f507"></a>
**Пример на LMX · `fa16_norm`**

Соберём входные данные для `fa16_norm` в одном описании метода.

```lm2
ReadFa16Norm:
    const: @math\linear\libfixmatrix\fix16_t: a
    uint_fast8_t: a_stride
    uint_fast8_t: n
    return: math\linear\libfixmatrix\fix16_t
    run:
        return: math\linear\libfixmatrix\fa16_norm(a a_stride n)
```

При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет норму вектора

</details>

**Реализация C — варианты исходников:** [fixarray.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-121) · [fixarray.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-161)

Источник: [fixarray.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-120) · [fixarray.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:33220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33220) · [fixarray.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:33220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33220)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_4640c8884ca5e34b"></a>
## `fa16_unalias`

argument function Unalias используют временное storage, если это необходимо (на самом деле это не связано с array, но является общим для fixquat/fixvector/fixmatrix)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@` | Адрес результата, с которым сравниваются исходные указатели на совпадение. † |
| `a` | `@@` | Адрес исходного указателя; он перенаправляется в tmp при совпадении с dest. † |
| `b` | `@@` | Адрес исходного указателя; он перенаправляется в tmp при совпадении с dest. † |
| `tmp` | `@` | Временная память для копии исходного объекта, совпавшего с результатом. † |
| `size` | `uint` | Число копируемых байтов, если исходный объект совпадает с результатом. † |

```c
void fa16_unalias ( void * dest , void * * a , void * * b , void * tmp , unsigned size )
```

**Нативный результат:** `void`.

**Форма вызова [`fa16_unalias`](../math.lm2#L33194):**

```lm2
math\linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
```

**Реализация C:** [fixarray.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-199)

Источник: [fixarray.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:33180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33180) · [fixarray.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-19) · [Адаптер LMX: math.lm2:33180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33180)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_9b5f724e8d4e66de"></a>
## `mf16_add`

Кроме сложения и вычитания разрешены a = dest и b = dest.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи покомпонентной суммы в представлении с фиксированной точкой. † |
| `a` | `const: @mf16` | Левая исходная матрица в упорядоченной матричной операции. † |
| `b` | `const: @mf16` | Правая исходная матрица в упорядоченной матричной операции. † |

```c
void mf16_add ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_add`](../math.lm2#L33318):**

```lm2
math\linear\libfixmatrix\mf16_add(input_dest input_a input_b)
```

**Реализация C:** [fixmatrix.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-162)

Источник: [fixmatrix.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309) · [fixmatrix.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:81 (libfixmatrix: mf16_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)


<a id="method-capi_eeddb47ff9c38534"></a>
## `mf16_cholesky`

Разложение Холецкого симметричной положительно определенной матрицы (квадратный корень матрицы)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи нижнетреугольного множителя Холецкого L, для которого L на transpose(L) равно matrix в представлении с фиксированной точкой. † |
| `matrix` | `const: @mf16` | Симметричная положительно определённая матрица A; её нижний треугольник используется для вычисления множителя Холецкого. † |

```c
void mf16_cholesky ( mf16 * dest , const mf16 * matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_cholesky`](../math.lm2#L33267):**

```lm2
math\linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Находит L так, что L L' = A и L является нижнетреугольным.

Любые отрицательные квадратные корни в вычислениях сводятся к нулю. Если они меньше -0.001, FIXMATRIX_NEGATIVE
, устанавливается flag error. Маленькие отрицательные значения часто вызваны ошибками округления, тогда как большие отрицательные значения указывают на неположительно определенную матрицу.

Матрица не проверяется на симметричность. Используются только значения в левом нижнем треугольнике.

Dest и матрица могут иметь псевдонимы.

*********************** Разложение Холецкого *
************************

</details>

**Реализация C:** [fixmatrix.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-410)

Источник: [fixmatrix.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-406) · [fixmatrix.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258) · [fixmatrix.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:139 (libfixmatrix: mf16_cholesky)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)


<a id="method-capi_8fe3b7524ccf3b09"></a>
## `mf16_div_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи входного значения, делённого на скаляр в представлении с фиксированной точкой. † |
| `matrix` | `const: @mf16` | Исходная матрица с фиксированной точкой для транспонирования или операции со скаляром. † |
| `scalar` | `fix16_t` | Скаляр с фиксированной точкой, на который умножается или делится каждый элемент матрицы. † |

```c
void mf16_div_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_div_s`](../math.lm2#L33296):**

```lm2
math\linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
```

**Реализация C:** [fixmatrix.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-247)

Источник: [fixmatrix.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:91 (libfixmatrix: mf16_div_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288)


<a id="method-capi_d47daf5b099cb261"></a>
## `mf16_fill`

function инициализации. Они ожидают, что количество строк и столбцов будет установлено вызывающим абонентом, все остальное инициализируется function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Матрица с уже заданным числом строк и столбцов; вызов заполняет значения и сбрасывает флаги ошибок. † |
| `value` | `fix16_t` | Число с фиксированной точкой для заполнения всех элементов либо только диагонали в fill_diagonal. † |

```c
void mf16_fill ( mf16 * dest , fix16_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_fill`](../math.lm2#L33245):**

```lm2
math\linear\libfixmatrix\mf16_fill(input_dest input_value)
```

<a id="worked-capi_d47daf5b099cb261"></a>
**Пример на LMX · `mf16_fill`**

Посчитаем вызовы `mf16_fill` при обработке очередного элемента.

```lm2
if: hasItem
    math\linear\libfixmatrix\mf16_fill(dest givenValue)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

<details>
<summary>Подробности из документации библиотеки</summary>

Заполните все записи одинаковым значением и очистите статус ошибки.

************************* function инициализации *
**************************

</details>

**Реализация C:** [fixmatrix.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-8)

Источник: [fixmatrix.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-4) · [fixmatrix.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236) · [fixmatrix.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:66 (libfixmatrix: mf16_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236)


<a id="method-capi_815efb4ef6d87d4e"></a>
## `mf16_fill_diagonal`

Заполните диагональные записи заданным значением, а все остальное нулями и очистите статус ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Матрица с уже заданным числом строк и столбцов; вызов заполняет значения и сбрасывает флаги ошибок. † |
| `value` | `fix16_t` | Число с фиксированной точкой для заполнения всех элементов либо только диагонали в fill_diagonal. † |

```c
void mf16_fill_diagonal ( mf16 * dest , fix16_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_fill_diagonal`](../math.lm2#L33253):**

```lm2
math\linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
```

**Реализация C:** [fixmatrix.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-22)

Источник: [fixmatrix.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236) · [fixmatrix.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:69 (libfixmatrix: mf16_fill_diagonal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236)


<a id="method-capi_dabeddf574585582"></a>
## `mf16_invert_lt`

Матричное обращение матрицы путем ее нижнетреугольного разложения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи обратной A по нижнетреугольному множителю L, где A = L на transpose(L) в представлении с фиксированной точкой. † |
| `matrix` | `const: @mf16` | Нижнетреугольный множитель L, полученный разложением Холецкого A = L на transpose(L). † |

```c
void mf16_invert_lt ( mf16 * dest , const mf16 * matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_invert_lt`](../math.lm2#L33276):**

```lm2
math\linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Находит inv(A) через L, так что A inv(A) = I и I — единичная матрица, а L — нижняя треугольная матрица, такая что L L' = A.

Требуемую нижнюю треугольную матрицу можно получить с помощью mf16_cholesky().

Матрица не проверяется на симметричность. Используются только значения в левом нижнем треугольнике.

Dest и матрица могут иметь псевдонимы.

******************************** Нижнетреугольная обратная матрица *
********************************

</details>

**Реализация C:** [fixmatrix.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-488)

Источник: [fixmatrix.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-484) · [fixmatrix.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-141) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258) · [fixmatrix.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:152 (libfixmatrix: mf16_invert_lt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)


<a id="method-capi_6cf9b89544559a6a"></a>
## `mf16_mul`

Операции между двумя матрицами

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи упорядоченного произведения в представлении с фиксированной точкой. † |
| `a` | `const: @mf16` | Левая исходная матрица в упорядоченной матричной операции. † |
| `b` | `const: @mf16` | Правая исходная матрица в упорядоченной матричной операции. † |

```c
void mf16_mul ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_mul`](../math.lm2#L33326):**

```lm2
math\linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

****************************** Операции между матрицами 2 *
*******************************

</details>

**Реализация C:** [fixmatrix.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-39)

Источник: [fixmatrix.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-35) · [fixmatrix.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309) · [fixmatrix.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:72 (libfixmatrix: mf16_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

<a id="scenario-more_science_fixed_matrix_scale"></a>
**Масштабирование точки матрицей**

Матрица diag(2,3) масштабирует две координаты независимо. Умножим её на столбец [4,5] в формате фиксированной точки Q16.16.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"
include: "../bindings/extensions/numeric_extra_libfixmath.lm2"

FixedMatrixScale:
    return: int
    run:
        math\linear\libfixmatrix\mf16: a
        math\linear\libfixmatrix\mf16: b
        math\linear\libfixmatrix\mf16: out
        Standard\memset(@a 0 sizeof(a))
        Standard\memset(@b 0 sizeof(b))
        Standard\memset(@out 0 sizeof(out))
        a\rows := 2
        a\columns := 2
        b\rows := 2
        b\columns := 1
        a\data[0][0] := 2 * LibFixMathNative\one()
        a\data[1][1] := 3 * LibFixMathNative\one()
        b\data[0][0] := 4 * LibFixMathNative\one()
        b\data[1][0] := 5 * LibFixMathNative\one()
        math\linear\mf16_mul(@out @a @b)
        Standard\assert(out\rows = 2 && out\columns = 1 && out\errors = 0)
        Standard\assert(out\data[0][0] = 8 * LibFixMathNative\one() && out\data[1][0] = 15 * LibFixMathNative\one())
        Standard\puts("Q16.16 matrix result = [8, 15]; shape = 2x1")
        return: 0
```

Результат — столбец [8,15] размером 2×1. Проверим также отсутствие флагов переполнения и несовместимых размеров.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_1b658dde67f7005f"></a>
## `mf16_mul_at`

Умножить транспонирование at на b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи произведения transpose(at) на b в представлении с фиксированной точкой. † |
| `at` | `const: @mf16` | Матрица, транспонируемая перед умножением на b. † |
| `b` | `const: @mf16` | Правая исходная матрица в упорядоченной матричной операции. † |

```c
void mf16_mul_at ( mf16 * dest , const mf16 * at , const mf16 * b )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_mul_at`](../math.lm2#L33359):**

```lm2
math\linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
```

**Реализация C:** [fixmatrix.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-71)

Источник: [fixmatrix.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-70) · [fixmatrix.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:33350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33350) · [fixmatrix.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:33350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33350)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:75 (libfixmatrix: mf16_mul_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:33350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33350)


<a id="method-capi_e750a3b914e05c59"></a>
## `mf16_mul_bt`

Умножьте a с транспонированием bt

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи произведения a на transpose(bt) в представлении с фиксированной точкой. † |
| `a` | `const: @mf16` | Левая исходная матрица в упорядоченной матричной операции. † |
| `bt` | `const: @mf16` | Матрица, транспонируемая перед умножением слева на a. † |

```c
void mf16_mul_bt ( mf16 * dest , const mf16 * a , const mf16 * bt )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_mul_bt`](../math.lm2#L33346):**

```lm2
math\linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
```

**Реализация C:** [fixmatrix.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-102)

Источник: [fixmatrix.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:33337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33337) · [fixmatrix.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:33337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33337)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:78 (libfixmatrix: mf16_mul_bt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:33337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33337)


<a id="method-capi_8b99ed3c63cc877c"></a>
## `mf16_mul_s`

Операции над матрицей и скалярной матрицей и псевдонимом dest.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи входного значения, умноженного на скаляр в представлении с фиксированной точкой. † |
| `matrix` | `const: @mf16` | Исходная матрица с фиксированной точкой для транспонирования или операции со скаляром. † |
| `scalar` | `fix16_t` | Скаляр с фиксированной точкой, на который умножается или делится каждый элемент матрицы. † |

```c
void mf16_mul_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_mul_s`](../math.lm2#L33304):**

```lm2
math\linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
```

**Реализация C:** [fixmatrix.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-242)

Источник: [fixmatrix.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288) · [fixmatrix.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:90 (libfixmatrix: mf16_mul_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288)


<a id="method-capi_430c6b6cd34a0b11"></a>
## `mf16_qr_decomposition`

QR-разложение матрицы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mf16` | Выходной ортогональный множитель Q разложения QR. † |
| `r` | `@mf16` | Выходной верхнетреугольный множитель R разложения QR. † |
| `matrix` | `const: @mf16` | Входная матрица A для разложения в произведение Q на R. † |
| `reorthogonalize` | `int` | Число дополнительных итераций ортогонализации для повышения численной точности. † |

```c
void mf16_qr_decomposition ( mf16 * q , mf16 * r , const mf16 * matrix , int reorthogonalize )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_qr_decomposition`](../math.lm2#L33406):**

```lm2
math\linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Находит Q и R так, что QR = A, Q является ортогональным, а R является верхнетреугольным.

Эта function не поддерживает матрицы с недостаточным рангом.
Если Rank(A) < cols(A), устанавливается FIXMATRIX_SINGULAR.

Поддерживаются переопределенные системы строк (A) > столбцов (A).
Для них возвращается факторизация 'economy', где q не является квадратным. mf16_solve затем вернет решение по методу наименьших квадратов.

Указание реортогонализации > 0 увеличивает количество итераций и повышает точность результатов. Реортогонализация = 0 — самый быстрый метод, который обычно дает ошибку округления 0.1-0.5%. Значения >1 редко повышают точность.

В mf16_qr_decomposition q и матрица или, альтернативно, r и матрица могут быть псевдонимами, т.е. указывать на одну и ту же ячейку memory.

</details>

**Реализация C:** [fixmatrix.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-282)

Источник: [fixmatrix.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:33395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33395) · [fixmatrix.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:33395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33395)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:112 (libfixmatrix: mf16_qr_decomposition)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:33395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33395)


<a id="method-capi_3ad3cbe1f15c479f"></a>
## `mf16_solve`

Решение системы линейных уравнений Ax = b или, что то же самое, левого деления A\b с использованием QR-разложения. Матрица — это b, а x сохраняется в dest. Dest может иметь псевдоним с матрицей или q, но не с r. матрица может иметь несколько столбцов, которые затем решаются независимо. Если вы действительно хотите и думаете, что инвертировать матрицы — это хорошая идея, вы можете сделать это, передав идентификационную матрицу как 'matrix'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Решение x либо решение методом наименьших квадратов для переопределённой системы. † |
| `q` | `const: @mf16` | Ранее вычисленный множитель Q или R матрицы коэффициентов A. † |
| `r` | `const: @mf16` | Ранее вычисленный множитель Q или R матрицы коэффициентов A. † |
| `matrix` | `const: @mf16` | Правая часть b системы A*x=b; несколько столбцов задают независимые правые части. † |

```c
void mf16_solve ( mf16 * dest , const mf16 * q , const mf16 * r , const mf16 * matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_solve`](../math.lm2#L33378):**

```lm2
math\linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
```

**Реализация C:** [fixmatrix.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-352)

Источник: [fixmatrix.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:33364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33364) · [fixmatrix.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:33364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33364)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:123 (libfixmatrix: mf16_solve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:33364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33364)


<a id="method-capi_8efd1b3e777d52e6"></a>
## `mf16_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи упорядоченной покомпонентной разности в представлении с фиксированной точкой. † |
| `a` | `const: @mf16` | Левая исходная матрица в упорядоченной матричной операции. † |
| `b` | `const: @mf16` | Правая исходная матрица в упорядоченной матричной операции. † |

```c
void mf16_sub ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_sub`](../math.lm2#L33333):**

```lm2
math\linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
```

**Реализация C:** [fixmatrix.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-167)

Источник: [fixmatrix.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:82 (libfixmatrix: mf16_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)


<a id="method-capi_19748d40ecea5ec3"></a>
## `mf16_transpose`

Операции с одной матрицей и псевдонимом dest can.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи транспонированной матрицы в представлении с фиксированной точкой. † |
| `matrix` | `const: @mf16` | Исходная матрица с фиксированной точкой для транспонирования или операции со скаляром. † |

```c
void mf16_transpose ( mf16 * dest , const mf16 * matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_transpose`](../math.lm2#L33283):**

```lm2
math\linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

****************************** Операции над одной матрицей *
*******************************

</details>

**Реализация C:** [fixmatrix.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-176)

Источник: [fixmatrix.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-172) · [fixmatrix.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258) · [fixmatrix.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:86 (libfixmatrix: mf16_transpose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)


<a id="method-capi_53fa2f5972d1b2e0"></a>
## `print_fix16_t`

Все function print_*() имеют интерфейс, аналогичный fprintf().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `value` | `fix16_t` | Число с фиксированной точкой для вывода десятичным текстом. † |
| `width` | `uint_fast8_t` | Требуемая ширина поля вывода. † |
| `decimals` | `uint_fast8_t` | Число десятичных знаков после точки для вывода. † |

```c
void print_fix16_t ( FILE * stream , fix16_t value , uint_fast8_t width , uint_fast8_t decimals )
```

**Нативный результат:** `void`.

**Форма вызова [`print_fix16_t`](../math.lm2#L33131):**

```lm2
math\linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
```

**Реализация C:** [fixstring.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-4)

Источник: [fixstring.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-13) · [Адаптер LMX: math.lm2:33120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33120) · [fixstring.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:33120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33120)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_a489ae06ca7ad3c9"></a>
## `print_mf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `matrix` | `const: @mf16` | Матрица, кватернион или вектор с фиксированной точкой, числовые компоненты которых выводятся. † |

```c
void print_mf16 ( FILE * stream , const mf16 * matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`print_mf16`](../math.lm2#L33142):**

```lm2
math\linear\libfixmatrix\print_mf16(input_stream input_matrix)
```

**Реализация C:** [fixstring.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-20)

Источник: [fixstring.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:33136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_2025b4c3e6e2cbd4"></a>
## `print_qf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `quat` | `const: @qf16` | Матрица, кватернион или вектор с фиксированной точкой, числовые компоненты которых выводятся. † |

```c
void print_qf16 ( FILE * stream , const qf16 * quat )
```

**Нативный результат:** `void`.

**Форма вызова [`print_qf16`](../math.lm2#L33153):**

```lm2
math\linear\libfixmatrix\print_qf16(input_stream input_quat)
```

**Реализация C:** [fixstring.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-40)

Источник: [fixstring.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:33147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33147)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_c621a06c648f2082"></a>
## `print_v2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `vector` | `const: @v2d` | Матрица, кватернион или вектор с фиксированной точкой, числовые компоненты которых выводятся. † |

```c
void print_v2d ( FILE * stream , const v2d * vector )
```

**Нативный результат:** `void`.

**Форма вызова [`print_v2d`](../math.lm2#L33164):**

```lm2
math\linear\libfixmatrix\print_v2d(input_stream input_vector)
```

**Реализация C:** [fixstring.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-63)

Источник: [fixstring.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-19) · [Адаптер LMX: math.lm2:33158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33158)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_e8fd47bd9eae80d1"></a>
## `print_v3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `vector` | `const: @v3d` | Матрица, кватернион или вектор с фиксированной точкой, числовые компоненты которых выводятся. † |

```c
void print_v3d ( FILE * stream , const v3d * vector )
```

**Нативный результат:** `void`.

**Форма вызова [`print_v3d`](../math.lm2#L33175):**

```lm2
math\linear\libfixmatrix\print_v3d(input_stream input_vector)
```

**Реализация C:** [fixstring.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-52)

Источник: [fixstring.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:33169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33169)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_7e5420bcffd72436"></a>
## `qf16_add`

Добавьте два кватерниона, dest = q + r

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи покомпонентной суммы в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |
| `r` | `const: @qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |

```c
void qf16_add ( qf16 * dest , const qf16 * q , const qf16 * r )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_add`](../math.lm2#L33476):**

```lm2
math\linear\libfixmatrix\qf16_add(input_dest input_q input_r)
```

**Реализация C:** [fixquat.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-25)

Источник: [fixquat.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33465) · [fixquat.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33465)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:24 (libfixmatrix: qf16_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33465)


<a id="method-capi_2449dd299436a853"></a>
## `qf16_avg`

Средневзвешенное значение двух кватернионов. Думайте об этом как q = w * q1 + (1 - w) * q2, но внутренний алгоритм учитывает отношения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи взвешенного среднего ориентаций q1 и q2 в представлении с фиксированной точкой. † |
| `q1` | `const: @qf16` | Первый или второй кватернион ориентации для усреднения. † |
| `q2` | `const: @qf16` | Первый или второй кватернион ориентации для усреднения. † |
| `weight` | `fix16_t` | Вес q1; q2 получает дополнительный вес один минус weight. † |

```c
void qf16_avg ( qf16 * dest , const qf16 * q1 , const qf16 * q2 , fix16_t weight )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_avg`](../math.lm2#L33503):**

```lm2
math\linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Средневзвешенное значение См. http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf.

</details>

**Реализация C:** [fixquat.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-89)

Источник: [fixquat.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-87) · [fixquat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:33491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33491) · [fixquat.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:33491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33491)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:46 (libfixmatrix: qf16_avg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:33491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33491)


<a id="method-capi_424ff4a7a943b459"></a>
## `qf16_conj`

Сопряженное кватерниона

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи сопряжённого кватерниона в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

```c
void qf16_conj ( qf16 * dest , const qf16 * q )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_conj`](../math.lm2#L33418):**

```lm2
math\linear\libfixmatrix\qf16_conj(input_dest input_q)
```

**Реализация C:** [fixquat.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-5)

Источник: [fixquat.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-4) · [fixquat.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33411) · [fixquat.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33411)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:18 (libfixmatrix: qf16_conj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33411)


<a id="method-capi_0d7ed99fafeb573e"></a>
## `qf16_div_s`

Разделить кватернион на скаляр

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи входного значения, делённого на скаляр в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |
| `s` | `fix16_t` | Скаляр с фиксированной точкой для умножения или деления каждой компоненты кватерниона. † |

```c
void qf16_div_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_div_s`](../math.lm2#L33452):**

```lm2
math\linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
```

**Реализация C:** [fixquat.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-43)

Источник: [fixquat.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-42) · [fixquat.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33443) · [fixquat.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33443)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:30 (libfixmatrix: qf16_div_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33443)


<a id="method-capi_b8b10c164bbc214e"></a>
## `qf16_dot`

Скалярное произведение двух кватернионов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: @qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |
| `r` | `const: @qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t qf16_dot ( const qf16 * q , const qf16 * r )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`qf16_dot`](../math.lm2#L33715):**

```lm2
math\linear\libfixmatrix\qf16_dot(input_q input_r)
```

**Реализация C:** [fixquat.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-51)

Источник: [fixquat.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:33705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33705) · [fixquat.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:33705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33705)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:33 (libfixmatrix: qf16_dot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:33705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33705)


<a id="method-capi_46412928403c9f3d"></a>
## `qf16_from_axis_angle`

Единичный кватернион от оси и угла. Ось должна иметь единичную длину и угол в радианах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи единичного кватерниона по оси и углу в представлении с фиксированной точкой. † |
| `axis` | `const: @v3d` | Ось вращения единичной длины. † |
| `angle` | `fix16_t` | Угол вращения в радианах в формате фиксированной точки. † |

```c
void qf16_from_axis_angle ( qf16 * dest , const v3d * axis , fix16_t angle )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_from_axis_angle`](../math.lm2#L33518):**

```lm2
math\linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
```

**Реализация C:** [fixquat.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-112)

Источник: [fixquat.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:33508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33508) · [fixquat.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:33508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33508)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:50 (libfixmatrix: qf16_from_axis_angle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:33508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33508)


<a id="method-capi_caf67d397fb6d1ba"></a>
## `qf16_from_v3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@qf16` | Кватернион для объединения скаляра a и вектора v. † |
| `v` | `const: @v3d` | Вектор, задающий три мнимые компоненты кватерниона. † |
| `a` | `fix16_t` | Вещественная компонента кватерниона, заданная отдельно от векторной части. † |

```c
static inline void qf16_from_v3d ( qf16 * q , const v3d * v , fix16_t a )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_from_v3d`](../math.lm2#L33530):**

```lm2
math\linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
```

**Реализация в заголовке:** [fixquat.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:33522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

Источник: [fixquat.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:33522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:58 (libfixmatrix: qf16_from_v3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:33522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)


<a id="method-capi_8ec9bb6f01782916"></a>
## `qf16_mul`

Умножьте два кватерниона, dest = q * r.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи упорядоченного произведения в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |
| `r` | `const: @qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |

```c
void qf16_mul ( qf16 * dest , const qf16 * q , const qf16 * r )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_mul`](../math.lm2#L33486):**

```lm2
math\linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Умножьте два кватерниона, dest = a * b.

</details>

**Реализация C:** [fixquat.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-14)

Источник: [fixquat.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-13) · [fixquat.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33465) · [fixquat.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33465)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:21 (libfixmatrix: qf16_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33465)


<a id="method-capi_7c4add17fbb1e0a8"></a>
## `qf16_mul_s`

Умножить кватернион на скаляр

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи входного значения, умноженного на скаляр в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |
| `s` | `fix16_t` | Скаляр с фиксированной точкой для умножения или деления каждой компоненты кватерниона. † |

```c
void qf16_mul_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_mul_s`](../math.lm2#L33460):**

```lm2
math\linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
```

**Реализация C:** [fixquat.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-34)

Источник: [fixquat.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-33) · [fixquat.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33443) · [fixquat.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33443)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:27 (libfixmatrix: qf16_mul_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33443)


<a id="method-capi_5ca2106055515a97"></a>
## `qf16_norm`

Кватернионная норма

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t qf16_norm ( const qf16 * q )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`qf16_norm`](../math.lm2#L33701):**

```lm2
math\linear\libfixmatrix\qf16_norm(input_q)
```

**Реализация C:** [fixquat.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-57)

Источник: [fixquat.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-56) · [fixquat.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:33695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33695) · [fixquat.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:33695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33695)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:36 (libfixmatrix: qf16_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:33695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33695)


<a id="method-capi_ab3d6b934ae953d0"></a>
## `qf16_normalize`

Нормализовать кватернион

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи входного направления единичной длины в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

```c
void qf16_normalize ( qf16 * dest , const qf16 * q )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_normalize`](../math.lm2#L33425):**

```lm2
math\linear\libfixmatrix\qf16_normalize(input_dest input_q)
```

**Реализация C:** [fixquat.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-63)

Источник: [fixquat.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-62) · [fixquat.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33411) · [fixquat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33411)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:39 (libfixmatrix: qf16_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33411)


<a id="method-capi_f7e0c40787bdfe37"></a>
## `qf16_pow`

Степень кватерниона (возведение в степень)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи кватерниона в степени power в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |
| `power` | `fix16_t` | Показатель степени для входного кватерниона. † |

```c
void qf16_pow ( qf16 * dest , const qf16 * q , fix16_t power )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_pow`](../math.lm2#L33439):**

```lm2
math\linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Кватернионная мощность

</details>

**Реализация C:** [fixquat.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-69)

Источник: [fixquat.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-68) · [fixquat.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:33430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33430) · [fixquat.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:33430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33430)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:42 (libfixmatrix: qf16_pow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:33430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33430)


<a id="method-capi_adf80ad7aeb7cb19"></a>
## `qf16_rotate`

Поворот вектора с помощью кватерниона

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи повёрнутого вектора в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |
| `v` | `const: @v3d` | Трёхмерный вектор для поворота кватернионом q. † |

```c
void qf16_rotate ( v3d * dest , const qf16 * q , const v3d * v )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_rotate`](../math.lm2#L33620):**

```lm2
math\linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
```

**Реализация C:** [fixquat.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-142)

Источник: [fixquat.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:33611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33611) · [fixquat.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:33611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33611)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:56 (libfixmatrix: qf16_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:33611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33611)


<a id="method-capi_e895db2fac699dbc"></a>
## `qf16_to_matrix`

Единичный кватернион к матрице вращения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи матрицы поворота, заданного q в представлении с фиксированной точкой. † |
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

```c
void qf16_to_matrix ( mf16 * dest , const qf16 * q )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_to_matrix`](../math.lm2#L33390):**

```lm2
math\linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
```

**Реализация C:** [fixquat.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-124)

Источник: [fixquat.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-123) · [fixquat.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:33383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33383) · [fixquat.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:33383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33383)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:53 (libfixmatrix: qf16_to_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:33383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33383)


<a id="method-capi_0080df7c5e529414"></a>
## `qf16_to_v3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@v3d` | Вектор для записи мнимых компонент b,c,d кватерниона q. † |
| `q` | `const: @qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

```c
static inline void qf16_to_v3d ( v3d * v , const qf16 * q )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_to_v3d`](../math.lm2#L33606):**

```lm2
math\linear\libfixmatrix\qf16_to_v3d(input_v input_q)
```

**Реализация в заголовке:** [fixquat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:33600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33600)

Источник: [fixquat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:33600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33600)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:66 (libfixmatrix: qf16_to_v3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:33600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33600)


<a id="method-capi_bb07c74937b31e4f"></a>
## `v2d_add`

Основная арифметика

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи покомпонентной суммы в представлении с фиксированной точкой. † |
| `a` | `const: @v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `const: @v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v2d_add ( v2d * dest , const v2d * a , const v2d * b )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_add`](../math.lm2#L33588):**

```lm2
math\linear\libfixmatrix\v2d_add(input_dest input_a input_b)
```

**Реализация C:** [fixvector2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-5)

Источник: [fixvector2d.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-4) · [fixvector2d.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-13) · [Адаптер LMX: math.lm2:33579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33579) · [fixvector2d.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:33579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33579)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_fd8c7329fd804b48"></a>
## `v2d_div_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи входного значения, делённого на скаляр в представлении с фиксированной точкой. † |
| `a` | `const: @v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `b` | `fix16_t` | Скаляр, на который умножается или делится вектор a. † |

```c
void v2d_div_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_div_s`](../math.lm2#L33567):**

```lm2
math\linear\libfixmatrix\v2d_div_s(input_dest input_a input_b)
```

**Реализация C:** [fixvector2d.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-23)

Источник: [fixvector2d.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:33559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33559)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_0200870c1a405c7c"></a>
## `v2d_dot`

Скалярное произведение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `const: @v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t v2d_dot ( const v2d * a , const v2d * b )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`v2d_dot`](../math.lm2#L33738):**

```lm2
math\linear\libfixmatrix\v2d_dot(input_a input_b)
```

**Реализация C:** [fixvector2d.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-41)

Источник: [fixvector2d.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-40) · [fixvector2d.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:33730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33730) · [fixvector2d.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:33730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33730)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_cabe3f5691f8419f"></a>
## `v2d_mul_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи входного значения, умноженного на скаляр в представлении с фиксированной точкой. † |
| `a` | `const: @v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `b` | `fix16_t` | Скаляр, на который умножается или делится вектор a. † |

```c
void v2d_mul_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_mul_s`](../math.lm2#L33574):**

```lm2
math\linear\libfixmatrix\v2d_mul_s(input_dest input_a input_b)
```

**Реализация C:** [fixvector2d.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-17)

Источник: [fixvector2d.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:33559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33559)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_116d8407d7e2e312"></a>
## `v2d_norm`

Норма

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t v2d_norm ( const v2d * a )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`v2d_norm`](../math.lm2#L33726):**

```lm2
math\linear\libfixmatrix\v2d_norm(input_a)
```

<a id="worked-capi_116d8407d7e2e312"></a>
**Пример на LMX · `v2d_norm`**

Соберём входные данные для `v2d_norm` в одном описании метода.

```lm2
ReadV2dNorm:
    const: @math\linear\libfixmatrix\v2d: a
    return: math\linear\libfixmatrix\fix16_t
    run:
        return: math\linear\libfixmatrix\v2d_norm(a)
```

При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [fixvector2d.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-30)

Источник: [fixvector2d.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-29) · [fixvector2d.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-19) · [Адаптер LMX: math.lm2:33720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33720) · [fixvector2d.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:33720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33720)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_acaedb4ac69e43da"></a>
## `v2d_normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи входного направления единичной длины в представлении с фиксированной точкой. † |
| `a` | `const: @v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |

```c
void v2d_normalize ( v2d * dest , const v2d * a )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_normalize`](../math.lm2#L33541):**

```lm2
math\linear\libfixmatrix\v2d_normalize(input_dest input_a)
```

**Реализация C:** [fixvector2d.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-35)

Источник: [fixvector2d.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:33535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33535)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_8e0f0da3ab9f40da"></a>
## `v2d_rotate`

Вращение (положительное направление = против часовой стрелки, угол в радианах)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи повёрнутого вектора в представлении с фиксированной точкой. † |
| `a` | `const: @v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `angle` | `fix16_t` | Угол вращения в радианах в формате фиксированной точки. † |

```c
void v2d_rotate ( v2d * dest , const v2d * a , fix16_t angle )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_rotate`](../math.lm2#L33555):**

```lm2
math\linear\libfixmatrix\v2d_rotate(input_dest input_a input_angle)
```

**Реализация C:** [fixvector2d.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-47)

Источник: [fixvector2d.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-46) · [fixvector2d.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:33546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33546) · [fixvector2d.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:33546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33546)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_5c8c60e05182f6b8"></a>
## `v2d_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи упорядоченной покомпонентной разности в представлении с фиксированной точкой. † |
| `a` | `const: @v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `const: @v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v2d_sub ( v2d * dest , const v2d * a , const v2d * b )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_sub`](../math.lm2#L33595):**

```lm2
math\linear\libfixmatrix\v2d_sub(input_dest input_a input_b)
```

**Реализация C:** [fixvector2d.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-11)

Источник: [fixvector2d.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:33579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33579)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_001a2a64d8f1e3ef"></a>
## `v3d_add`

Основная арифметика

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи покомпонентной суммы в представлении с фиксированной точкой. † |
| `a` | `const: @v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `const: @v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v3d_add ( v3d * dest , const v3d * a , const v3d * b )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_add`](../math.lm2#L33665):**

```lm2
math\linear\libfixmatrix\v3d_add(input_dest input_a input_b)
```

**Реализация C:** [fixvector3d.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-4)

Источник: [fixvector3d.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33656) · [fixvector3d.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33656)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixvector3d.h:15 (libfixmatrix: v3d_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33656)


<a id="method-capi_b0f9f67632c9f374"></a>
## `v3d_cross`

Перекрестное произведение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи векторного произведения a и b в представлении с фиксированной точкой. † |
| `a` | `const: @v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `const: @v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v3d_cross ( v3d * dest , const v3d * a , const v3d * b )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_cross`](../math.lm2#L33673):**

```lm2
math\linear\libfixmatrix\v3d_cross(input_dest input_a input_b)
```

**Реализация C:** [fixvector3d.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-50)

Источник: [fixvector3d.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-49) · [fixvector3d.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33656) · [fixvector3d.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-28) · [Адаптер LMX: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33656)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixvector3d.h:28 (libfixmatrix: v3d_cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-28) · [Адаптер LMX: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33656)


<a id="method-capi_ad09d934997d9760"></a>
## `v3d_div_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи входного значения, делённого на скаляр в представлении с фиксированной точкой. † |
| `a` | `const: @v3d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `b` | `fix16_t` | Скаляр, на который умножается или делится вектор a. † |

```c
void v3d_div_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_div_s`](../math.lm2#L33644):**

```lm2
math\linear\libfixmatrix\v3d_div_s(input_dest input_a input_b)
```

**Реализация C:** [fixvector3d.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-25)

Источник: [fixvector3d.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:33636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33636)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixvector3d.h:18 (libfixmatrix: v3d_div_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:33636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33636)


<a id="method-capi_d2a7f51042d2c690"></a>
## `v3d_dot`

Скалярное произведение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `const: @v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t v3d_dot ( const v3d * a , const v3d * b )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`v3d_dot`](../math.lm2#L33761):**

```lm2
math\linear\libfixmatrix\v3d_dot(input_a input_b)
```

**Реализация C:** [fixvector3d.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-44)

Источник: [fixvector3d.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-43) · [fixvector3d.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:33753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33753) · [fixvector3d.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:33753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33753)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixvector3d.h:25 (libfixmatrix: v3d_dot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:33753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33753)


<a id="method-capi_2eca95d81c0327c1"></a>
## `v3d_mul_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи входного значения, умноженного на скаляр в представлении с фиксированной точкой. † |
| `a` | `const: @v3d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `b` | `fix16_t` | Скаляр, на который умножается или делится вектор a. † |

```c
void v3d_mul_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_mul_s`](../math.lm2#L33651):**

```lm2
math\linear\libfixmatrix\v3d_mul_s(input_dest input_a input_b)
```

**Реализация C:** [fixvector3d.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-18)

Источник: [fixvector3d.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:33636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33636)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixvector3d.h:17 (libfixmatrix: v3d_mul_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:33636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33636)


<a id="method-capi_b0bf8822bf94a129"></a>
## `v3d_norm`

Норма

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @v3d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t v3d_norm ( const v3d * a )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`v3d_norm`](../math.lm2#L33749):**

```lm2
math\linear\libfixmatrix\v3d_norm(input_a)
```

**Реализация C:** [fixvector3d.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-33)

Источник: [fixvector3d.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-32) · [fixvector3d.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33743) · [fixvector3d.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33743)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixvector3d.h:21 (libfixmatrix: v3d_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33743)


<a id="method-capi_41ba0c60e8b9e45e"></a>
## `v3d_normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи входного направления единичной длины в представлении с фиксированной точкой. † |
| `a` | `const: @v3d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |

```c
void v3d_normalize ( v3d * dest , const v3d * a )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_normalize`](../math.lm2#L33631):**

```lm2
math\linear\libfixmatrix\v3d_normalize(input_dest input_a)
```

**Реализация C:** [fixvector3d.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-38)

Источник: [fixvector3d.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:33625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33625)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixvector3d.h:22 (libfixmatrix: v3d_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:33625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33625)


<a id="method-capi_9674cd49e2002f6a"></a>
## `v3d_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи упорядоченной покомпонентной разности в представлении с фиксированной точкой. † |
| `a` | `const: @v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `const: @v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v3d_sub ( v3d * dest , const v3d * a , const v3d * b )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_sub`](../math.lm2#L33680):**

```lm2
math\linear\libfixmatrix\v3d_sub(input_dest input_a input_b)
```

**Реализация C:** [fixvector3d.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-11)

Источник: [fixvector3d.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33656)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixvector3d.h:16 (libfixmatrix: v3d_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33656)
