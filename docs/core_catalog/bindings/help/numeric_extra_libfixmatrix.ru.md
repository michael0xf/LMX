# numeric_extra:libfixmatrix — справка по методам

Закреплённая версия исходников: `snapshot a8d583e4fe1f`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_b300240bbb38e718"></a>
## `fa16_dot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const fix16_t *` | Параметр исходного C-объявления. |
| `a_stride` | `uint_fast8_t` | Параметр исходного C-объявления. |
| `b` | `const fix16_t *` | Параметр исходного C-объявления. |
| `b_stride` | `uint_fast8_t` | Параметр исходного C-объявления. |
| `n` | `uint_fast8_t` | Параметр исходного C-объявления. |

```c
fix16_t fa16_dot ( const fix16_t * a , uint_fast8_t a_stride , const fix16_t * b , uint_fast8_t b_stride , uint_fast8_t n )
```

Вычисляет скалярное произведение двух векторов размера n. Если происходит переполнение, возвращается fix16_overflow.

**Native result:** `fix16_t`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\fa16_dot(a := input_a; a_stride := input_a_stride; b := input_b; b_stride := input_b_stride; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixarray.h:8](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L8) · [fixarray.h:10](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L10)


<a id="method-capi_c894517d45a4f507"></a>
## `fa16_norm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const fix16_t *` | Параметр исходного C-объявления. |
| `a_stride` | `uint_fast8_t` | Параметр исходного C-объявления. |
| `n` | `uint_fast8_t` | Параметр исходного C-объявления. |

```c
fix16_t fa16_norm ( const fix16_t * a , uint_fast8_t a_stride , uint_fast8_t n )
```

Вычисляет норму вектора размера n.

Вычисляет норму вектора

**Native result:** `fix16_t`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\fa16_norm(a := input_a; a_stride := input_a_stride; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixarray.c:120](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.c#L120) · [fixarray.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L14) · [fixarray.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L15)


<a id="method-capi_4640c8884ca5e34b"></a>
## `fa16_unalias`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `void *` | Параметр исходного C-объявления. |
| `a` | `void * *` | Параметр исходного C-объявления. |
| `b` | `void * *` | Параметр исходного C-объявления. |
| `tmp` | `void *` | Параметр исходного C-объявления. |
| `size` | `unsigned` | Параметр исходного C-объявления. |

```c
void fa16_unalias ( void * dest , void * * a , void * * b , void * tmp , unsigned size )
```

argument function Unalias используют временное storage, если это необходимо (на самом деле это не связано с array, но является общим для fixquat/fixvector/fixmatrix)

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\fa16_unalias(dest := input_dest; a := input_a; b := input_b; tmp := input_tmp; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixarray.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L17) · [fixarray.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L19)


<a id="method-capi_9b5f724e8d4e66de"></a>
## `mf16_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `a` | `const mf16 *` | Параметр исходного C-объявления. |
| `b` | `const mf16 *` | Параметр исходного C-объявления. |

```c
void mf16_add ( mf16 * dest , const mf16 * a , const mf16 * b )
```

Кроме сложения и вычитания разрешены a = dest и b = dest.

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_add(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.h:80](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L80) · [fixmatrix.h:81](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)


<a id="method-capi_eeddb47ff9c38534"></a>
## `mf16_cholesky`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `matrix` | `const mf16 *` | Параметр исходного C-объявления. |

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

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_cholesky(dest := input_dest; matrix := input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.c:406](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L406) · [fixmatrix.h:125](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L125) · [fixmatrix.h:139](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L139)


<a id="method-capi_8fe3b7524ccf3b09"></a>
## `mf16_div_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `matrix` | `const mf16 *` | Параметр исходного C-объявления. |
| `scalar` | `fix16_t` | Параметр исходного C-объявления. |

```c
void mf16_div_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_div_s(dest := input_dest; matrix := input_matrix; scalar := input_scalar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.h:91](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d47daf5b099cb261"></a>
## `mf16_fill`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `value` | `fix16_t` | Параметр исходного C-объявления. |

```c
void mf16_fill ( mf16 * dest , fix16_t value )
```

function инициализации. Они ожидают, что количество строк и столбцов будет установлено вызывающим абонентом, все остальное инициализируется function.

Заполните все записи одинаковым значением и очистите статус ошибки.

************************* function инициализации *
**************************

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_fill(dest := input_dest; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L4) · [fixmatrix.h:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L62) · [fixmatrix.h:66](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L66)


<a id="method-capi_815efb4ef6d87d4e"></a>
## `mf16_fill_diagonal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `value` | `fix16_t` | Параметр исходного C-объявления. |

```c
void mf16_fill_diagonal ( mf16 * dest , fix16_t value )
```

Заполните диагональные записи заданным значением, а все остальное нулями и очистите статус ошибки.

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_fill_diagonal(dest := input_dest; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.h:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L68) · [fixmatrix.h:69](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)


<a id="method-capi_dabeddf574585582"></a>
## `mf16_invert_lt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `matrix` | `const mf16 *` | Параметр исходного C-объявления. |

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

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_invert_lt(dest := input_dest; matrix := input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.c:484](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L484) · [fixmatrix.h:141](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L141) · [fixmatrix.h:152](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L152)


<a id="method-capi_6cf9b89544559a6a"></a>
## `mf16_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `a` | `const mf16 *` | Параметр исходного C-объявления. |
| `b` | `const mf16 *` | Параметр исходного C-объявления. |

```c
void mf16_mul ( mf16 * dest , const mf16 * a , const mf16 * b )
```

Операции между двумя матрицами

****************************** Операции между матрицами 2 *
*******************************

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_mul(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.c:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L35) · [fixmatrix.h:71](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L71) · [fixmatrix.h:72](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L72)


<a id="method-capi_1b658dde67f7005f"></a>
## `mf16_mul_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `at` | `const mf16 *` | Параметр исходного C-объявления. |
| `b` | `const mf16 *` | Параметр исходного C-объявления. |

```c
void mf16_mul_at ( mf16 * dest , const mf16 * at , const mf16 * b )
```

Умножить транспонирование at на b

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_mul_at(dest := input_dest; at := input_at; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.c:70](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L70) · [fixmatrix.h:74](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L74) · [fixmatrix.h:75](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L75)


<a id="method-capi_e750a3b914e05c59"></a>
## `mf16_mul_bt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `a` | `const mf16 *` | Параметр исходного C-объявления. |
| `bt` | `const mf16 *` | Параметр исходного C-объявления. |

```c
void mf16_mul_bt ( mf16 * dest , const mf16 * a , const mf16 * bt )
```

Умножьте a с транспонированием bt

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_mul_bt(dest := input_dest; a := input_a; bt := input_bt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.h:77](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L77) · [fixmatrix.h:78](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)


<a id="method-capi_8b99ed3c63cc877c"></a>
## `mf16_mul_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `matrix` | `const mf16 *` | Параметр исходного C-объявления. |
| `scalar` | `fix16_t` | Параметр исходного C-объявления. |

```c
void mf16_mul_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

Операции над матрицей и скалярной матрицей и псевдонимом dest.

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_mul_s(dest := input_dest; matrix := input_matrix; scalar := input_scalar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.h:88](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L88) · [fixmatrix.h:90](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)


<a id="method-capi_430c6b6cd34a0b11"></a>
## `mf16_qr_decomposition`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `mf16 *` | Параметр исходного C-объявления. |
| `r` | `mf16 *` | Параметр исходного C-объявления. |
| `matrix` | `const mf16 *` | Параметр исходного C-объявления. |
| `reorthogonalize` | `int` | Параметр исходного C-объявления. |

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

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_qr_decomposition(q := input_q; r := input_r; matrix := input_matrix; reorthogonalize := input_reorthogonalize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.h:93](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L93) · [fixmatrix.h:112](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)


<a id="method-capi_3ad3cbe1f15c479f"></a>
## `mf16_solve`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `q` | `const mf16 *` | Параметр исходного C-объявления. |
| `r` | `const mf16 *` | Параметр исходного C-объявления. |
| `matrix` | `const mf16 *` | Параметр исходного C-объявления. |

```c
void mf16_solve ( mf16 * dest , const mf16 * q , const mf16 * r , const mf16 * matrix )
```

Решение системы линейных уравнений Ax = b или, что то же самое, левого деления A\b с использованием QR-разложения. Матрица — это b, а x сохраняется в dest. Dest может иметь псевдоним с матрицей или q, но не с r. матрица может иметь несколько столбцов, которые затем решаются независимо. Если вы действительно хотите и думаете, что инвертировать матрицы — это хорошая идея, вы можете сделать это, передав идентификационную матрицу как 'matrix'.

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_solve(dest := input_dest; q := input_q; r := input_r; matrix := input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.h:114](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L114) · [fixmatrix.h:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)


<a id="method-capi_8efd1b3e777d52e6"></a>
## `mf16_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `a` | `const mf16 *` | Параметр исходного C-объявления. |
| `b` | `const mf16 *` | Параметр исходного C-объявления. |

```c
void mf16_sub ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_sub(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.h:82](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19748d40ecea5ec3"></a>
## `mf16_transpose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `matrix` | `const mf16 *` | Параметр исходного C-объявления. |

```c
void mf16_transpose ( mf16 * dest , const mf16 * matrix )
```

Операции с одной матрицей и псевдонимом dest can.

****************************** Операции над одной матрицей *
*******************************

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\mf16_transpose(dest := input_dest; matrix := input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixmatrix.c:172](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L172) · [fixmatrix.h:84](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L84) · [fixmatrix.h:86](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L86)


<a id="method-capi_53fa2f5972d1b2e0"></a>
## `print_fix16_t`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `FILE *` | Параметр исходного C-объявления. |
| `value` | `fix16_t` | Параметр исходного C-объявления. |
| `width` | `uint_fast8_t` | Параметр исходного C-объявления. |
| `decimals` | `uint_fast8_t` | Параметр исходного C-объявления. |

```c
void print_fix16_t ( FILE * stream , fix16_t value , uint_fast8_t width , uint_fast8_t decimals )
```

Все function print_*() имеют интерфейс, аналогичный fprintf().

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\print_fix16_t(stream := input_stream; value := input_value; width := input_width; decimals := input_decimals)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixstring.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L13) · [fixstring.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L15)


<a id="method-capi_a489ae06ca7ad3c9"></a>
## `print_mf16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `FILE *` | Параметр исходного C-объявления. |
| `matrix` | `const mf16 *` | Параметр исходного C-объявления. |

```c
void print_mf16 ( FILE * stream , const mf16 * matrix )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\print_mf16(stream := input_stream; matrix := input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixstring.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2025b4c3e6e2cbd4"></a>
## `print_qf16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `FILE *` | Параметр исходного C-объявления. |
| `quat` | `const qf16 *` | Параметр исходного C-объявления. |

```c
void print_qf16 ( FILE * stream , const qf16 * quat )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\print_qf16(stream := input_stream; quat := input_quat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixstring.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c621a06c648f2082"></a>
## `print_v2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `FILE *` | Параметр исходного C-объявления. |
| `vector` | `const v2d *` | Параметр исходного C-объявления. |

```c
void print_v2d ( FILE * stream , const v2d * vector )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\print_v2d(stream := input_stream; vector := input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixstring.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8fd47bd9eae80d1"></a>
## `print_v3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `FILE *` | Параметр исходного C-объявления. |
| `vector` | `const v3d *` | Параметр исходного C-объявления. |

```c
void print_v3d ( FILE * stream , const v3d * vector )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\print_v3d(stream := input_stream; vector := input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixstring.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7e5420bcffd72436"></a>
## `qf16_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |
| `r` | `const qf16 *` | Параметр исходного C-объявления. |

```c
void qf16_add ( qf16 * dest , const qf16 * q , const qf16 * r )
```

Добавьте два кватерниона, dest = q + r

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_add(dest := input_dest; q := input_q; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L23) · [fixquat.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L24)


<a id="method-capi_2449dd299436a853"></a>
## `qf16_avg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `q1` | `const qf16 *` | Параметр исходного C-объявления. |
| `q2` | `const qf16 *` | Параметр исходного C-объявления. |
| `weight` | `fix16_t` | Параметр исходного C-объявления. |

```c
void qf16_avg ( qf16 * dest , const qf16 * q1 , const qf16 * q2 , fix16_t weight )
```

Средневзвешенное значение двух кватернионов. Думайте об этом как q = w * q1 + (1 - w) * q2, но внутренний алгоритм учитывает отношения.

Средневзвешенное значение См. http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf.

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_avg(dest := input_dest; q1 := input_q1; q2 := input_q2; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:87](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L87) · [fixquat.h:44](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L44) · [fixquat.h:46](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L46)


<a id="method-capi_424ff4a7a943b459"></a>
## `qf16_conj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |

```c
void qf16_conj ( qf16 * dest , const qf16 * q )
```

Сопряженное кватерниона

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_conj(dest := input_dest; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L4) · [fixquat.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L17) · [fixquat.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L18)


<a id="method-capi_0d7ed99fafeb573e"></a>
## `qf16_div_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |
| `s` | `fix16_t` | Параметр исходного C-объявления. |

```c
void qf16_div_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

Разделить кватернион на скаляр

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_div_s(dest := input_dest; q := input_q; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:42](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L42) · [fixquat.h:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L29) · [fixquat.h:30](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L30)


<a id="method-capi_b8b10c164bbc214e"></a>
## `qf16_dot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `const qf16 *` | Параметр исходного C-объявления. |
| `r` | `const qf16 *` | Параметр исходного C-объявления. |

```c
fix16_t qf16_dot ( const qf16 * q , const qf16 * r )
```

Скалярное произведение двух кватернионов

**Native result:** `fix16_t`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_dot(q := input_q; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.h:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L32) · [fixquat.h:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L33)


<a id="method-capi_46412928403c9f3d"></a>
## `qf16_from_axis_angle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `axis` | `const v3d *` | Параметр исходного C-объявления. |
| `angle` | `fix16_t` | Параметр исходного C-объявления. |

```c
void qf16_from_axis_angle ( qf16 * dest , const v3d * axis , fix16_t angle )
```

Единичный кватернион от оси и угла. Ось должна иметь единичную длину и угол в радианах.

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_from_axis_angle(dest := input_dest; axis := input_axis; angle := input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.h:48](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L48) · [fixquat.h:50](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L50)


<a id="method-capi_caf67d397fb6d1ba"></a>
## `qf16_from_v3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `qf16 *` | Параметр исходного C-объявления. |
| `v` | `const v3d *` | Параметр исходного C-объявления. |
| `a` | `fix16_t` | Параметр исходного C-объявления. |

```c
static inline void qf16_from_v3d ( qf16 * q , const v3d * v , fix16_t a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_from_v3d(q := input_q; v := input_v; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.h:58](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ec9bb6f01782916"></a>
## `qf16_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |
| `r` | `const qf16 *` | Параметр исходного C-объявления. |

```c
void qf16_mul ( qf16 * dest , const qf16 * q , const qf16 * r )
```

Умножьте два кватерниона, dest = q * r.

Умножьте два кватерниона, dest = a * b.

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_mul(dest := input_dest; q := input_q; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L13) · [fixquat.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L20) · [fixquat.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L21)


<a id="method-capi_7c4add17fbb1e0a8"></a>
## `qf16_mul_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |
| `s` | `fix16_t` | Параметр исходного C-объявления. |

```c
void qf16_mul_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

Умножить кватернион на скаляр

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_mul_s(dest := input_dest; q := input_q; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L33) · [fixquat.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L26) · [fixquat.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L27)


<a id="method-capi_5ca2106055515a97"></a>
## `qf16_norm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `const qf16 *` | Параметр исходного C-объявления. |

```c
fix16_t qf16_norm ( const qf16 * q )
```

Кватернионная норма

**Native result:** `fix16_t`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_norm(q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L56) · [fixquat.h:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L35) · [fixquat.h:36](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L36)


<a id="method-capi_ab3d6b934ae953d0"></a>
## `qf16_normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |

```c
void qf16_normalize ( qf16 * dest , const qf16 * q )
```

Нормализовать кватернион

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_normalize(dest := input_dest; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L62) · [fixquat.h:38](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L38) · [fixquat.h:39](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L39)


<a id="method-capi_f7e0c40787bdfe37"></a>
## `qf16_pow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `qf16 *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |
| `power` | `fix16_t` | Параметр исходного C-объявления. |

```c
void qf16_pow ( qf16 * dest , const qf16 * q , fix16_t power )
```

Степень кватерниона (возведение в степень)

Кватернионная мощность

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_pow(dest := input_dest; q := input_q; power := input_power)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L68) · [fixquat.h:41](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L41) · [fixquat.h:42](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L42)


<a id="method-capi_adf80ad7aeb7cb19"></a>
## `qf16_rotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v3d *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |
| `v` | `const v3d *` | Параметр исходного C-объявления. |

```c
void qf16_rotate ( v3d * dest , const qf16 * q , const v3d * v )
```

Поворот вектора с помощью кватерниона

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_rotate(dest := input_dest; q := input_q; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.h:55](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L55) · [fixquat.h:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L56)


<a id="method-capi_e895db2fac699dbc"></a>
## `qf16_to_matrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mf16 *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |

```c
void qf16_to_matrix ( mf16 * dest , const qf16 * q )
```

Единичный кватернион к матрице вращения

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_to_matrix(dest := input_dest; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.c:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L123) · [fixquat.h:52](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L52) · [fixquat.h:53](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L53)


<a id="method-capi_0080df7c5e529414"></a>
## `qf16_to_v3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `v3d *` | Параметр исходного C-объявления. |
| `q` | `const qf16 *` | Параметр исходного C-объявления. |

```c
static inline void qf16_to_v3d ( v3d * v , const qf16 * q )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\qf16_to_v3d(v := input_v; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixquat.h:66](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb07c74937b31e4f"></a>
## `v2d_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v2d *` | Параметр исходного C-объявления. |
| `a` | `const v2d *` | Параметр исходного C-объявления. |
| `b` | `const v2d *` | Параметр исходного C-объявления. |

```c
void v2d_add ( v2d * dest , const v2d * a , const v2d * b )
```

Основная арифметика

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v2d_add(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector2d.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L4) · [fixvector2d.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L13) · [fixvector2d.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L14)


<a id="method-capi_fd8c7329fd804b48"></a>
## `v2d_div_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v2d *` | Параметр исходного C-объявления. |
| `a` | `const v2d *` | Параметр исходного C-объявления. |
| `b` | `fix16_t` | Параметр исходного C-объявления. |

```c
void v2d_div_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v2d_div_s(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector2d.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0200870c1a405c7c"></a>
## `v2d_dot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const v2d *` | Параметр исходного C-объявления. |
| `b` | `const v2d *` | Параметр исходного C-объявления. |

```c
fix16_t v2d_dot ( const v2d * a , const v2d * b )
```

Скалярное произведение

**Native result:** `fix16_t`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v2d_dot(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector2d.c:40](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L40) · [fixvector2d.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L23) · [fixvector2d.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L24)


<a id="method-capi_cabe3f5691f8419f"></a>
## `v2d_mul_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v2d *` | Параметр исходного C-объявления. |
| `a` | `const v2d *` | Параметр исходного C-объявления. |
| `b` | `fix16_t` | Параметр исходного C-объявления. |

```c
void v2d_mul_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v2d_mul_s(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector2d.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_116d8407d7e2e312"></a>
## `v2d_norm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const v2d *` | Параметр исходного C-объявления. |

```c
fix16_t v2d_norm ( const v2d * a )
```

Норма

**Native result:** `fix16_t`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v2d_norm(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector2d.c:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L29) · [fixvector2d.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L19) · [fixvector2d.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L20)


<a id="method-capi_acaedb4ac69e43da"></a>
## `v2d_normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v2d *` | Параметр исходного C-объявления. |
| `a` | `const v2d *` | Параметр исходного C-объявления. |

```c
void v2d_normalize ( v2d * dest , const v2d * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v2d_normalize(dest := input_dest; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector2d.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e0f0da3ab9f40da"></a>
## `v2d_rotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v2d *` | Параметр исходного C-объявления. |
| `a` | `const v2d *` | Параметр исходного C-объявления. |
| `angle` | `fix16_t` | Параметр исходного C-объявления. |

```c
void v2d_rotate ( v2d * dest , const v2d * a , fix16_t angle )
```

Вращение (положительное направление = против часовой стрелки, угол в радианах)

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v2d_rotate(dest := input_dest; a := input_a; angle := input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector2d.c:46](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L46) · [fixvector2d.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L26) · [fixvector2d.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L27)


<a id="method-capi_5c8c60e05182f6b8"></a>
## `v2d_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v2d *` | Параметр исходного C-объявления. |
| `a` | `const v2d *` | Параметр исходного C-объявления. |
| `b` | `const v2d *` | Параметр исходного C-объявления. |

```c
void v2d_sub ( v2d * dest , const v2d * a , const v2d * b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v2d_sub(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector2d.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_001a2a64d8f1e3ef"></a>
## `v3d_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v3d *` | Параметр исходного C-объявления. |
| `a` | `const v3d *` | Параметр исходного C-объявления. |
| `b` | `const v3d *` | Параметр исходного C-объявления. |

```c
void v3d_add ( v3d * dest , const v3d * a , const v3d * b )
```

Основная арифметика

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v3d_add(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector3d.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L14) · [fixvector3d.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L15)


<a id="method-capi_b0f9f67632c9f374"></a>
## `v3d_cross`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v3d *` | Параметр исходного C-объявления. |
| `a` | `const v3d *` | Параметр исходного C-объявления. |
| `b` | `const v3d *` | Параметр исходного C-объявления. |

```c
void v3d_cross ( v3d * dest , const v3d * a , const v3d * b )
```

Перекрестное произведение

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v3d_cross(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector3d.c:49](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L49) · [fixvector3d.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L27) · [fixvector3d.h:28](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L28)


<a id="method-capi_ad09d934997d9760"></a>
## `v3d_div_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v3d *` | Параметр исходного C-объявления. |
| `a` | `const v3d *` | Параметр исходного C-объявления. |
| `b` | `fix16_t` | Параметр исходного C-объявления. |

```c
void v3d_div_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v3d_div_s(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector3d.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2a7f51042d2c690"></a>
## `v3d_dot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const v3d *` | Параметр исходного C-объявления. |
| `b` | `const v3d *` | Параметр исходного C-объявления. |

```c
fix16_t v3d_dot ( const v3d * a , const v3d * b )
```

Скалярное произведение

**Native result:** `fix16_t`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v3d_dot(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector3d.c:43](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L43) · [fixvector3d.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L24) · [fixvector3d.h:25](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L25)


<a id="method-capi_2eca95d81c0327c1"></a>
## `v3d_mul_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v3d *` | Параметр исходного C-объявления. |
| `a` | `const v3d *` | Параметр исходного C-объявления. |
| `b` | `fix16_t` | Параметр исходного C-объявления. |

```c
void v3d_mul_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v3d_mul_s(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector3d.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0bf8822bf94a129"></a>
## `v3d_norm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const v3d *` | Параметр исходного C-объявления. |

```c
fix16_t v3d_norm ( const v3d * a )
```

Норма

**Native result:** `fix16_t`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v3d_norm(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector3d.c:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L32) · [fixvector3d.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L20) · [fixvector3d.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L21)


<a id="method-capi_41ba0c60e8b9e45e"></a>
## `v3d_normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v3d *` | Параметр исходного C-объявления. |
| `a` | `const v3d *` | Параметр исходного C-объявления. |

```c
void v3d_normalize ( v3d * dest , const v3d * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v3d_normalize(dest := input_dest; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector3d.h:22](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9674cd49e2002f6a"></a>
## `v3d_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `v3d *` | Параметр исходного C-объявления. |
| `a` | `const v3d *` | Параметр исходного C-объявления. |
| `b` | `const v3d *` | Параметр исходного C-объявления. |

```c
void v3d_sub ( v3d * dest , const v3d * a , const v3d * b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\linear\libfixmatrix\v3d_sub(dest := input_dest; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fixvector3d.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
