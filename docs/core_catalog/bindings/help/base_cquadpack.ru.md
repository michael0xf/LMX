# base:cquadpack — справка по методам

Закреплённая версия исходников: `1.1.1`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lmx_quadpack_dqwgtc`

Нужен вес Коши в точке 3 при центре 1. Он равен единице, делённой на разность между точкой и центром. Остальные поля общей формы вызова здесь не используются.

```lm2
WeightedValue:
    return: double
    run:
        double: point := 3.0
        double: centre := 1.0
        double: unused2 := 0.0
        double: unused3 := 0.0
        double: unused4 := 0.0
        int: rule := 0
        double: weight := math\integrate\cquadpack\lmx_quadpack_dqwgtc(point centre unused2 unused3 unused4 rule)
        return: weight * 8.0
```

Вес равен 0,5. Поэтому вклад значения 8 в этой точке равен 4.

[`lmx_quadpack_dqwgtc`](#method-capi_1ac1cfcc2ebda39f)

## Практические примеры

- [Интеграл на бесконечном интервале](#scenario-more_science_infinite_decay_integral)

## Примеры вызовов

[`c99_quad_qmc_sobol`](#worked-capi_bfe184924f58ef50)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_7b935e9c40a7af12"></a>
## `c99_quad_dqagi`

inf=1: [связанный,+бесконечность); inf=-1: (-бесконечность,связка]; inf=2: вся реальная строка.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `c99_quad_1d_func` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `bound` | `double` | Конечная граница полуограниченного интервала интегрирования; не используется для всей вещественной прямой. † |
| `inf` | `int` | Выбор интервала: 1 — от bound до +бесконечности, -1 — от -бесконечности до bound, 2 — вся вещественная прямая. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |

**Тип результата LMX:** `double`.

```c
double c99_quad_dqagi ( c99_quad_1d_func func , double bound , int inf , double epsabs , double epsrel , double * abserr , int * neval , int * ier )
```

**Нативный результат:** `double`.

**Форма вызова [`c99_quad_dqagi`](../math.lm2#L3092):**

```lm2
math\integrate\cquadpack\c99_quad_dqagi(input_func input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier)
```

**Реализация C:** [quadrature_api.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-35)

Источник: [c99_quad.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3072) · [c99_quad.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3072)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_38c8a21c4af2c115"></a>
## `c99_quad_dqags`

Простые callback, соответствующие предлагаемому интерфейсу; используйте lmx_quadpack_*, когда callback требуются пользовательские данные. Недопустимые argument возвращают NAN и ier=6 при предоставлении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `c99_quad_1d_func` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |

**Тип результата LMX:** `double`.

```c
double c99_quad_dqags ( c99_quad_1d_func func , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier )
```

**Нативный результат:** `double`.

**Форма вызова [`c99_quad_dqags`](../math.lm2#L3046):**

```lm2
math\integrate\cquadpack\c99_quad_dqags(input_func input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier)
```

**Реализация C:** [quadrature_api.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-24)

Источник: [c99_quad.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:3025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3025) · [c99_quad.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:3025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3025)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_54d41e5bca757aee"></a>
## `c99_quad_dqk21`

Собственная подпрограмма точки CQUADPACK 21 называется G_K21, а не dqk21.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `c99_quad_1d_func` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |

**Тип результата LMX:** `double`.

```c
double c99_quad_dqk21 ( c99_quad_1d_func func , double a , double b , double * abserr , double * resabs , double * resasc )
```

**Нативный результат:** `double`.

**Форма вызова [`c99_quad_dqk21`](../math.lm2#L3067):**

```lm2
math\integrate\cquadpack\c99_quad_dqk21(input_func input_a input_b input_abserr input_resabs input_resasc)
```

**Реализация C:** [quadrature_api.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-46)

Источник: [c99_quad.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:3051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3051) · [c99_quad.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:3051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3051)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_bfe184924f58ef50"></a>
## `c99_quad_qmc_sobol`

Детерминированная квадратура Соболя на [0,1]^dim; нет вероятностной оценки ошибки. Эта удобная оболочка намеренно ограничивает яркость до 40; родной Соболь поддерживает до 1111. Недопустимые argument/результаты с неконечным подынтегральным выражением возвращают NAN. Первая выборка представляет собой полностью нулевую точку, поэтому особенности конечной точки требуют внимания.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `c99_quad_nd_func` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `dim` | `int` | Число координат каждого многомерного образца интегрирования Соболя. † |
| `num_samples` | `int` | Число образцов Соболя для оценки интеграла. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double c99_quad_qmc_sobol ( c99_quad_nd_func func , int dim , int num_samples , void * userdata )
```

**Нативный результат:** `double`.

**Форма вызова [`c99_quad_qmc_sobol`](../math.lm2#L3111):**

```lm2
math\integrate\cquadpack\c99_quad_qmc_sobol(input_func input_dim input_num_samples input_userdata)
```

<a id="worked-capi_bfe184924f58ef50"></a>
**Пример на LMX · `c99_quad_qmc_sobol`**

Измерим отклонение результата `c99_quad_qmc_sobol` от опорного значения `reference`.

```lm2
double: observed := math\integrate\cquadpack\c99_quad_qmc_sobol(func dim num_samples userdata)
double: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [quadrature_api.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-59)

Источник: [c99_quad.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:3097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3097) · [c99_quad.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:3097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3097)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_503910d32201e417"></a>
## `lmx_quadpack_G_K15`

Гаусса-Кронрода для интегрирования в конечном диапазоне.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_G_K15 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_G_K15`](../math.lm2#L3686):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

**Реализация C:** [dqk15.c:3 (G_K15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15.c&lang=ru#line-3)

Источник: [lmx_quadpack.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-11) · [Адаптер LMX: math.lm2:3668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668) · [lmx_quadpack.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-12) · [Адаптер LMX: math.lm2:3668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_4ad1d122c9cf0e29"></a>
## `lmx_quadpack_G_K15I`

Гаусса-Кронрода для интегрирования в бесконечном диапазоне.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `boun` | `double` | Конечная граница полуограниченного интервала интегрирования; не используется для всей вещественной прямой. † |
| `inf` | `int` | Выбор интервала: 1 — от bound до +бесконечности, -1 — от -бесконечности до bound, 2 — вся вещественная прямая. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_G_K15I ( lmx_quadpack_dq_function_type f , double boun , int inf , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_G_K15I`](../math.lm2#L3794):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15I(input_f input_boun input_inf input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

**Реализация C:** [dqk15i.c:3 (G_K15I)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15i.c&lang=ru#line-3)

Источник: [lmx_quadpack.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:3772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3772) · [lmx_quadpack.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:3772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3772)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_e8c5411c6cf317f1"></a>
## `lmx_quadpack_G_K15W`

Гаусса-Кронрода для интегрирования весовой function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `w` | `lmx_quadpack_G_K15W_w_callback` | Функция веса, вызываемая в узлах квадратуры с p1–p4 и kp; её значение умножает подынтегральную функцию. † |
| `p1` | `double` | Числовой параметр функции веса, передаваемый в w без изменений. † |
| `p2` | `double` | Числовой параметр функции веса, передаваемый в w без изменений. † |
| `p3` | `double` | Числовой параметр функции веса, передаваемый в w без изменений. † |
| `p4` | `double` | Числовой параметр функции веса, передаваемый в w без изменений. † |
| `kp` | `int` | Целочисленный выбор вида веса, передаваемый в w. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_G_K15W ( lmx_quadpack_dq_function_type f , double w ( ) , double p1 , double p2 , double p3 , double p4 , int kp , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_G_K15W`](../math.lm2#L3830):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15W(input_f input_w input_p1 input_p2 input_p3 input_p4 input_kp input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

**Реализация C:** [dqk15w.c:3 (G_K15W)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15w.c&lang=ru#line-3)

Источник: [lmx_quadpack.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:3799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3799) · [lmx_quadpack.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:3799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3799)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_2e6d36976c9173b7"></a>
## `lmx_quadpack_G_K21`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_G_K21 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_G_K21`](../math.lm2#L3697):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K21(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

**Реализация C:** [dqk21.c:3 (G_K21)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk21.c&lang=ru#line-3)

Источник: [lmx_quadpack.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:3668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_eec263c026e1be57"></a>
## `lmx_quadpack_G_K31`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_G_K31 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_G_K31`](../math.lm2#L3708):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K31(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

**Реализация C:** [dqk31.c:3 (G_K31)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk31.c&lang=ru#line-3)

Источник: [lmx_quadpack.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:3668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_64922beb7488b62e"></a>
## `lmx_quadpack_G_K41`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_G_K41 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_G_K41`](../math.lm2#L3719):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K41(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

**Реализация C:** [dqk41.c:5 (G_K41)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk41.c&lang=ru#line-5)

Источник: [lmx_quadpack.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:3668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_dba2592ecfa43e3e"></a>
## `lmx_quadpack_G_K51`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_G_K51 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_G_K51`](../math.lm2#L3730):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K51(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

**Реализация C:** [dqk51.c:5 (G_K51)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk51.c&lang=ru#line-5)

Источник: [lmx_quadpack.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:3668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_eb980b36bb702032"></a>
## `lmx_quadpack_G_K61`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_G_K61 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_G_K61`](../math.lm2#L3741):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K61(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

**Реализация C:** [dqk61.c:5 (G_K61)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk61.c&lang=ru#line-5)

Источник: [lmx_quadpack.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:3668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_a382b3fa4037ba3e"></a>
## `lmx_quadpack_dqag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `irule` | `int` | Выбор правила Гаусса–Кронрода из доступных правил на 15, 21, 31, 41, 51 и 61 узел. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqag ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , int irule , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqag`](../math.lm2#L3321):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqag(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqag.c:37 (dqag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqag.c&lang=ru#line-37)

Источник: [lmx_quadpack.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:3298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3298)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_219e355f12062827"></a>
## `lmx_quadpack_dqage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `irule` | `int` | Выбор правила Гаусса–Кронрода из доступных правил на 15, 21, 31, 41, 51 и 61 узел. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `last` | `@int` | Количество подынтервалов, сформированных адаптивным интегрированием. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqage ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , int irule , double * abserr , int * neval , int * ier , int * last , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqage`](../math.lm2#L3351):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqage(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_last input_user_data)
```

**Реализация C:** [dqage.c:29 (dqage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqage.c&lang=ru#line-29)

Источник: [lmx_quadpack.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:3326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3326)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_9389898cca6fcde1"></a>
## `lmx_quadpack_dqagi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `bound` | `double` | Конечная граница полуограниченного интервала интегрирования; не используется для всей вещественной прямой. † |
| `inf` | `int` | Выбор интервала: 1 — от bound до +бесконечности, -1 — от -бесконечности до bound, 2 — вся вещественная прямая. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqagi ( lmx_quadpack_dq_function_type f , double bound , int inf , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqagi`](../math.lm2#L3767):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqagi(input_f input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqagi.c:38 (dqagi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagi.c&lang=ru#line-38)

Источник: [lmx_quadpack.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:3746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3746)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

<a id="scenario-more_science_infinite_decay_integral"></a>
**Интеграл на бесконечном интервале**

Интегрируем exp(−x) от 0 до +∞. Параметр inf=1 выбирает правый бесконечный интервал, абсолютный и относительный допуски равны 10⁻¹⁰.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_cquadpack.lm2"

InfiniteDecayIntegral:
    return: int
    run:
        double: error
        int: evaluations
        int: status
        double: integral := math\integrate\lmx_quadpack_dqagi(QuadpackNative\exponentialIntegrand() 0 1 1e-10 1e-10 @error @evaluations @status 0)
        Standard\assert(status = 0 && evaluations > 0)
        Standard\assert(math\fabs(integral - 1) < 1e-9 && error < 1e-9)
        Standard\puts("integral exp(-x) on [0,+infinity) = 1 within 1e-9")
        return: 0
```

Точное значение равно 1. Проверим ошибку результата меньше 10⁻⁹, оценку ошибки меньше 10⁻⁹ и успешный статус адаптивного интегратора.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_72153020ea6b03ef"></a>
## `lmx_quadpack_dqagp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `npts2` | `int` | Число заданных внутренних точек разбиения плюс две границы интервала. † |
| `points` | `@double` | Положения внутренних особенностей или разрывов для разбиения интервала. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqagp ( lmx_quadpack_dq_function_type f , double a , double b , int npts2 , double * points , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqagp`](../math.lm2#L3663):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqagp(input_f input_a input_b input_npts2 input_points input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqagp.c:35 (dqagp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagp.c&lang=ru#line-35)

Источник: [lmx_quadpack.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:3638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3638)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_81215fa712490452"></a>
## `lmx_quadpack_dqags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqags ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqags`](../math.lm2#L3425):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqags(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqags.c:29 (dqags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqags.c&lang=ru#line-29)

Источник: [lmx_quadpack.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:3404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3404)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_440b608fb8f9d7e0"></a>
## `lmx_quadpack_dqawc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `c` | `double` | Положение полюса главного значения Коши в весе 1/(x-c). † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqawc ( lmx_quadpack_dq_function_type f , double a , double b , double c , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqawc`](../math.lm2#L3239):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawc(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqawc.c:25 (dqawc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawc.c&lang=ru#line-25)

Источник: [lmx_quadpack.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:3216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3216)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_0f4ff5e7194ca835"></a>
## `lmx_quadpack_dqawce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `c` | `double` | Положение полюса главного значения Коши в весе 1/(x-c). † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqawce ( lmx_quadpack_dq_function_type f , double a , double b , double c , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqawce`](../math.lm2#L3253):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawce(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqawce.c:25 (dqawce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawce.c&lang=ru#line-25)

Источник: [lmx_quadpack.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:3216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3216)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_1fbd99f93a607102"></a>
## `lmx_quadpack_dqawf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `omega` | `double` | Частотный параметр осциллирующей весовой функции интегрирования. † |
| `integr` | `int` | Выбор осциллирующего веса: 1 — косинус, 2 — синус. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqawf ( lmx_quadpack_dq_function_type f , double a , double omega , int integr , double epsabs , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqawf`](../math.lm2#L3633):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawf(input_f input_a input_omega input_integr input_epsabs input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqawf.c:26 (dqawf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawf.c&lang=ru#line-26)

Источник: [lmx_quadpack.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:3612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3612)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_aafa8fef1ef45378"></a>
## `lmx_quadpack_dqawfe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `omega` | `double` | Частотный параметр осциллирующей весовой функции интегрирования. † |
| `integr` | `int` | Выбор осциллирующего веса: 1 — косинус, 2 — синус. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `limlst` | `int` | Максимальное число сохраняемых и суммируемых циклов интегрирования Фурье. † |
| `maxp1` | `int` | Максимальное число уровней длины интервала для хранения моментов Чебышёва. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `rslst` | `@double` | Принимает оценки интегралов отдельных циклов. † |
| `erlist` | `@double` | Принимает оценки абсолютной ошибки отдельных циклов. † |
| `ierlst` | `@int` | Принимает диагностические коды отдельных циклов. † |
| `chebmo` | `@@double` | Повторно используемая таблица моментов Чебышёва по уровню длины интервала и порядку момента. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqawfe ( lmx_quadpack_dq_function_type f , double a , double omega , int integr , double epsabs , int limlst , int maxp1 , double * abserr , int * neval , int * ier , double * rslst , double * erlist , int * ierlst , double * * chebmo , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqawfe`](../math.lm2#L3607):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawfe(input_f input_a input_omega input_integr input_epsabs input_limlst input_maxp1 input_abserr input_neval input_ier input_rslst input_erlist input_ierlst input_chebmo input_user_data)
```

**Реализация C:** [dqawfe.c:29 (dqawfe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawfe.c&lang=ru#line-29)

Источник: [lmx_quadpack.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3574)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_e6e672d3c4396ba9"></a>
## `lmx_quadpack_dqawo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `omega` | `double` | Частотный параметр осциллирующей весовой функции интегрирования. † |
| `integr` | `int` | Выбор осциллирующего веса: 1 — косинус, 2 — синус. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqawo ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqawo`](../math.lm2#L3506):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawo(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqawo.c:6 (dqawo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawo.c&lang=ru#line-6)

Источник: [lmx_quadpack.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:3481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3481)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_a4952e18580db977"></a>
## `lmx_quadpack_dqaws`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `alfa` | `double` | Алгебраический показатель у левой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Алгебраический показатель у правой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `wgtfunc` | `int` | Выбор граничного веса: 1 — только алгебраический, 2 добавляет log(x-a), 3 — log(b-x), 4 — оба. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqaws ( lmx_quadpack_dq_function_type f , double a , double b , double alfa , double beta , int wgtfunc , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqaws`](../math.lm2#L3383):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqaws(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqaws.c:29 (dqaws)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqaws.c&lang=ru#line-29)

Источник: [lmx_quadpack.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:3356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3356)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_b02dabc0d587e44b"></a>
## `lmx_quadpack_dqawse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `alfa` | `double` | Алгебраический показатель у левой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Алгебраический показатель у правой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `wgtfunc` | `int` | Выбор граничного веса: 1 — только алгебраический, 2 добавляет log(x-a), 3 — log(b-x), 4 — оба. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqawse ( lmx_quadpack_dq_function_type f , double a , double b , double alfa , double beta , int wgtfunc , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqawse`](../math.lm2#L3399):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawse(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqawse.c:29 (dqawse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawse.c&lang=ru#line-29)

Источник: [lmx_quadpack.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:3356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3356)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_cd789348e974e9da"></a>
## `lmx_quadpack_dqc25c`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `c` | `double` | Положение полюса главного значения Коши в весе 1/(x-c). † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `krul` | `@int` | Обновляемый счётчик применения правил, различающий обычное вычисление Гаусса–Кронрода и особую ветвь Кленшоу–Кёртиса. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqc25c ( lmx_quadpack_dq_function_type f , double a , double b , double c , double * abserr , int * krul , int * neval , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqc25c`](../math.lm2#L3569):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25c(input_f input_a input_b input_c input_abserr input_krul input_neval input_user_data)
```

**Реализация C:** [dqc25c.c:23 (dqc25c)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25c.c&lang=ru#line-23)

Источник: [lmx_quadpack.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:3549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3549)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_7aa5e37a0eea92f0"></a>
## `lmx_quadpack_dqc25o`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `omega` | `double` | Частотный параметр осциллирующей весовой функции интегрирования. † |
| `integr` | `int` | Выбор осциллирующего веса: 1 — косинус, 2 — синус. † |
| `nrmom` | `int` | Уровень разбиения, задающий текущую длину интервала для повторного использования моментов. † |
| `maxp1` | `int` | Максимальное число уровней длины интервала для хранения моментов Чебышёва. † |
| `ksave` | `int` | Признак повторного использования моментов, вычисленных для соседнего интервала той же длины. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `resabs` | `@double` | Квадратурная оценка интеграла абсолютного значения подынтегральной функции. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `momcom` | `@int` | Текущее число вычисленных уровней моментов, обновляемое при добавлении новых уровней. † |
| `chebmo` | `@@double` | Повторно используемая таблица моментов Чебышёва по уровню длины интервала и порядку момента. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqc25o ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , int nrmom , int maxp1 , int ksave , double * abserr , int * neval , double * resabs , double * resasc , int * momcom , double * * chebmo , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqc25o`](../math.lm2#L3544):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25o(input_f input_a input_b input_omega input_integr input_nrmom input_maxp1 input_ksave input_abserr input_neval input_resabs input_resasc input_momcom input_chebmo input_user_data)
```

**Реализация C:** [dqc25o.c:5 (dqc25o)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25o.c&lang=ru#line-5)

Источник: [lmx_quadpack.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:3511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3511)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_ac5d8c554e2f2dc9"></a>
## `lmx_quadpack_dqc25s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `bl` | `double` | Левая граница текущего подынтервала интегрирования. † |
| `br` | `double` | Правая граница текущего подынтервала интегрирования. † |
| `alfa` | `double` | Алгебраический показатель у левой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Алгебраический показатель у правой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `ri` | `@[]double` | Вычисленные моменты Чебышёва алгебраического веса левой границы для граничной квадратуры. † |
| `rj` | `@[]double` | Вычисленные моменты Чебышёва алгебраического веса правой границы для граничной квадратуры. † |
| `rg` | `@[]double` | Вычисленные моменты Чебышёва логарифмического веса левой границы для граничной квадратуры. † |
| `rh` | `@[]double` | Вычисленные моменты Чебышёва логарифмического веса правой границы для граничной квадратуры. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `resasc` | `@double` | Квадратурная оценка абсолютного отклонения от среднего по интервалу. † |
| `wgtfunc` | `int` | Выбор граничного веса: 1 — только алгебраический, 2 добавляет log(x-a), 3 — log(b-x), 4 — оба. † |
| `nev` | `@int` | Принимает число вычислений подынтегральной функции на этом подынтервале. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqc25s ( lmx_quadpack_dq_function_type f , double a , double b , double bl , double br , double alfa , double beta , double ri [ ] , double rj [ ] , double rg [ ] , double rh [ ] , double * abserr , double * resasc , int wgtfunc , int * nev , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqc25s`](../math.lm2#L3293):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25s(input_f input_a input_b input_bl input_br input_alfa input_beta input_ri input_rj input_rg input_rh input_abserr input_resasc input_wgtfunc input_nev input_user_data)
```

**Реализация C:** [dqc25s.c:3 (dqc25s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25s.c&lang=ru#line-3)

Источник: [lmx_quadpack.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3258)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_cc67f6ee532b4a27"></a>
## `lmx_quadpack_dqcheb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@double` | Одиннадцать заранее вычисленных косинусных узлов преобразования Чебышёва степеней 12/24. † |
| `fval` | `@double` | Двадцать пять отсчётов функции с весами концов, изменяемых как рабочая память преобразования. † |
| `cheb12` | `@double` | Принимает тринадцать коэффициентов Чебышёва аппроксимации степени 12. † |
| `cheb24` | `@double` | Принимает двадцать пять коэффициентов Чебышёва аппроксимации степени 24. † |

```c
void lmx_quadpack_dqcheb ( double * x , double * fval , double * cheb12 , double * cheb24 )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_quadpack_dqcheb`](../math.lm2#L3864):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqcheb(input_x input_fval input_cheb12 input_cheb24)
```

**Реализация C:** [dqcheb.c:3 (dqcheb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqcheb.c&lang=ru#line-3)

Источник: [lmx_quadpack.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:3853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3853)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_77bfb95c3e90f9c8"></a>
## `lmx_quadpack_dqext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `@int` | Индекс последнего активного элемента эпсилон-таблицы, начиная с нуля; обновляется при сокращении таблицы. † |
| `epstab` | `@[]double` | Изменяемая таблица эпсилон-алгоритма с последовательными оценками интеграла и экстраполяциями. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `res3la` | `@[]double` | История трёх последних экстраполированных результатов для оценки ошибки. † |
| `nres` | `@int` | Счётчик вызовов экстраполяции, увеличиваемый этой процедурой. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqext ( int * n , double epstab [ ] , double * abserr , double res3la [ ] , int * nres )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqext`](../math.lm2#L3848):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqext(input_n input_epstab input_abserr input_res3la input_nres)
```

**Реализация C:** [dqext.c:4 (dqext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqext.c&lang=ru#line-4)

Источник: [lmx_quadpack.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3835) · [dqext.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqext.c&lang=ru#line-4)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_09e8995e5e6c6360"></a>
## `lmx_quadpack_dqfour`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `omega` | `double` | Частотный параметр осциллирующей весовой функции интегрирования. † |
| `integr` | `int` | Выбор осциллирующего веса: 1 — косинус, 2 — синус. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `icall` | `int` | Признак первого или повторного вызова: первый инициализирует хранилище моментов, следующие могут использовать его снова. † |
| `maxp1` | `int` | Максимальное число уровней длины интервала для хранения моментов Чебышёва. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `momcom` | `@int` | Текущее число вычисленных уровней моментов, обновляемое при добавлении новых уровней. † |
| `chebmo` | `@@double` | Повторно используемая таблица моментов Чебышёва по уровню длины интервала и порядку момента. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqfour ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , double epsabs , double epsrel , int icall , int maxp1 , double * abserr , int * neval , int * ier , int * momcom , double * * chebmo , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqfour`](../math.lm2#L3476):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqfour(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_icall input_maxp1 input_abserr input_neval input_ier input_momcom input_chebmo input_user_data)
```

**Реализация C:** [dqfour.c:33 (dqfour)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqfour.c&lang=ru#line-33)

Источник: [lmx_quadpack.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:3443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3443)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_02c064fd694cb0a5"></a>
## `lmx_quadpack_dqmomo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alfa` | `double` | Алгебраический показатель у левой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Алгебраический показатель у правой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `ri` | `@[]double` | Хранилище моментов Чебышёва алгебраического веса левой границы для граничной квадратуры. † |
| `rj` | `@[]double` | Хранилище моментов Чебышёва алгебраического веса правой границы для граничной квадратуры. † |
| `rg` | `@[]double` | Хранилище моментов Чебышёва логарифмического веса левой границы для граничной квадратуры. † |
| `rh` | `@[]double` | Хранилище моментов Чебышёва логарифмического веса правой границы для граничной квадратуры. † |
| `wgtfunc` | `int` | Выбор граничного веса: 1 — только алгебраический, 2 добавляет log(x-a), 3 — log(b-x), 4 — оба. † |

```c
void lmx_quadpack_dqmomo ( double alfa , double beta , double ri [ ] , double rj [ ] , double rg [ ] , double rh [ ] , int wgtfunc )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_quadpack_dqmomo`](../math.lm2#L3132):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqmomo(input_alfa input_beta input_ri input_rj input_rg input_rh input_wgtfunc)
```

**Реализация C:** [dqmomo.c:5 (dqmomo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqmomo.c&lang=ru#line-5)

Источник: [lmx_quadpack.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3116)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_aae7fd6985114d60"></a>
## `lmx_quadpack_dqng`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Обработчик подынтегральной функции для квадратурного алгоритма. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `epsabs` | `double` | Требуемый допуск абсолютной ошибки оценки интеграла. † |
| `epsrel` | `double` | Требуемый допуск относительной ошибки оценки интеграла. † |
| `abserr` | `@double` | Оценка абсолютной ошибки численного интеграла. † |
| `neval` | `@int` | Количество выполненных вычислений подынтегральной функции. † |
| `ier` | `@int` | Код состояния с результатом сходимости или проблемой интегрирования. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqng ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqng`](../math.lm2#L3438):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqng(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

**Реализация C:** [dqng.c:5 (dqng)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqng.c&lang=ru#line-5)

Источник: [lmx_quadpack.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:3404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3404)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_60c93f9fa0e1d57b"></a>
## `lmx_quadpack_dqsort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `limit` | `int` | Максимальное число записей адаптивных подынтервалов в массивах упорядочения ошибок. † |
| `last` | `int` | Количество подынтервалов, сформированных адаптивным интегрированием. † |
| `maxerr` | `@int` | Индекс выбранной наибольшей оставшейся ошибки в elist, обновляемый после упорядочения. † |
| `ermax` | `@double` | Принимает elist[maxerr], оценку ошибки для следующего разбиения. † |
| `elist` | `@[]double` | Оценки абсолютной ошибки текущих подынтервалов. † |
| `iord` | `@[]int` | Массив индексов подынтервалов, поддерживаемый по убыванию ошибки. † |
| `nrmax` | `@int` | Позиция в упорядоченном списке индексов ошибок для выбора maxerr. † |

```c
void lmx_quadpack_dqsort ( int limit , int last , int * maxerr , double * ermax , double elist [ ] , int iord [ ] , int * nrmax )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_quadpack_dqsort`](../math.lm2#L3211):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqsort(input_limit input_last input_maxerr input_ermax input_elist input_iord input_nrmax)
```

**Реализация C:** [dqsort.c:5 (dqsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqsort.c&lang=ru#line-5)

Источник: [lmx_quadpack.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:3195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3195)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_1ac1cfcc2ebda39f"></a>
## `lmx_quadpack_dqwgtc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Координата интегрирования для вычисления веса. † |
| `c` | `double` | Положение полюса главного значения Коши в весе 1/(x-c). † |
| `p2` | `double` | Неиспользуемый параметр совместимости общего интерфейса функции веса. † |
| `p3` | `double` | Неиспользуемый параметр совместимости общего интерфейса функции веса. † |
| `p4` | `double` | Неиспользуемый параметр совместимости общего интерфейса функции веса. † |
| `kp` | `int` | Неиспользуемый выбор вида веса для совместимости с общим интерфейсом. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqwgtc ( double x , double c , double p2 , double p3 , double p4 , int kp )
```

**Нативный результат:** `double`.

**Пример LMX:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgtc(3.0 1.0 0.0 0.0 0.0 0)
```

Ожидаемый результат — `0.5`.

**Форма вызова [`lmx_quadpack_dqwgtc`](../math.lm2#L3171):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgtc(input_x input_c input_p2 input_p3 input_p4 input_kp)
```

**Реализация C:** [dqwgt.c:5 (dqwgtc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-5)

Источник: [lmx_quadpack.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:3156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3156)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_fd00fcd6e99cabca"></a>
## `lmx_quadpack_dqwgto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Координата интегрирования для вычисления веса. † |
| `omega` | `double` | Частотный параметр осциллирующей весовой функции интегрирования. † |
| `p2` | `double` | Неиспользуемый параметр совместимости общего интерфейса функции веса. † |
| `p3` | `double` | Неиспользуемый параметр совместимости общего интерфейса функции веса. † |
| `p4` | `double` | Неиспользуемый параметр совместимости общего интерфейса функции веса. † |
| `integr` | `int` | Выбор осциллирующего веса: 1 — косинус, 2 — синус. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqwgto ( double x , double omega , double p2 , double p3 , double p4 , int integr )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqwgto`](../math.lm2#L3190):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgto(input_x input_omega input_p2 input_p3 input_p4 input_integr)
```

**Реализация C:** [dqwgt.c:10 (dqwgto)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-10)

Источник: [lmx_quadpack.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:3175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3175)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_33fa07ad58d3ad1a"></a>
## `lmx_quadpack_dqwgts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Координата интегрирования для вычисления веса. † |
| `a` | `double` | Первый конец интервала интегрирования. † |
| `b` | `double` | Второй конец интервала интегрирования. † |
| `alpha` | `double` | Алгебраический показатель у левой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Алгебраический показатель у правой границы в весе (x-a)^alpha*(b-x)^beta. † |
| `integr` | `int` | Выбор граничного веса: 1 — только алгебраический, 2 добавляет log(x-a), 3 — log(b-x), 4 — оба. † |

**Тип результата LMX:** `double`.

```c
double lmx_quadpack_dqwgts ( double x , double a , double b , double alpha , double beta , int integr )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_quadpack_dqwgts`](../math.lm2#L3152):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgts(input_x input_a input_b input_alpha input_beta input_integr)
```

**Реализация C:** [dqwgt.c:21 (dqwgts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-21)

Источник: [lmx_quadpack.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:3137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3137)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)
