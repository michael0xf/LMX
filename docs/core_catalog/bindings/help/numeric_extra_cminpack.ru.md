# numeric_extra:cminpack — справка по методам

Закреплённая версия исходников: `1.3.15 / 49a7ea4e6edf`. Лицензия: Разрешительная лицензия MINPACK (требуется указание University of Chicago).

<a id="example"></a>
## Пример на LMX · `enorm`

Два отклонения модели от измерений равны 3 и 4. Запишем их подряд в массив чисел двойной точности и найдём общую длину вектора.

```lm2
ResidualLength:
    const: @double: residuals
    return: double
    run:
        int: count := 2
        return: math\fit\cminpack\enorm(count residuals)
```

Квадраты дают в сумме 25. Евклидова норма равна 5.

[`enorm`](#method-capi_a3b86c2a6774e584)

## Практические примеры

- [Корень нелинейного уравнения](#scenario-more_science_nonlinear_square_root)

## Примеры вызовов

[`dpmpar`](#worked-capi_aa549ecdc1e6355d) · [`hybrd1`](#worked-capi_2ba09feffb6cabc4)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_7774c65c31c0e1dd"></a>
## `chkder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Количество функций невязок. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `const: @double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `xp` | `@double` | В режиме 1 принимает соседнюю точку для вычисления функции вызывающей стороной перед проверкой производных в режиме 2. † |
| `fvecp` | `@double` | Значения функции в xp для проверки согласованности градиентов в режиме 2. † |
| `mode` | `int` | Выбирает фазу подготовки или проверки производных. † |
| `err` | `@double` | Оценки согласованности производных по функциям: около единицы означает согласие, около нуля — расхождение. † |

```c
void chkder ( int m , int n , const double * x , double * fvec , double * fjac , int ldfjac , double * xp , double * fvecp , int mode , double * err )
```

**Нативный результат:** `void`.

**Форма вызова [`chkder`](../math.lm2#L2577):**

```lm2
math\fit\cminpack\chkder(input_m input_n input_x input_fvec input_fjac input_ldfjac input_xp input_fvecp input_mode input_err)
```

**Реализация C:** [chkder.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fchkder.c&lang=ru#line-11)

Источник: [cminpack.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2556)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:311 (cminpack: chkder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2556)


<a id="method-capi_124d7695c502971c"></a>
## `covar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число переменных, равное порядку треугольного множителя. † |
| `r` | `@double` | Верхнетреугольный множитель QR на входе, заменяемый симметричной матрицей ковариации. † |
| `ldr` | `int` | Ведущий размер матрицы r в порядке столбцов. † |
| `ipvt` | `const: @int` | Перестановка ведущих столбцов для матричного разложения. † |
| `tol` | `double` | Относительный допуск диагонали для определения численного ранга треугольного множителя. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |

```c
void covar ( int n , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Нативный результат:** `void`.

**Форма вызова [`covar`](../math.lm2#L2767):**

```lm2
math\fit\cminpack\covar(input_n input_r input_ldr input_ipvt input_tol input_wa)
```

**Реализация C:** [covar.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar.c&lang=ru#line-6)

Источник: [cminpack.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-343) · [Адаптер LMX: math.lm2:2753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2753)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:343 (cminpack: covar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-343) · [Адаптер LMX: math.lm2:2753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2753)


<a id="method-capi_87fc9bbdeb00a280"></a>
## `covar1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Число наблюдений остатков для масштабирования оценки ковариации. † |
| `n` | `int` | Число переменных, равное порядку треугольного множителя. † |
| `fsumsq` | `double` | Сумма квадратов остатков для масштабирования ковариации обратной нормальной матрицы. † |
| `r` | `@double` | Верхнетреугольный множитель QR на входе, заменяемый симметричной матрицей ковариации. † |
| `ldr` | `int` | Ведущий размер матрицы r в порядке столбцов. † |
| `ipvt` | `const: @int` | Перестановка ведущих столбцов для матричного разложения. † |
| `tol` | `double` | Относительный допуск диагонали для определения численного ранга треугольного множителя. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |

**Тип результата LMX:** `int`.

```c
int covar1 ( int m , int n , double fsumsq , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Нативный результат:** `int`.

**Форма вызова [`covar1`](../math.lm2#L2600):**

```lm2
math\fit\cminpack\covar1(input_m input_n input_fsumsq input_r input_ldr input_ipvt input_tol input_wa)
```

**Реализация C:** [covar1.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar1.c&lang=ru#line-12)

Источник: [cminpack.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-354) · [Адаптер LMX: math.lm2:2582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2582)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:354 (cminpack: covar1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-354) · [Адаптер LMX: math.lm2:2582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2582)


<a id="method-capi_cdfb1223f9c4875b"></a>
## `dogleg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число переменных, равное порядку треугольного множителя. † |
| `r` | `const: @double` | Верхнетреугольный множитель QR в упакованном построчном виде. † |
| `lr` | `int` | Число доступных элементов упакованного r, не меньше n*(n+1)/2. † |
| `diag` | `const: @double` | Масштабные множители переменных оптимизации. † |
| `qtb` | `const: @double` | Первые n компонент произведения транспонированной Q на правую часть. † |
| `delta` | `double` | Верхняя граница евклидовой нормы диагонально масштабированного шага решения. † |
| `x` | `@double` | Принимает шаг dogleg в пределах масштабированной доверительной области. † |
| `wa1` | `@double` | Рабочий массив численного алгоритма. † |
| `wa2` | `@double` | Рабочий массив численного алгоритма. † |

```c
void dogleg ( int n , const double * r , int lr , const double * diag , const double * qtb , double delta , double * x , double * wa1 , double * wa2 )
```

**Нативный результат:** `void`.

**Форма вызова [`dogleg`](../math.lm2#L2551):**

```lm2
math\fit\cminpack\dogleg(input_n input_r input_lr input_diag input_qtb input_delta input_x input_wa1 input_wa2)
```

**Реализация C:** [dogleg.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdogleg.c&lang=ru#line-13)

Источник: [cminpack.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2534)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:359 (cminpack: dogleg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2534)


<a id="method-capi_aa549ecdc1e6355d"></a>
## `dpmpar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `int` | Выбор машинной константы: 1 — относительная точность, 2 — наименьшая положительная величина, 3 — наибольшая величина. † |

**Тип результата LMX:** `double`.

```c
double dpmpar ( int i )
```

**Нативный результат:** `double`.

**Форма вызова [`dpmpar`](../math.lm2#L2088):**

```lm2
math\fit\cminpack\dpmpar(input_i)
```

<a id="worked-capi_aa549ecdc1e6355d"></a>
**Пример на LMX · `dpmpar`**

Узнаем расстояние от единицы до следующего большего числа выбранного машинного формата.

```lm2
int: parameter := 1
double: epsilon := math\fit\cminpack\dpmpar(parameter)
```

Для стандартной двойной точности получим около 2,22 × 10⁻¹⁶.

**Реализация C:** [dpmpar.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdpmpar.c&lang=ru#line-9)

Источник: [cminpack.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2082)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:316 (cminpack: dpmpar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2082)


<a id="method-capi_a3b86c2a6774e584"></a>
## `enorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Количество компонентов вектора, для которого вычисляется норма. † |
| `x` | `const: @double` | Вектор для вычисления евклидовой нормы с защитой от переполнения и потери малых значений. † |

**Тип результата LMX:** `double`.

```c
double enorm ( int n , const double * x )
```

**Нативный результат:** `double`.

**Форма вызова [`enorm`](../math.lm2#L2529):**

```lm2
math\fit\cminpack\enorm(input_n input_x)
```

**Реализация C:** [enorm.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fenorm.c&lang=ru#line-98)

Источник: [cminpack.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:2522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2522)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:319 (cminpack: enorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:2522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2522)


<a id="method-capi_0938c6c6897a4a61"></a>
## `fdjac1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `const: @double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `ml` | `int` | Число поддиагоналей якобиана в предполагаемой ленточной структуре. † |
| `mu` | `int` | Число наддиагоналей якобиана в предполагаемой ленточной структуре. † |
| `epsfcn` | `double` | Оценка относительной ошибки функции для выбора шага конечной разности. † |
| `wa1` | `@double` | Рабочий массив численного алгоритма. † |
| `wa2` | `@double` | Рабочий массив численного алгоритма. † |

**Тип результата LMX:** `int`.

```c
int fdjac1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , const double * fvec , double * fjac , int ldfjac , int ml , int mu , double epsfcn , double * wa1 , double * wa2 )
```

**Нативный результат:** `int`.

**Форма вызова [`fdjac1`](../math.lm2#L2218):**

```lm2
math\fit\cminpack\fdjac1(input_fcn_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_ml input_mu input_epsfcn input_wa1 input_wa2)
```

Источник: [cminpack.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:2194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2194)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:334 (cminpack: fdjac1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:2194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2194)


<a id="method-capi_6597ddabd45c6292"></a>
## `fdjac2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `m` | `int` | Количество функций невязок. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `const: @double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `epsfcn` | `double` | Оценка относительной ошибки функции для выбора шага конечной разности. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |

**Тип результата LMX:** `int`.

```c
int fdjac2 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , const double * fvec , double * fjac , int ldfjac , double epsfcn , double * wa )
```

**Нативный результат:** `int`.

**Форма вызова [`fdjac2`](../math.lm2#L2115):**

```lm2
math\fit\cminpack\fdjac2(input_fcn_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_epsfcn input_wa)
```

Источник: [cminpack.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2093)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:325 (cminpack: fdjac2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2093)


<a id="method-capi_ac25b6f8d8f3096c"></a>
## `hybrd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `xtol` | `double` | Допуск относительного изменения приближения решения. † |
| `maxfev` | `int` | Максимальное допустимое число вычислений функции. † |
| `ml` | `int` | Число поддиагоналей якобиана в предполагаемой ленточной структуре. † |
| `mu` | `int` | Число наддиагоналей якобиана в предполагаемой ленточной структуре. † |
| `epsfcn` | `double` | Оценка относительной ошибки функции для выбора шага конечной разности. † |
| `diag` | `@double` | Масштабные множители переменных оптимизации. † |
| `mode` | `int` | Выбор внутреннего или заданного вызывающей стороной масштабирования переменных. † |
| `factor` | `double` | Множитель, определяющий начальную границу шага оптимизации. † |
| `nprint` | `int` | Интервал итераций для вызовов, сообщающих промежуточные приближения. † |
| `nfev` | `@int` | Число выполненных вычислений функции. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `r` | `@double` | Принимает упакованный верхнетреугольный множитель итогового QR-разложения приближённого якобиана. † |
| `lr` | `int` | Число доступных элементов упакованного r, не меньше n*(n+1)/2. † |
| `qtf` | `@double` | Преобразованный вектор невязок после применения ортогонального множителя. † |
| `wa1` | `@double` | Рабочий массив численного алгоритма. † |
| `wa2` | `@double` | Рабочий массив численного алгоритма. † |
| `wa3` | `@double` | Рабочий массив численного алгоритма. † |
| `wa4` | `@double` | Рабочий массив численного алгоритма. † |

**Тип результата LMX:** `int`.

```c
int hybrd ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double xtol , int maxfev , int ml , int mu , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Нативный результат:** `int`.

**Форма вызова [`hybrd`](../math.lm2#L2268):**

```lm2
math\fit\cminpack\hybrd(input_fcn_nn input_p input_n input_x input_fvec input_xtol input_maxfev input_ml input_mu input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Источник: [cminpack.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2223)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:223 (cminpack: hybrd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2223)


<a id="method-capi_2ba09feffb6cabc4"></a>
## `hybrd1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `tol` | `double` | Неотрицательный допуск сходимости для относительных критериев остановки упрощённого решателя. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |
| `lwa` | `int` | Число выделенных элементов рабочего массива решателя wa. † |

**Тип результата LMX:** `int`.

```c
int hybrd1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double tol , double * wa , int lwa )
```

**Нативный результат:** `int`.

**Форма вызова [`hybrd1`](../math.lm2#L2291):**

```lm2
math\fit\cminpack\hybrd1(input_fcn_nn input_p input_n input_x input_fvec input_tol input_wa input_lwa)
```

<a id="worked-capi_2ba09feffb6cabc4"></a>
**Пример на LMX · `hybrd1`**

Сверим ответ `hybrd1` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := math\fit\cminpack\hybrd1(fcn_nn p n x fvec tol wa lwa)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

Источник: [cminpack.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2273)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:215 (cminpack: hybrd1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2273)

<a id="scenario-more_science_nonlinear_square_root"></a>
**Корень нелинейного уравнения**

Найдём положительный корень x²−2=0 гибридным методом MINPACK. Начальное приближение 1 задаёт нужную ветвь; массив рабочей памяти для одной переменной содержит восемь элементов.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_cminpack.lm2"

NonlinearSquareRoot:
    return: int
    run:
        [1]double:
            x := [1]
            residual
        [8]double: work
        int: status := math\fit\hybrd1(CminpackNative\squareRootResidual() 0 1 @x[0] @residual[0] 1e-10 @work[0] 8)
        Standard\assert(status = 1)
        Standard\assert(math\fabs(x[0] - math\sqrt(2.0)) < 1e-10)
        Standard\assert(math\fabs(residual[0]) < 1e-12)
        Standard\puts("root of x^2 - 2 = sqrt(2); residual < 1e-12")
        return: 0
```

Получаем √2 с абсолютной ошибкой меньше 10⁻¹⁰. Проверим статус сходимости и невязку меньше 10⁻¹².

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_nonlinear_square_root.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_nonlinear_square_root.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_8171e2837f370054"></a>
## `hybrj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnder_nn` | `cminpack_funcder_nn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `xtol` | `double` | Допуск относительного изменения приближения решения. † |
| `maxfev` | `int` | Максимальное допустимое число вычислений функции. † |
| `diag` | `@double` | Масштабные множители переменных оптимизации. † |
| `mode` | `int` | Выбор внутреннего или заданного вызывающей стороной масштабирования переменных. † |
| `factor` | `double` | Множитель, определяющий начальную границу шага оптимизации. † |
| `nprint` | `int` | Интервал итераций для вызовов, сообщающих промежуточные приближения. † |
| `nfev` | `@int` | Число выполненных вычислений функции. † |
| `njev` | `@int` | Число выполненных вычислений матрицы Якоби. † |
| `r` | `@double` | Принимает упакованный верхнетреугольный множитель итогового QR-разложения приближённого якобиана. † |
| `lr` | `int` | Число доступных элементов упакованного r, не меньше n*(n+1)/2. † |
| `qtf` | `@double` | Преобразованный вектор невязок после применения ортогонального множителя. † |
| `wa1` | `@double` | Рабочий массив численного алгоритма. † |
| `wa2` | `@double` | Рабочий массив численного алгоритма. † |
| `wa3` | `@double` | Рабочий массив численного алгоритма. † |
| `wa4` | `@double` | Рабочий массив численного алгоритма. † |

**Тип результата LMX:** `int`.

```c
int hybrj ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double xtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Нативный результат:** `int`.

**Форма вызова [`hybrj`](../math.lm2#L2441):**

```lm2
math\fit\cminpack\hybrj(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_xtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Источник: [cminpack.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:2399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2399)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:241 (cminpack: hybrj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:2399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2399)


<a id="method-capi_7369ca7ac0515fd8"></a>
## `hybrj1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnder_nn` | `cminpack_funcder_nn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `tol` | `double` | Неотрицательный допуск сходимости для относительных критериев остановки упрощённого решателя. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |
| `lwa` | `int` | Число выделенных элементов рабочего массива решателя wa. † |

**Тип результата LMX:** `int`.

```c
int hybrj1 ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , double * wa , int lwa )
```

**Нативный результат:** `int`.

**Форма вызова [`hybrj1`](../math.lm2#L2394):**

```lm2
math\fit\cminpack\hybrj1(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_tol input_wa input_lwa)
```

Источник: [cminpack.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2372)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:233 (cminpack: hybrj1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2372)


<a id="method-capi_145d7be088dce97c"></a>
## `lmder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnder_mn` | `cminpack_funcder_mn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `m` | `int` | Количество функций невязок. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `ftol` | `double` | Допуск относительного уменьшения суммы квадратов невязок. † |
| `xtol` | `double` | Допуск относительного изменения приближения решения. † |
| `gtol` | `double` | Допуск ортогональности невязок столбцам матрицы Якоби. † |
| `maxfev` | `int` | Максимальное допустимое число вычислений функции. † |
| `diag` | `@double` | Масштабные множители переменных оптимизации. † |
| `mode` | `int` | Выбор внутреннего или заданного вызывающей стороной масштабирования переменных. † |
| `factor` | `double` | Множитель, определяющий начальную границу шага оптимизации. † |
| `nprint` | `int` | Интервал итераций для вызовов, сообщающих промежуточные приближения. † |
| `nfev` | `@int` | Число выполненных вычислений функции. † |
| `njev` | `@int` | Число выполненных вычислений матрицы Якоби. † |
| `ipvt` | `@int` | Перестановка ведущих столбцов для матричного разложения. † |
| `qtf` | `@double` | Преобразованный вектор невязок после применения ортогонального множителя. † |
| `wa1` | `@double` | Рабочий массив численного алгоритма. † |
| `wa2` | `@double` | Рабочий массив численного алгоритма. † |
| `wa3` | `@double` | Рабочий массив численного алгоритма. † |
| `wa4` | `@double` | Рабочий массив численного алгоритма. † |

**Тип результата LMX:** `int`.

```c
int lmder ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmder`](../math.lm2#L2367):**

```lm2
math\fit\cminpack\lmder(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Источник: [cminpack.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:2326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2326)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:282 (cminpack: lmder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:2326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2326)


<a id="method-capi_426e4f1dc54bb345"></a>
## `lmder1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnder_mn` | `cminpack_funcder_mn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `m` | `int` | Количество функций невязок. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `tol` | `double` | Неотрицательный допуск сходимости для относительных критериев остановки упрощённого решателя. † |
| `ipvt` | `@int` | Перестановка ведущих столбцов для матричного разложения. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |
| `lwa` | `int` | Число выделенных элементов рабочего массива решателя wa. † |

**Тип результата LMX:** `int`.

```c
int lmder1 ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Нативный результат:** `int`.

**Форма вызова [`lmder1`](../math.lm2#L2321):**

```lm2
math\fit\cminpack\lmder1(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Источник: [cminpack.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2296)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:273 (cminpack: lmder1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2296)


<a id="method-capi_ebba22cf594ca118"></a>
## `lmdif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `m` | `int` | Количество функций невязок. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `ftol` | `double` | Допуск относительного уменьшения суммы квадратов невязок. † |
| `xtol` | `double` | Допуск относительного изменения приближения решения. † |
| `gtol` | `double` | Допуск ортогональности невязок столбцам матрицы Якоби. † |
| `maxfev` | `int` | Максимальное допустимое число вычислений функции. † |
| `epsfcn` | `double` | Оценка относительной ошибки функции для выбора шага конечной разности. † |
| `diag` | `@double` | Масштабные множители переменных оптимизации. † |
| `mode` | `int` | Выбор внутреннего или заданного вызывающей стороной масштабирования переменных. † |
| `factor` | `double` | Множитель, определяющий начальную границу шага оптимизации. † |
| `nprint` | `int` | Интервал итераций для вызовов, сообщающих промежуточные приближения. † |
| `nfev` | `@int` | Число выполненных вычислений функции. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `ipvt` | `@int` | Перестановка ведущих столбцов для матричного разложения. † |
| `qtf` | `@double` | Преобразованный вектор невязок после применения ортогонального множителя. † |
| `wa1` | `@double` | Рабочий массив численного алгоритма. † |
| `wa2` | `@double` | Рабочий массив численного алгоритма. † |
| `wa3` | `@double` | Рабочий массив численного алгоритма. † |
| `wa4` | `@double` | Рабочий массив численного алгоритма. † |

**Тип результата LMX:** `int`.

```c
int lmdif ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double ftol , double xtol , double gtol , int maxfev , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmdif`](../math.lm2#L2163):**

```lm2
math\fit\cminpack\lmdif(input_fcn_mn input_p input_m input_n input_x input_fvec input_ftol input_xtol input_gtol input_maxfev input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Источник: [cminpack.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:2120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2120)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:261 (cminpack: lmdif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:2120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2120)


<a id="method-capi_cedcb3f6954005a6"></a>
## `lmdif1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `m` | `int` | Количество функций невязок. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `tol` | `double` | Неотрицательный допуск сходимости для относительных критериев остановки упрощённого решателя. † |
| `iwa` | `@int` | Целочисленный рабочий массив длины n для перестановки столбцов QR. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |
| `lwa` | `int` | Число выделенных элементов рабочего массива решателя wa. † |

**Тип результата LMX:** `int`.

```c
int lmdif1 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double tol , int * iwa , double * wa , int lwa )
```

**Нативный результат:** `int`.

**Форма вызова [`lmdif1`](../math.lm2#L2189):**

```lm2
math\fit\cminpack\lmdif1(input_fcn_mn input_p input_m input_n input_x input_fvec input_tol input_iwa input_wa input_lwa)
```

Источник: [cminpack.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:2168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2168)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:252 (cminpack: lmdif1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:2168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2168)


<a id="method-capi_18d5e629fc8b1c52"></a>
## `lmpar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Количество столбцов матрицы. † |
| `r` | `@double` | Входной верхнетреугольный множитель QR; нижний треугольник используется для транспонированного множителя расширенной системы. † |
| `ldr` | `int` | Ведущий размер матрицы r в порядке столбцов. † |
| `ipvt` | `const: @int` | Перестановка ведущих столбцов для матричного разложения. † |
| `diag` | `const: @double` | Масштабные множители переменных оптимизации. † |
| `qtb` | `const: @double` | Первые n компонент произведения транспонированной Q на правую часть. † |
| `delta` | `double` | Верхняя граница евклидовой нормы диагонально масштабированного шага решения. † |
| `par` | `@double` | Начальная неотрицательная оценка демпфирования Левенберга–Марквардта; принимает выбранный параметр демпфирования. † |
| `x` | `@double` | Принимает решение наименьших квадратов диагонально расширенной системы. † |
| `sdiag` | `@double` | Принимает диагональные элементы верхнетреугольного множителя расширенной системы. † |
| `wa1` | `@double` | Рабочий массив численного алгоритма. † |
| `wa2` | `@double` | Рабочий массив численного алгоритма. † |

```c
void lmpar ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double delta , double * par , double * x , double * sdiag , double * wa1 , double * wa2 )
```

**Нативный результат:** `void`.

**Форма вызова [`lmpar`](../math.lm2#L2725):**

```lm2
math\fit\cminpack\lmpar(input_n input_r input_ldr input_ipvt input_diag input_qtb input_delta input_par input_x input_sdiag input_wa1 input_wa2)
```

**Реализация C:** [lmpar.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Flmpar.c&lang=ru#line-11)

Источник: [cminpack.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-380) · [Адаптер LMX: math.lm2:2702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2702)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:380 (cminpack: lmpar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-380) · [Адаптер LMX: math.lm2:2702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2702)


<a id="method-capi_b23100bb9a977a8d"></a>
## `lmstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnderstr_mn` | `cminpack_funcderstr_mn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `m` | `int` | Количество функций невязок. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `ftol` | `double` | Допуск относительного уменьшения суммы квадратов невязок. † |
| `xtol` | `double` | Допуск относительного изменения приближения решения. † |
| `gtol` | `double` | Допуск ортогональности невязок столбцам матрицы Якоби. † |
| `maxfev` | `int` | Максимальное допустимое число вычислений функции. † |
| `diag` | `@double` | Масштабные множители переменных оптимизации. † |
| `mode` | `int` | Выбор внутреннего или заданного вызывающей стороной масштабирования переменных. † |
| `factor` | `double` | Множитель, определяющий начальную границу шага оптимизации. † |
| `nprint` | `int` | Интервал итераций для вызовов, сообщающих промежуточные приближения. † |
| `nfev` | `@int` | Число выполненных вычислений функции. † |
| `njev` | `@int` | Число выполненных вычислений матрицы Якоби. † |
| `ipvt` | `@int` | Перестановка ведущих столбцов для матричного разложения. † |
| `qtf` | `@double` | Преобразованный вектор невязок после применения ортогонального множителя. † |
| `wa1` | `@double` | Рабочий массив численного алгоритма. † |
| `wa2` | `@double` | Рабочий массив численного алгоритма. † |
| `wa3` | `@double` | Рабочий массив численного алгоритма. † |
| `wa4` | `@double` | Рабочий массив численного алгоритма. † |

**Тип результата LMX:** `int`.

```c
int lmstr ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmstr`](../math.lm2#L2517):**

```lm2
math\fit\cminpack\lmstr(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Источник: [cminpack.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-302) · [Адаптер LMX: math.lm2:2476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2476)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:302 (cminpack: lmstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-302) · [Адаптер LMX: math.lm2:2476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2476)


<a id="method-capi_0bc0c6425b59a728"></a>
## `lmstr1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnderstr_mn` | `cminpack_funcderstr_mn` | Обработчик вычисления нелинейных функций и, когда предусмотрено, их матрицы Якоби. † |
| `p` | `@` | Контекст приложения, передаваемый обработчику функции или матрицы Якоби. † |
| `m` | `int` | Количество функций невязок. † |
| `n` | `int` | Количество переменных оптимизации. † |
| `x` | `@double` | Текущий или проверяемый вектор переменных нелинейной задачи. † |
| `fvec` | `@double` | Вектор значений функций или невязок в текущей точке. † |
| `fjac` | `@double` | Матрица Якоби вектора функций или невязок. † |
| `ldfjac` | `int` | Старший размер хранилища матрицы Якоби. † |
| `tol` | `double` | Неотрицательный допуск сходимости для относительных критериев остановки упрощённого решателя. † |
| `ipvt` | `@int` | Перестановка ведущих столбцов для матричного разложения. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |
| `lwa` | `int` | Число выделенных элементов рабочего массива решателя wa. † |

**Тип результата LMX:** `int`.

```c
int lmstr1 ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Нативный результат:** `int`.

**Форма вызова [`lmstr1`](../math.lm2#L2471):**

```lm2
math\fit\cminpack\lmstr1(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Источник: [cminpack.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2446)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:294 (cminpack: lmstr1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2446)


<a id="method-capi_c2c36b97ffc4f9f5"></a>
## `qform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Количество строк матрицы. † |
| `n` | `int` | Количество столбцов матрицы. † |
| `q` | `@double` | Факторизованное представление Хаусхолдера на входе, заменяемое явной ортогональной матрицей Q. † |
| `ldq` | `int` | Ведущий размер массива q в порядке столбцов. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |

```c
void qform ( int m , int n , double * q , int ldq , double * wa )
```

**Нативный результат:** `void`.

**Форма вызова [`qform`](../math.lm2#L2677):**

```lm2
math\fit\cminpack\qform(input_m input_n input_q input_ldq input_wa)
```

**Реализация C:** [qform.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqform.c&lang=ru#line-10)

Источник: [cminpack.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:2666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2666)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:371 (cminpack: qform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:2666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2666)


<a id="method-capi_a50d792843e5bdbb"></a>
## `qrfac`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Количество строк матрицы. † |
| `n` | `int` | Количество столбцов матрицы. † |
| `a` | `@double` | Входная матрица, заменяемая QR-разложением и данными векторов Хаусхолдера. † |
| `lda` | `int` | Ведущий размер матрицы a в порядке столбцов. † |
| `pivot` | `int` | Использует ли QR-разложение выбор ведущих столбцов. † |
| `ipvt` | `@int` | Перестановка ведущих столбцов для матричного разложения. † |
| `lipvt` | `int` | Выделенная длина массива перестановок столбцов ipvt. † |
| `rdiag` | `@double` | Принимает диагональные элементы верхнетреугольного множителя R. † |
| `acnorm` | `@double` | Принимает евклидовы нормы исходных столбцов матрицы. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |

```c
void qrfac ( int m , int n , double * a , int lda , int pivot , int * ipvt , int lipvt , double * rdiag , double * acnorm , double * wa )
```

**Нативный результат:** `void`.

**Форма вызова [`qrfac`](../math.lm2#L2661):**

```lm2
math\fit\cminpack\qrfac(input_m input_n input_a input_lda input_pivot input_ipvt input_lipvt input_rdiag input_acnorm input_wa)
```

**Реализация C:** [qrfac.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrfac.c&lang=ru#line-12)

Источник: [cminpack.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-363) · [Адаптер LMX: math.lm2:2643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2643)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:363 (cminpack: qrfac)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-363) · [Адаптер LMX: math.lm2:2643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2643)


<a id="method-capi_1c4b0c1a60bf29d9"></a>
## `qrsolv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Количество столбцов матрицы. † |
| `r` | `@double` | Входной верхнетреугольный множитель QR; нижний треугольник используется для транспонированного множителя расширенной системы. † |
| `ldr` | `int` | Ведущий размер матрицы r в порядке столбцов. † |
| `ipvt` | `const: @int` | Перестановка ведущих столбцов для матричного разложения. † |
| `diag` | `const: @double` | Масштабные множители переменных оптимизации. † |
| `qtb` | `const: @double` | Первые n компонент произведения транспонированной Q на правую часть. † |
| `x` | `@double` | Принимает решение наименьших квадратов диагонально расширенной системы. † |
| `sdiag` | `@double` | Принимает диагональные элементы верхнетреугольного множителя расширенной системы. † |
| `wa` | `@double` | Рабочий массив численного алгоритма. † |

```c
void qrsolv ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double * x , double * sdiag , double * wa )
```

**Нативный результат:** `void`.

**Форма вызова [`qrsolv`](../math.lm2#L2748):**

```lm2
math\fit\cminpack\qrsolv(input_n input_r input_ldr input_ipvt input_diag input_qtb input_x input_sdiag input_wa)
```

**Реализация C:** [qrsolv.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrsolv.c&lang=ru#line-6)

Источник: [cminpack.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:2730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2730)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:367 (cminpack: qrsolv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:2730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2730)


<a id="method-capi_51818d7d8ba22d95"></a>
## `r1mpyq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Количество строк матрицы. † |
| `n` | `int` | Количество столбцов матрицы. † |
| `a` | `@double` | Матрица, изменяемая на месте ортогональными вращениями, закодированными в v и w. † |
| `lda` | `int` | Ведущий размер матрицы a в порядке столбцов. † |
| `v` | `const: @double` | Компактные параметры вращений Гивенса, возвращённые обновлением ранга один. † |
| `w` | `const: @double` | Компактные параметры вращений Гивенса, возвращённые обновлением ранга один. † |

```c
void r1mpyq ( int m , int n , double * a , int lda , const double * v , const double * w )
```

**Нативный результат:** `void`.

**Форма вызова [`r1mpyq`](../math.lm2#L2617):**

```lm2
math\fit\cminpack\r1mpyq(input_m input_n input_a input_lda input_v input_w)
```

**Реализация C:** [r1mpyq.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1mpyq.c&lang=ru#line-11)

Источник: [cminpack.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-377) · [Адаптер LMX: math.lm2:2605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2605)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:377 (cminpack: r1mpyq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-377) · [Адаптер LMX: math.lm2:2605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2605)


<a id="method-capi_714df8fa0032c0f6"></a>
## `r1updt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Количество строк матрицы. † |
| `n` | `int` | Количество столбцов матрицы. † |
| `s` | `@double` | Упакованная по столбцам нижнетрапециевидная матрица, заменяемая треугольным результатом обновления ранга один. † |
| `ls` | `int` | Выделенное число элементов упакованного s; требуется не меньше n*(2*m-n+1)/2. † |
| `u` | `const: @double` | Левый вектор длины m обновления ранга один u*v-транспонированное. † |
| `v` | `@double` | Вектор обновления длины n на входе; принимает параметры первого семейства вращений Гивенса. † |
| `w` | `@double` | Рабочий массив и выход параметров второго семейства вращений Гивенса. † |
| `sing` | `@int` | Принимает истинное значение при нулевом обновлённом диагональном элементе. † |

```c
void r1updt ( int m , int n , double * s , int ls , const double * u , double * v , double * w , int * sing )
```

**Нативный результат:** `void`.

**Форма вызова [`r1updt`](../math.lm2#L2638):**

```lm2
math\fit\cminpack\r1updt(input_m input_n input_s input_ls input_u input_v input_w input_sing)
```

**Реализация C:** [r1updt.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1updt.c&lang=ru#line-11)

Источник: [cminpack.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2622)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:374 (cminpack: r1updt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2622)


<a id="method-capi_0ae54311ed6ae7be"></a>
## `rwupdt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Количество столбцов матрицы. † |
| `r` | `@double` | Верхнетреугольная матрица, обновляемая после добавления строки w к QR-системе. † |
| `ldr` | `int` | Ведущий размер матрицы r в порядке столбцов. † |
| `w` | `const: @double` | Новая строка длины n для добавления к треугольной системе. † |
| `b` | `@double` | Первые n компонент правой части, преобразуемые на месте новыми вращениями Гивенса. † |
| `alpha` | `@double` | Последняя компонента правой части до и после применения новых вращений. † |
| `cos` | `@double` | Принимает косинусы новых вращений Гивенса. † |
| `sin` | `@double` | Принимает синусы новых вращений Гивенса. † |

```c
void rwupdt ( int n , double * r , int ldr , const double * w , double * b , double * alpha , double * cos , double * sin )
```

**Нативный результат:** `void`.

**Форма вызова [`rwupdt`](../math.lm2#L2697):**

```lm2
math\fit\cminpack\rwupdt(input_n input_r input_ldr input_w input_b input_alpha input_cos input_sin)
```

**Реализация C:** [rwupdt.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Frwupdt.c&lang=ru#line-11)

Источник: [cminpack.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-385) · [Адаптер LMX: math.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2682)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:385 (cminpack: rwupdt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-385) · [Адаптер LMX: math.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2682)
