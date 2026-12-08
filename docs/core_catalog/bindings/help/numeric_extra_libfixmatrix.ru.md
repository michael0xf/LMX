# numeric_extra:libfixmatrix — справка по методам

Закреплённая версия исходников: `snapshot a8d583e4fe1f`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_b300240bbb38e718"></a>
## `fa16_dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_fix16_t` | Вектор с фиксированной точкой и заданным шагом для скалярного произведения или нормы. † |
| `a_stride` | `uint_fast8_t` | Шаг между последовательными элементами соответствующего вектора в элементах fix16_t. † |
| `b` | `@const_fix16_t` | Вектор с фиксированной точкой и заданным шагом для скалярного произведения или нормы. † |
| `b_stride` | `uint_fast8_t` | Шаг между последовательными элементами соответствующего вектора в элементах fix16_t. † |
| `n` | `uint_fast8_t` | Число элементов вектора, участвующих в скалярном произведении или норме. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t fa16_dot ( const fix16_t * a , uint_fast8_t a_stride , const fix16_t * b , uint_fast8_t b_stride , uint_fast8_t n )
```

Вычисляет скалярное произведение двух векторов размера n. Если происходит переполнение, возвращается fix16_overflow.

**Нативный результат:** `fix16_t`.

**Форма вызова [`fa16_dot`](../math.lm2#L33532):**

```lm2
math\linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fixarray.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-8) · [fixarray.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-40)

Источник: [fixarray.h:8](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L8) · [fixarray.h:10](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L10)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_c894517d45a4f507"></a>
## `fa16_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_fix16_t` | Вектор с фиксированной точкой и заданным шагом для скалярного произведения или нормы. † |
| `a_stride` | `uint_fast8_t` | Шаг между последовательными элементами соответствующего вектора в элементах fix16_t. † |
| `n` | `uint_fast8_t` | Число элементов вектора, участвующих в скалярном произведении или норме. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t fa16_norm ( const fix16_t * a , uint_fast8_t a_stride , uint_fast8_t n )
```

Вычисляет норму вектора размера n.

Вычисляет норму вектора

**Нативный результат:** `fix16_t`.

**Форма вызова [`fa16_norm`](../math.lm2#L33547):**

```lm2
math\linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [fixarray.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-121) · [fixarray.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-161)

Источник: [fixarray.c:120](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.c#L120) · [fixarray.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L14) · [fixarray.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_4640c8884ca5e34b"></a>
## `fa16_unalias`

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

argument function Unalias используют временное storage, если это необходимо (на самом деле это не связано с array, но является общим для fixquat/fixvector/fixmatrix)

**Нативный результат:** `void`.

**Форма вызова [`fa16_unalias`](../math.lm2#L33513):**

```lm2
math\linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixarray.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-199)

Источник: [fixarray.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L17) · [fixarray.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_9b5f724e8d4e66de"></a>
## `mf16_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи покомпонентной суммы в представлении с фиксированной точкой. † |
| `a` | `@const_mf16` | Левая исходная матрица в упорядоченной матричной операции. † |
| `b` | `@const_mf16` | Правая исходная матрица в упорядоченной матричной операции. † |

```c
void mf16_add ( mf16 * dest , const mf16 * a , const mf16 * b )
```

Кроме сложения и вычитания разрешены a = dest и b = dest.

**Нативный результат:** `void`.

**Форма вызова [`mf16_add`](../math.lm2#L33628):**

```lm2
math\linear\libfixmatrix\mf16_add(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-162)

Источник: [fixmatrix.h:80](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L80) · [fixmatrix.h:81](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)


<a id="method-capi_eeddb47ff9c38534"></a>
## `mf16_cholesky`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи нижнетреугольного множителя Холецкого L, для которого L на transpose(L) равно matrix в представлении с фиксированной точкой. † |
| `matrix` | `@const_mf16` | Симметричная положительно определённая матрица A; её нижний треугольник используется для вычисления множителя Холецкого. † |

```c
void mf16_cholesky ( mf16 * dest , const mf16 * matrix )
```

Разложение Холецкого симметричной положительно определенной матрицы (квадратный корень матрицы)

Находит L так, что L L' = A и L является нижнетреугольным.

Любые отрицательные квадратные корни в вычислениях сводятся к нулю. Если они меньше -0.001, FIXMATRIX_NEGATIVE
, устанавливается flag error. Маленькие отрицательные значения часто вызваны ошибками округления, тогда как большие отрицательные значения указывают на неположительно определенную матрицу.

Матрица не проверяется на симметричность. Используются только значения в левом нижнем треугольнике.

Dest и матрица могут иметь псевдонимы.

*********************** Разложение Холецкого *
************************

**Нативный результат:** `void`.

**Форма вызова [`mf16_cholesky`](../math.lm2#L33579):**

```lm2
math\linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-410)

Источник: [fixmatrix.c:406](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L406) · [fixmatrix.h:125](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L125) · [fixmatrix.h:139](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L139)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_cholesky](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L139)


<a id="method-capi_8fe3b7524ccf3b09"></a>
## `mf16_div_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи входного значения, делённого на скаляр в представлении с фиксированной точкой. † |
| `matrix` | `@const_mf16` | Исходная матрица с фиксированной точкой для транспонирования или операции со скаляром. † |
| `scalar` | `fix16_t` | Скаляр с фиксированной точкой, на который умножается или делится каждый элемент матрицы. † |

```c
void mf16_div_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_div_s`](../math.lm2#L33606):**

```lm2
math\linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-247)

Источник: [fixmatrix.h:91](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)


<a id="method-capi_d47daf5b099cb261"></a>
## `mf16_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Матрица с уже заданным числом строк и столбцов; вызов заполняет значения и сбрасывает флаги ошибок. † |
| `value` | `fix16_t` | Число с фиксированной точкой для заполнения всех элементов либо только диагонали в fill_diagonal. † |

```c
void mf16_fill ( mf16 * dest , fix16_t value )
```

function инициализации. Они ожидают, что количество строк и столбцов будет установлено вызывающим абонентом, все остальное инициализируется function.

Заполните все записи одинаковым значением и очистите статус ошибки.

************************* function инициализации *
**************************

**Нативный результат:** `void`.

**Форма вызова [`mf16_fill`](../math.lm2#L33560):**

```lm2
math\linear\libfixmatrix\mf16_fill(input_dest input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-8)

Источник: [fixmatrix.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L4) · [fixmatrix.h:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L62) · [fixmatrix.h:66](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L66)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_fill](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L66)


<a id="method-capi_815efb4ef6d87d4e"></a>
## `mf16_fill_diagonal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Матрица с уже заданным числом строк и столбцов; вызов заполняет значения и сбрасывает флаги ошибок. † |
| `value` | `fix16_t` | Число с фиксированной точкой для заполнения всех элементов либо только диагонали в fill_diagonal. † |

```c
void mf16_fill_diagonal ( mf16 * dest , fix16_t value )
```

Заполните диагональные записи заданным значением, а все остальное нулями и очистите статус ошибки.

**Нативный результат:** `void`.

**Форма вызова [`mf16_fill_diagonal`](../math.lm2#L33567):**

```lm2
math\linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-22)

Источник: [fixmatrix.h:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L68) · [fixmatrix.h:69](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_fill_diagonal](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)


<a id="method-capi_dabeddf574585582"></a>
## `mf16_invert_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи обратной A по нижнетреугольному множителю L, где A = L на transpose(L) в представлении с фиксированной точкой. † |
| `matrix` | `@const_mf16` | Нижнетреугольный множитель L, полученный разложением Холецкого A = L на transpose(L). † |

```c
void mf16_invert_lt ( mf16 * dest , const mf16 * matrix )
```

Матричное обращение матрицы путем ее нижнетреугольного разложения.

Находит inv(A) через L, так что A inv(A) = I и I — единичная матрица, а L — нижняя треугольная матрица, такая что L L' = A.

Требуемую нижнюю треугольную матрицу можно получить с помощью mf16_cholesky().

Матрица не проверяется на симметричность. Используются только значения в левом нижнем треугольнике.

Dest и матрица могут иметь псевдонимы.

******************************** Нижнетреугольная обратная матрица *
********************************

**Нативный результат:** `void`.

**Форма вызова [`mf16_invert_lt`](../math.lm2#L33586):**

```lm2
math\linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-488)

Источник: [fixmatrix.c:484](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L484) · [fixmatrix.h:141](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L141) · [fixmatrix.h:152](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_invert_lt](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L152)


<a id="method-capi_6cf9b89544559a6a"></a>
## `mf16_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи упорядоченного произведения в представлении с фиксированной точкой. † |
| `a` | `@const_mf16` | Левая исходная матрица в упорядоченной матричной операции. † |
| `b` | `@const_mf16` | Правая исходная матрица в упорядоченной матричной операции. † |

```c
void mf16_mul ( mf16 * dest , const mf16 * a , const mf16 * b )
```

Операции между двумя матрицами

****************************** Операции между матрицами 2 *
*******************************

**Нативный результат:** `void`.

**Форма вызова [`mf16_mul`](../math.lm2#L33636):**

```lm2
math\linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-39)

Источник: [fixmatrix.c:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L35) · [fixmatrix.h:71](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L71) · [fixmatrix.h:72](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_mul](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L72)


<a id="method-capi_1b658dde67f7005f"></a>
## `mf16_mul_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи произведения transpose(at) на b в представлении с фиксированной точкой. † |
| `at` | `@const_mf16` | Матрица, транспонируемая перед умножением на b. † |
| `b` | `@const_mf16` | Правая исходная матрица в упорядоченной матричной операции. † |

```c
void mf16_mul_at ( mf16 * dest , const mf16 * at , const mf16 * b )
```

Умножить транспонирование at на b

**Нативный результат:** `void`.

**Форма вызова [`mf16_mul_at`](../math.lm2#L33669):**

```lm2
math\linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-71)

Источник: [fixmatrix.c:70](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L70) · [fixmatrix.h:74](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L74) · [fixmatrix.h:75](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L75)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_mul_at](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L75)


<a id="method-capi_e750a3b914e05c59"></a>
## `mf16_mul_bt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи произведения a на transpose(bt) в представлении с фиксированной точкой. † |
| `a` | `@const_mf16` | Левая исходная матрица в упорядоченной матричной операции. † |
| `bt` | `@const_mf16` | Матрица, транспонируемая перед умножением слева на a. † |

```c
void mf16_mul_bt ( mf16 * dest , const mf16 * a , const mf16 * bt )
```

Умножьте a с транспонированием bt

**Нативный результат:** `void`.

**Форма вызова [`mf16_mul_bt`](../math.lm2#L33656):**

```lm2
math\linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-102)

Источник: [fixmatrix.h:77](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L77) · [fixmatrix.h:78](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_mul_bt](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)


<a id="method-capi_8b99ed3c63cc877c"></a>
## `mf16_mul_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи входного значения, умноженного на скаляр в представлении с фиксированной точкой. † |
| `matrix` | `@const_mf16` | Исходная матрица с фиксированной точкой для транспонирования или операции со скаляром. † |
| `scalar` | `fix16_t` | Скаляр с фиксированной точкой, на который умножается или делится каждый элемент матрицы. † |

```c
void mf16_mul_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

Операции над матрицей и скалярной матрицей и псевдонимом dest.

**Нативный результат:** `void`.

**Форма вызова [`mf16_mul_s`](../math.lm2#L33614):**

```lm2
math\linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-242)

Источник: [fixmatrix.h:88](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L88) · [fixmatrix.h:90](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)


<a id="method-capi_430c6b6cd34a0b11"></a>
## `mf16_qr_decomposition`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mf16` | Выходной ортогональный множитель Q разложения QR. † |
| `r` | `@mf16` | Выходной верхнетреугольный множитель R разложения QR. † |
| `matrix` | `@const_mf16` | Входная матрица A для разложения в произведение Q на R. † |
| `reorthogonalize` | `int` | Число дополнительных итераций ортогонализации для повышения численной точности. † |

```c
void mf16_qr_decomposition ( mf16 * q , mf16 * r , const mf16 * matrix , int reorthogonalize )
```

QR-разложение матрицы

Находит Q и R так, что QR = A, Q является ортогональным, а R является верхнетреугольным.

Эта function не поддерживает матрицы с недостаточным рангом.
Если Rank(A) < cols(A), устанавливается FIXMATRIX_SINGULAR.

Поддерживаются переопределенные системы строк (A) > столбцов (A).
Для них возвращается факторизация 'economy', где q не является квадратным. mf16_solve затем вернет решение по методу наименьших квадратов.

Указание реортогонализации > 0 увеличивает количество итераций и повышает точность результатов. Реортогонализация = 0 — самый быстрый метод, который обычно дает ошибку округления 0.1-0.5%. Значения >1 редко повышают точность.

В mf16_qr_decomposition q и матрица или, альтернативно, r и матрица могут быть псевдонимами, т.е. указывать на одну и ту же ячейку memory.

**Нативный результат:** `void`.

**Форма вызова [`mf16_qr_decomposition`](../math.lm2#L33716):**

```lm2
math\linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-282)

Источник: [fixmatrix.h:93](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L93) · [fixmatrix.h:112](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_qr_decomposition](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)


<a id="method-capi_3ad3cbe1f15c479f"></a>
## `mf16_solve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Решение x либо решение методом наименьших квадратов для переопределённой системы. † |
| `q` | `@const_mf16` | Ранее вычисленный множитель Q или R матрицы коэффициентов A. † |
| `r` | `@const_mf16` | Ранее вычисленный множитель Q или R матрицы коэффициентов A. † |
| `matrix` | `@const_mf16` | Правая часть b системы A*x=b; несколько столбцов задают независимые правые части. † |

```c
void mf16_solve ( mf16 * dest , const mf16 * q , const mf16 * r , const mf16 * matrix )
```

Решение системы линейных уравнений Ax = b или, что то же самое, левого деления A\b с использованием QR-разложения. Матрица — это b, а x сохраняется в dest. Dest может иметь псевдоним с матрицей или q, но не с r. матрица может иметь несколько столбцов, которые затем решаются независимо. Если вы действительно хотите и думаете, что инвертировать матрицы — это хорошая идея, вы можете сделать это, передав идентификационную матрицу как 'matrix'.

**Нативный результат:** `void`.

**Форма вызова [`mf16_solve`](../math.lm2#L33688):**

```lm2
math\linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-352)

Источник: [fixmatrix.h:114](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L114) · [fixmatrix.h:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_solve](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)


<a id="method-capi_8efd1b3e777d52e6"></a>
## `mf16_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи упорядоченной покомпонентной разности в представлении с фиксированной точкой. † |
| `a` | `@const_mf16` | Левая исходная матрица в упорядоченной матричной операции. † |
| `b` | `@const_mf16` | Правая исходная матрица в упорядоченной матричной операции. † |

```c
void mf16_sub ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Нативный результат:** `void`.

**Форма вызова [`mf16_sub`](../math.lm2#L33643):**

```lm2
math\linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-167)

Источник: [fixmatrix.h:82](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_sub](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)


<a id="method-capi_19748d40ecea5ec3"></a>
## `mf16_transpose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи транспонированной матрицы в представлении с фиксированной точкой. † |
| `matrix` | `@const_mf16` | Исходная матрица с фиксированной точкой для транспонирования или операции со скаляром. † |

```c
void mf16_transpose ( mf16 * dest , const mf16 * matrix )
```

Операции с одной матрицей и псевдонимом dest can.

****************************** Операции над одной матрицей *
*******************************

**Нативный результат:** `void`.

**Форма вызова [`mf16_transpose`](../math.lm2#L33593):**

```lm2
math\linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixmatrix.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-176)

Источник: [fixmatrix.c:172](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L172) · [fixmatrix.h:84](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L84) · [fixmatrix.h:86](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L86)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: mf16_transpose](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L86)


<a id="method-capi_53fa2f5972d1b2e0"></a>
## `print_fix16_t`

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

Все function print_*() имеют интерфейс, аналогичный fprintf().

**Нативный результат:** `void`.

**Форма вызова [`print_fix16_t`](../math.lm2#L33450):**

```lm2
math\linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixstring.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-4)

Источник: [fixstring.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L13) · [fixstring.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_a489ae06ca7ad3c9"></a>
## `print_mf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `matrix` | `@const_mf16` | Матрица, кватернион или вектор с фиксированной точкой, числовые компоненты которых выводятся. † |

```c
void print_mf16 ( FILE * stream , const mf16 * matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`print_mf16`](../math.lm2#L33461):**

```lm2
math\linear\libfixmatrix\print_mf16(input_stream input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixstring.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-20)

Источник: [fixstring.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_2025b4c3e6e2cbd4"></a>
## `print_qf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `quat` | `@const_qf16` | Матрица, кватернион или вектор с фиксированной точкой, числовые компоненты которых выводятся. † |

```c
void print_qf16 ( FILE * stream , const qf16 * quat )
```

**Нативный результат:** `void`.

**Форма вызова [`print_qf16`](../math.lm2#L33472):**

```lm2
math\linear\libfixmatrix\print_qf16(input_stream input_quat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixstring.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-40)

Источник: [fixstring.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_c621a06c648f2082"></a>
## `print_v2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `vector` | `@const_v2d` | Матрица, кватернион или вектор с фиксированной точкой, числовые компоненты которых выводятся. † |

```c
void print_v2d ( FILE * stream , const v2d * vector )
```

**Нативный результат:** `void`.

**Форма вызова [`print_v2d`](../math.lm2#L33483):**

```lm2
math\linear\libfixmatrix\print_v2d(input_stream input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixstring.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-63)

Источник: [fixstring.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_e8fd47bd9eae80d1"></a>
## `print_v3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |
| `vector` | `@const_v3d` | Матрица, кватернион или вектор с фиксированной точкой, числовые компоненты которых выводятся. † |

```c
void print_v3d ( FILE * stream , const v3d * vector )
```

**Нативный результат:** `void`.

**Форма вызова [`print_v3d`](../math.lm2#L33494):**

```lm2
math\linear\libfixmatrix\print_v3d(input_stream input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixstring.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-52)

Источник: [fixstring.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_7e5420bcffd72436"></a>
## `qf16_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи покомпонентной суммы в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |
| `r` | `@const_qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |

```c
void qf16_add ( qf16 * dest , const qf16 * q , const qf16 * r )
```

Добавьте два кватерниона, dest = q + r

**Нативный результат:** `void`.

**Форма вызова [`qf16_add`](../math.lm2#L33784):**

```lm2
math\linear\libfixmatrix\qf16_add(input_dest input_q input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-25)

Источник: [fixquat.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L23) · [fixquat.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L24)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L24)


<a id="method-capi_2449dd299436a853"></a>
## `qf16_avg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи взвешенного среднего ориентаций q1 и q2 в представлении с фиксированной точкой. † |
| `q1` | `@const_qf16` | Первый или второй кватернион ориентации для усреднения. † |
| `q2` | `@const_qf16` | Первый или второй кватернион ориентации для усреднения. † |
| `weight` | `fix16_t` | Вес q1; q2 получает дополнительный вес один минус weight. † |

```c
void qf16_avg ( qf16 * dest , const qf16 * q1 , const qf16 * q2 , fix16_t weight )
```

Средневзвешенное значение двух кватернионов. Думайте об этом как q = w * q1 + (1 - w) * q2, но внутренний алгоритм учитывает отношения.

Средневзвешенное значение См. http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf.

**Нативный результат:** `void`.

**Форма вызова [`qf16_avg`](../math.lm2#L33809):**

```lm2
math\linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-89)

Источник: [fixquat.c:87](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L87) · [fixquat.h:44](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L44) · [fixquat.h:46](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L46)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_avg](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L46)


<a id="method-capi_424ff4a7a943b459"></a>
## `qf16_conj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи сопряжённого кватерниона в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

```c
void qf16_conj ( qf16 * dest , const qf16 * q )
```

Сопряженное кватерниона

**Нативный результат:** `void`.

**Форма вызова [`qf16_conj`](../math.lm2#L33728):**

```lm2
math\linear\libfixmatrix\qf16_conj(input_dest input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-5)

Источник: [fixquat.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L4) · [fixquat.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L17) · [fixquat.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_conj](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L18)


<a id="method-capi_0d7ed99fafeb573e"></a>
## `qf16_div_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи входного значения, делённого на скаляр в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |
| `s` | `fix16_t` | Скаляр с фиксированной точкой для умножения или деления каждой компоненты кватерниона. † |

```c
void qf16_div_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

Разделить кватернион на скаляр

**Нативный результат:** `void`.

**Форма вызова [`qf16_div_s`](../math.lm2#L33762):**

```lm2
math\linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-43)

Источник: [fixquat.c:42](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L42) · [fixquat.h:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L29) · [fixquat.h:30](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L30)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L30)


<a id="method-capi_b8b10c164bbc214e"></a>
## `qf16_dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@const_qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |
| `r` | `@const_qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t qf16_dot ( const qf16 * q , const qf16 * r )
```

Скалярное произведение двух кватернионов

**Нативный результат:** `fix16_t`.

**Форма вызова [`qf16_dot`](../math.lm2#L34018):**

```lm2
math\linear\libfixmatrix\qf16_dot(input_q input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-51)

Источник: [fixquat.h:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L32) · [fixquat.h:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L33)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_dot](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L33)


<a id="method-capi_46412928403c9f3d"></a>
## `qf16_from_axis_angle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи единичного кватерниона по оси и углу в представлении с фиксированной точкой. † |
| `axis` | `@const_v3d` | Ось вращения единичной длины. † |
| `angle` | `fix16_t` | Угол вращения в радианах в формате фиксированной точки. † |

```c
void qf16_from_axis_angle ( qf16 * dest , const v3d * axis , fix16_t angle )
```

Единичный кватернион от оси и угла. Ось должна иметь единичную длину и угол в радианах.

**Нативный результат:** `void`.

**Форма вызова [`qf16_from_axis_angle`](../math.lm2#L33823):**

```lm2
math\linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-112)

Источник: [fixquat.h:48](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L48) · [fixquat.h:50](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L50)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_from_axis_angle](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L50)


<a id="method-capi_caf67d397fb6d1ba"></a>
## `qf16_from_v3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@qf16` | Кватернион для объединения скаляра a и вектора v. † |
| `v` | `@const_v3d` | Вектор, задающий три мнимые компоненты кватерниона. † |
| `a` | `fix16_t` | Вещественная компонента кватерниона, заданная отдельно от векторной части. † |

```c
static inline void qf16_from_v3d ( qf16 * q , const v3d * v , fix16_t a )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_from_v3d`](../math.lm2#L33835):**

```lm2
math\linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixquat.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58)

Источник: [fixquat.h:58](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L58)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_from_v3d](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L58)


<a id="method-capi_8ec9bb6f01782916"></a>
## `qf16_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи упорядоченного произведения в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |
| `r` | `@const_qf16` | Кватернионный операнд упорядоченной операции над q и r с вещественной и i,j,k-компонентами фиксированной точки. † |

```c
void qf16_mul ( qf16 * dest , const qf16 * q , const qf16 * r )
```

Умножьте два кватерниона, dest = q * r.

Умножьте два кватерниона, dest = a * b.

**Нативный результат:** `void`.

**Форма вызова [`qf16_mul`](../math.lm2#L33792):**

```lm2
math\linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-14)

Источник: [fixquat.c:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L13) · [fixquat.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L20) · [fixquat.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L21)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_mul](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L21)


<a id="method-capi_7c4add17fbb1e0a8"></a>
## `qf16_mul_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи входного значения, умноженного на скаляр в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |
| `s` | `fix16_t` | Скаляр с фиксированной точкой для умножения или деления каждой компоненты кватерниона. † |

```c
void qf16_mul_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

Умножить кватернион на скаляр

**Нативный результат:** `void`.

**Форма вызова [`qf16_mul_s`](../math.lm2#L33770):**

```lm2
math\linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-34)

Источник: [fixquat.c:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L33) · [fixquat.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L26) · [fixquat.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L27)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L27)


<a id="method-capi_5ca2106055515a97"></a>
## `qf16_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t qf16_norm ( const qf16 * q )
```

Кватернионная норма

**Нативный результат:** `fix16_t`.

**Форма вызова [`qf16_norm`](../math.lm2#L34006):**

```lm2
math\linear\libfixmatrix\qf16_norm(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-57)

Источник: [fixquat.c:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L56) · [fixquat.h:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L35) · [fixquat.h:36](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L36)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_norm](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L36)


<a id="method-capi_ab3d6b934ae953d0"></a>
## `qf16_normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи входного направления единичной длины в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

```c
void qf16_normalize ( qf16 * dest , const qf16 * q )
```

Нормализовать кватернион

**Нативный результат:** `void`.

**Форма вызова [`qf16_normalize`](../math.lm2#L33735):**

```lm2
math\linear\libfixmatrix\qf16_normalize(input_dest input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-63)

Источник: [fixquat.c:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L62) · [fixquat.h:38](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L38) · [fixquat.h:39](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L39)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_normalize](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L39)


<a id="method-capi_f7e0c40787bdfe37"></a>
## `qf16_pow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@qf16` | Место для записи кватерниона в степени power в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |
| `power` | `fix16_t` | Показатель степени для входного кватерниона. † |

```c
void qf16_pow ( qf16 * dest , const qf16 * q , fix16_t power )
```

Степень кватерниона (возведение в степень)

Кватернионная мощность

**Нативный результат:** `void`.

**Форма вызова [`qf16_pow`](../math.lm2#L33749):**

```lm2
math\linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-69)

Источник: [fixquat.c:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L68) · [fixquat.h:41](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L41) · [fixquat.h:42](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L42)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_pow](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L42)


<a id="method-capi_adf80ad7aeb7cb19"></a>
## `qf16_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи повёрнутого вектора в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |
| `v` | `@const_v3d` | Трёхмерный вектор для поворота кватернионом q. † |

```c
void qf16_rotate ( v3d * dest , const qf16 * q , const v3d * v )
```

Поворот вектора с помощью кватерниона

**Нативный результат:** `void`.

**Форма вызова [`qf16_rotate`](../math.lm2#L33925):**

```lm2
math\linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-142)

Источник: [fixquat.h:55](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L55) · [fixquat.h:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L56)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_rotate](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L56)


<a id="method-capi_e895db2fac699dbc"></a>
## `qf16_to_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mf16` | Место для записи матрицы поворота, заданного q в представлении с фиксированной точкой. † |
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

```c
void qf16_to_matrix ( mf16 * dest , const qf16 * q )
```

Единичный кватернион к матрице вращения

**Нативный результат:** `void`.

**Форма вызова [`qf16_to_matrix`](../math.lm2#L33700):**

```lm2
math\linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixquat.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-124)

Источник: [fixquat.c:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L123) · [fixquat.h:52](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L52) · [fixquat.h:53](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L53)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_to_matrix](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L53)


<a id="method-capi_0080df7c5e529414"></a>
## `qf16_to_v3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@v3d` | Вектор для записи мнимых компонент b,c,d кватерниона q. † |
| `q` | `@const_qf16` | Входной кватернион с вещественной компонентой a и мнимыми b,c,d в формате фиксированной точки. † |

```c
static inline void qf16_to_v3d ( v3d * v , const qf16 * q )
```

**Нативный результат:** `void`.

**Форма вызова [`qf16_to_v3d`](../math.lm2#L33911):**

```lm2
math\linear\libfixmatrix\qf16_to_v3d(input_v input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fixquat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66)

Источник: [fixquat.h:66](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L66)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: qf16_to_v3d](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L66)


<a id="method-capi_bb07c74937b31e4f"></a>
## `v2d_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи покомпонентной суммы в представлении с фиксированной точкой. † |
| `a` | `@const_v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `@const_v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v2d_add ( v2d * dest , const v2d * a , const v2d * b )
```

Основная арифметика

**Нативный результат:** `void`.

**Форма вызова [`v2d_add`](../math.lm2#L33893):**

```lm2
math\linear\libfixmatrix\v2d_add(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-5)

Источник: [fixvector2d.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L4) · [fixvector2d.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L13) · [fixvector2d.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_fd8c7329fd804b48"></a>
## `v2d_div_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи входного значения, делённого на скаляр в представлении с фиксированной точкой. † |
| `a` | `@const_v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `b` | `fix16_t` | Скаляр, на который умножается или делится вектор a. † |

```c
void v2d_div_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_div_s`](../math.lm2#L33872):**

```lm2
math\linear\libfixmatrix\v2d_div_s(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector2d.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-23)

Источник: [fixvector2d.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_0200870c1a405c7c"></a>
## `v2d_dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `@const_v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t v2d_dot ( const v2d * a , const v2d * b )
```

Скалярное произведение

**Нативный результат:** `fix16_t`.

**Форма вызова [`v2d_dot`](../math.lm2#L34041):**

```lm2
math\linear\libfixmatrix\v2d_dot(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector2d.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-41)

Источник: [fixvector2d.c:40](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L40) · [fixvector2d.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L23) · [fixvector2d.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L24)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_cabe3f5691f8419f"></a>
## `v2d_mul_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи входного значения, умноженного на скаляр в представлении с фиксированной точкой. † |
| `a` | `@const_v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `b` | `fix16_t` | Скаляр, на который умножается или делится вектор a. † |

```c
void v2d_mul_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_mul_s`](../math.lm2#L33879):**

```lm2
math\linear\libfixmatrix\v2d_mul_s(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector2d.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-17)

Источник: [fixvector2d.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_116d8407d7e2e312"></a>
## `v2d_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t v2d_norm ( const v2d * a )
```

Норма

**Нативный результат:** `fix16_t`.

**Форма вызова [`v2d_norm`](../math.lm2#L34029):**

```lm2
math\linear\libfixmatrix\v2d_norm(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector2d.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-30)

Источник: [fixvector2d.c:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L29) · [fixvector2d.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L19) · [fixvector2d.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_acaedb4ac69e43da"></a>
## `v2d_normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи входного направления единичной длины в представлении с фиксированной точкой. † |
| `a` | `@const_v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |

```c
void v2d_normalize ( v2d * dest , const v2d * a )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_normalize`](../math.lm2#L33846):**

```lm2
math\linear\libfixmatrix\v2d_normalize(input_dest input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector2d.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-35)

Источник: [fixvector2d.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L21)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_8e0f0da3ab9f40da"></a>
## `v2d_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи повёрнутого вектора в представлении с фиксированной точкой. † |
| `a` | `@const_v2d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `angle` | `fix16_t` | Угол вращения в радианах в формате фиксированной точки. † |

```c
void v2d_rotate ( v2d * dest , const v2d * a , fix16_t angle )
```

Вращение (положительное направление = против часовой стрелки, угол в радианах)

**Нативный результат:** `void`.

**Форма вызова [`v2d_rotate`](../math.lm2#L33860):**

```lm2
math\linear\libfixmatrix\v2d_rotate(input_dest input_a input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector2d.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-47)

Источник: [fixvector2d.c:46](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L46) · [fixvector2d.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L26) · [fixvector2d.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L27)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_5c8c60e05182f6b8"></a>
## `v2d_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v2d` | Место для записи упорядоченной покомпонентной разности в представлении с фиксированной точкой. † |
| `a` | `@const_v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `@const_v2d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v2d_sub ( v2d * dest , const v2d * a , const v2d * b )
```

**Нативный результат:** `void`.

**Форма вызова [`v2d_sub`](../math.lm2#L33900):**

```lm2
math\linear\libfixmatrix\v2d_sub(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector2d.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-11)

Источник: [fixvector2d.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_001a2a64d8f1e3ef"></a>
## `v3d_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи покомпонентной суммы в представлении с фиксированной точкой. † |
| `a` | `@const_v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `@const_v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v3d_add ( v3d * dest , const v3d * a , const v3d * b )
```

Основная арифметика

**Нативный результат:** `void`.

**Форма вызова [`v3d_add`](../math.lm2#L33970):**

```lm2
math\linear\libfixmatrix\v3d_add(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector3d.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-4)

Источник: [fixvector3d.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L14) · [fixvector3d.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: v3d_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L15)


<a id="method-capi_b0f9f67632c9f374"></a>
## `v3d_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи векторного произведения a и b в представлении с фиксированной точкой. † |
| `a` | `@const_v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `@const_v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v3d_cross ( v3d * dest , const v3d * a , const v3d * b )
```

Перекрестное произведение

**Нативный результат:** `void`.

**Форма вызова [`v3d_cross`](../math.lm2#L33978):**

```lm2
math\linear\libfixmatrix\v3d_cross(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector3d.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-50)

Источник: [fixvector3d.c:49](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L49) · [fixvector3d.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L27) · [fixvector3d.h:28](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L28)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: v3d_cross](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L28)


<a id="method-capi_ad09d934997d9760"></a>
## `v3d_div_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи входного значения, делённого на скаляр в представлении с фиксированной точкой. † |
| `a` | `@const_v3d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `b` | `fix16_t` | Скаляр, на который умножается или делится вектор a. † |

```c
void v3d_div_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_div_s`](../math.lm2#L33949):**

```lm2
math\linear\libfixmatrix\v3d_div_s(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector3d.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-25)

Источник: [fixvector3d.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: v3d_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L18)


<a id="method-capi_d2a7f51042d2c690"></a>
## `v3d_dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `@const_v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t v3d_dot ( const v3d * a , const v3d * b )
```

Скалярное произведение

**Нативный результат:** `fix16_t`.

**Форма вызова [`v3d_dot`](../math.lm2#L34064):**

```lm2
math\linear\libfixmatrix\v3d_dot(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector3d.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-44)

Источник: [fixvector3d.c:43](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L43) · [fixvector3d.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L24) · [fixvector3d.h:25](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L25)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: v3d_dot](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L25)


<a id="method-capi_2eca95d81c0327c1"></a>
## `v3d_mul_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи входного значения, умноженного на скаляр в представлении с фиксированной точкой. † |
| `a` | `@const_v3d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |
| `b` | `fix16_t` | Скаляр, на который умножается или делится вектор a. † |

```c
void v3d_mul_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_mul_s`](../math.lm2#L33956):**

```lm2
math\linear\libfixmatrix\v3d_mul_s(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector3d.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-18)

Источник: [fixvector3d.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: v3d_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L17)


<a id="method-capi_b0bf8822bf94a129"></a>
## `v3d_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_v3d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |

**Тип результата LMX:** `fix16_t`.

```c
fix16_t v3d_norm ( const v3d * a )
```

Норма

**Нативный результат:** `fix16_t`.

**Форма вызова [`v3d_norm`](../math.lm2#L34052):**

```lm2
math\linear\libfixmatrix\v3d_norm(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector3d.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-33)

Источник: [fixvector3d.c:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L32) · [fixvector3d.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L20) · [fixvector3d.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L21)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: v3d_norm](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L21)


<a id="method-capi_41ba0c60e8b9e45e"></a>
## `v3d_normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи входного направления единичной длины в представлении с фиксированной точкой. † |
| `a` | `@const_v3d` | Входной вектор с фиксированной точкой для вычисления нормы, нормирования, поворота или операции со скаляром. † |

```c
void v3d_normalize ( v3d * dest , const v3d * a )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_normalize`](../math.lm2#L33936):**

```lm2
math\linear\libfixmatrix\v3d_normalize(input_dest input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector3d.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-38)

Источник: [fixvector3d.h:22](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L22)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: v3d_normalize](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L22)


<a id="method-capi_9674cd49e2002f6a"></a>
## `v3d_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@v3d` | Место для записи упорядоченной покомпонентной разности в представлении с фиксированной точкой. † |
| `a` | `@const_v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |
| `b` | `@const_v3d` | Левый или правый векторный операнд объявленной арифметической операции с фиксированной точкой. † |

```c
void v3d_sub ( v3d * dest , const v3d * a , const v3d * b )
```

**Нативный результат:** `void`.

**Форма вызова [`v3d_sub`](../math.lm2#L33985):**

```lm2
math\linear\libfixmatrix\v3d_sub(input_dest input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fixvector3d.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-11)

Источник: [fixvector3d.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: libfixmatrix: v3d_sub](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L16)
