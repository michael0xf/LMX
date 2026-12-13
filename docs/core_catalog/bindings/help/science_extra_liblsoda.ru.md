# science_extra:liblsoda — справка по методам

Закреплённая версия исходников: `master snapshot retrieved 2026-11-25`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lsoda`

Зададим уравнение, в котором скорость убывания равна текущему значению со знаком минус. Вызовем `lsoda_prepare` для одного уравнения с производной `−y`. Начальные значения времени и функции равны 0 и 1.

```lm2
ExponentialDecay:
    @math\ode\liblsoda\struct_lsoda_context_t: solver
    @double: value
    @double: time
    return: int
    run:
        double: finish := 1.0
        return: math\ode\liblsoda\lsoda(solver value time finish)
```

Код 2 означает, что расчёт дошёл до времени 1. В `value` теперь около 0,367879, что соответствует экспоненциальному убыванию.

[`lsoda`](#method-capi_beaed5e4b0c57a46)

## Практические примеры

- [Интегрирование экспоненциального затухания](#scenario-more_science_exponential_decay)

## Примеры вызовов

[`lsoda`](#worked-capi_beaed5e4b0c57a46) · [`lsoda_free`](#worked-capi_fce998da4c5b1e9d) · [`lsoda_prepare`](#worked-capi_a540549d3eed5b8a)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_beaed5e4b0c57a46"></a>
## `lsoda`

интегрировать от t к tout в context ctx.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | Контекст решателя ОДУ с функцией производных, числом уравнений, пользовательскими данными и состоянием интегрирования. † |
| `y` | `@double` | Вектор neq зависимых переменных в текущий момент времени; интегрирование обновляет его. † |
| `t` | `@double` | Текущее время интегрирования на входе; на выходе — время, достигнутое решателем. † |
| `tout` | `double` | Запрашиваемое время результата, учитываемое согласно режиму интегрирования. † |

**Тип результата LMX:** `int`.

```c
int lsoda ( struct lsoda_context_t * ctx , double * y , double * t , double tout )
```

**Нативный результат:** `int`.

**Форма вызова [`lsoda`](../math.lm2#L37232):**

```lm2
math\ode\liblsoda\lsoda(input_ctx input_y input_t input_tout)
```

<a id="worked-capi_beaed5e4b0c57a46"></a>
**Пример на LMX · `lsoda`**

Продолжим решение от момента 1 до момента 2 с тем же состоянием решателя.

```lm2
double: nextTime := 2.0
int: status := math\ode\liblsoda\lsoda(solver value time nextTime)
int: reached := status = 2
```

Проверяем код до чтения обновлённого значения. При коде 2 можно использовать следующий отсчёт.

**Реализация C:** [lsoda.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-493)

Источник: [lsoda.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-490) · [lsoda.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:37218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37218)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

<a id="scenario-more_science_exponential_decay"></a>
**Интегрирование экспоненциального затухания**

Решим дифференциальное уравнение y′=−y с начальным условием y(0)=1 до времени 2. LSODA получает относительный допуск 10⁻⁹ и абсолютный 10⁻¹¹.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/science_extra_liblsoda.lm2"

ExponentialDecay:
    return: int
    run:
        math\ode\liblsoda\struct_lsoda_context_t: context
        math\ode\liblsoda\struct_lsoda_opt_t: options
        Standard\memset(@context 0 sizeof(context))
        Standard\memset(@options 0 sizeof(options))
        [1]double: rtol := [1e-9]
        [1]double: atol := [1e-11]
        [1]double: state := [1]
        double: time := 0
        context\function := LsodaNative\decayDerivative()
        context\neq := 1
        context\state := 1
        options\itask := 1
        options\rtol := @rtol[0]
        options\atol := @atol[0]
        Standard\assert(math\ode\lsoda_prepare(@context @options))
        Standard\assert(math\ode\lsoda(@context @state[0] @time 2) = 2)
        Standard\assert(context\state = 2 && time = 2)
        Standard\assert(math\fabs(state[0] - math\exp(-2.0)) < 2e-9)
        math\ode\lsoda_free(@context)
        Standard\puts("y(2) = exp(-2) within 2e-9")
        return: 0
```

Ответ согласуется с точным exp(−2) в пределах 2·10⁻⁹. Проверим успешное завершение и конечное время, затем освободим рабочую память решателя.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_186995b9895bbc05"></a>
## `lsoda_create_ctx`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@struct_lsoda_context_t`.

```c
struct lsoda_context_t * lsoda_create_ctx ( )
```

**Нативный результат:** `struct lsoda_context_t *`.

**Форма вызова `lsoda_create_ctx`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [lsoda.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-883)

Источник: [lsoda.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-43) · [Описание LMX: science_extra_liblsoda.lmx:43](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscience_extra_liblsoda.lmx&lang=ru#line-43)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_989a0dc62724e5e0"></a>
## `lsoda_create_opt`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@struct_lsoda_opt_t`.

```c
struct lsoda_opt_t * lsoda_create_opt ( )
```

**Нативный результат:** `struct lsoda_opt_t *`.

**Форма вызова `lsoda_create_opt`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [lsoda.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-889)

Источник: [lsoda.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-44) · [Описание LMX: science_extra_liblsoda.lmx:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscience_extra_liblsoda.lmx&lang=ru#line-44)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_fce998da4c5b1e9d"></a>
## `lsoda_free`

Уничтожьте context, обратите внимание, что memory, содержащая context, не освобождается, поскольку это может быть автоматическая переменная в stack вызывающего объекта.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | Контекст решателя ОДУ с функцией производных, числом уравнений, пользовательскими данными и состоянием интегрирования. † |

```c
void lsoda_free ( struct lsoda_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`lsoda_free`](../math.lm2#L37259):**

```lm2
math\ode\liblsoda\lsoda_free(input_ctx)
```

<a id="worked-capi_fce998da4c5b1e9d"></a>
**Пример на LMX · `lsoda_free`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    math\ode\liblsoda\lsoda_free(ctx)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `lsoda_free`.

**Реализация C:** [lsoda.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-467)

Источник: [lsoda.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-463) · [lsoda.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:37252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37252)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_8a5ab182ea4a8ad6"></a>
## `lsoda_free_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `@struct_lsoda_opt_t` | Настройки интегрирования: относительные и абсолютные допуски, режим задачи, ограничения шагов и порядка метода. † |

```c
void lsoda_free_opt ( struct lsoda_opt_t * opt )
```

**Нативный результат:** `void`.

**Форма вызова [`lsoda_free_opt`](../math.lm2#L37276):**

```lm2
math\ode\liblsoda\lsoda_free_opt(input_opt)
```

**Реализация C:** [lsoda.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-895)

Источник: [lsoda.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:37271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37271)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_a540549d3eed5b8a"></a>
## `lsoda_prepare`

готовит lsoda_context_t с опциями. используйте lsoda_free в context после того, как context больше не используется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | Контекст решателя ОДУ с функцией производных, числом уравнений, пользовательскими данными и состоянием интегрирования. † |
| `opt` | `@struct_lsoda_opt_t` | Настройки интегрирования: относительные и абсолютные допуски, режим задачи, ограничения шагов и порядка метода. † |

**Тип результата LMX:** `int`.

```c
int lsoda_prepare ( struct lsoda_context_t * ctx , struct lsoda_opt_t * opt )
```

**Нативный результат:** `int`.

**Форма вызова [`lsoda_prepare`](../math.lm2#L37247):**

```lm2
math\ode\liblsoda\lsoda_prepare(input_ctx input_opt)
```

<a id="worked-capi_a540549d3eed5b8a"></a>
**Пример на LMX · `lsoda_prepare`**

Сверим ответ `lsoda_prepare` с контрольным значением `expected` того же типа.

```lm2
int: observed := math\ode\liblsoda\lsoda_prepare(ctx opt)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

обратите внимание, что context можно повторно использовать для решения различных проблем, в этом случае вызовите lsoda_reset, прежде чем начинать решать новую проблему с помощью lsoda.

</details>

**Реализация C:** [lsoda.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-436)

Источник: [lsoda.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-427) · [lsoda.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:37237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37237)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_d9932705793db47b"></a>
## `lsoda_reset`

Чтобы повторно использовать context для другой проблемы (не продолжая текущую проблему!), вызовите lsoda_reset.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | Контекст решателя ОДУ с функцией производных, числом уравнений, пользовательскими данными и состоянием интегрирования. † |

```c
void lsoda_reset ( struct lsoda_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`lsoda_reset`](../math.lm2#L37266):**

```lm2
math\ode\liblsoda\lsoda_reset(input_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Все параметры сохраняются, новое memory allocation не производится.
эта function просто сбрасывает все внутренние переменные к значениям по умолчанию.

</details>

**Реализация C:** [lsoda.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-457)

Источник: [lsoda.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-450) · [lsoda.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:37252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37252)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)
