# knowledge_extra:liblbfgs — справка по методам

Закреплённая версия исходников: `1.10.0 snapshot`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lbfgs`

Минимизируем сумму квадратов 16 чисел. Начальная точка из `lbfgs_malloc` заполнена нулями. Функция `evaluate` возвращает сумму и записывает удвоенные координаты как градиент. Подготовим место под значение и стандартные параметры, необязательные обработчик и контекст оставим пустыми.

```lm2
AtMinimum:
    @math.optimize\liblbfgs\lbfgsfloatval_t: point
    @math.optimize\liblbfgs\lbfgsfloatval_t: value
    math.optimize\liblbfgs\lbfgs_evaluate_t: evaluate
    math.optimize\liblbfgs\lbfgs_progress_t: progress
    @: context
    @math.optimize\liblbfgs\lbfgs_parameter_t: options
    return: int
    run:
        int: count := 16
        return: math.optimize\liblbfgs\lbfgs(count point value evaluate progress context options)
```

Код 2 означает, что минимум достигнут уже в начальной точке. Сумма равна нулю. Освободите точку через `lbfgs_free`.

[`lbfgs`](#method-capi_3269b6dba5e31cab)

## Практические примеры

- [Минимум квадратичной функции](#scenario-more_science_quadratic_minimum)

## Примеры вызовов

[`lbfgs_malloc`](#worked-capi_8e3faacc08ad183c)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_3269b6dba5e31cab"></a>
## `lbfgs`

Запустите оптимизацию L-BFGS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Количество переменных. |
| `x` | `@lbfgsfloatval_t` | array переменных. Клиентская программа может устанавливать значения по умолчанию для оптимизации и получать результат оптимизации через этот array. Этот array должен быть выделен function ::lbfgs_malloc для libLBFGS, построенного с включенной процедурой оптимизации SSE/SSE2 . Библиотека, созданная без SSE/SSE2 optimization, не имеет такого требования. |
| `ptr_fx` | `@lbfgsfloatval_t` | pointer на переменную, которая получает конечное значение целевой function для переменных. Для этого argument можно установить значение `NULL`, если конечное значение целевой function не требуется. |
| `proc_evaluate` | `lbfgs_evaluate_t` | callback для предоставления оценок function и градиента с учетом текущих значений переменных. Клиентская программа должна реализовать callback, совместимую с \ref lbfgs_evaluate_t, и передать pointer на callback. |
| `proc_progress` | `lbfgs_progress_t` | callback для получения прогресса (количества итераций, текущего значения целевой function) процесса минимизации. Для этого argument можно установить значение `NULL`, если отчет о ходе выполнения не нужен. |
| `instance` | `@` | Пользовательские данные для клиентской программы. callback получат значение этого argument. |
| `param` | `@lbfgs_parameter_t` | pointer на structure, представляющую parameter для оптимизации L-BFGS. Клиентская программа может установить для этого parameter значение `NULL`, чтобы использовать parameter по умолчанию. Вызовите function lbfgs_parameter_init(), чтобы заполнить structure значениями по умолчанию. |

**Тип результата LMX:** `int`.

```c
int lbfgs ( int n , lbfgsfloatval_t * x , lbfgsfloatval_t * ptr_fx , lbfgs_evaluate_t proc_evaluate , lbfgs_progress_t proc_progress , void * instance , lbfgs_parameter_t * param )
```

**Результат:** int status code. Эта function возвращает ноль, если процесс минимизации завершается без ошибки. Ненулевое значение указывает на ошибку.

**Форма вызова [`lbfgs`](../math.lm2#L37566):**

```lm2
math.optimize\liblbfgs\lbfgs(input_n input_x input_ptr_fx input_proc_evaluate input_proc_progress input_instance input_param)
```

**Реализация C:** [lbfgs.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-249)

Источник: [lbfgs.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-440) · [Адаптер LMX: math.lm2:37535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37535) · [lbfgs.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-477) · [Адаптер LMX: math.lm2:37535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37535)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:477 (liblbfgs: lbfgs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-477) · [Адаптер LMX: math.lm2:37535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37535)

<a id="scenario-more_science_quadratic_minimum"></a>
**Минимум квадратичной функции**

Минимизируем (x−3)²+(y+2)² из точки (0,0). Обратный вызов возвращает значение функции и её градиент — направления изменения по каждой координате.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_liblbfgs.lm2"

QuadraticMinimum:
    return: int
    run:
        @math.optimize\liblbfgs\lbfgsfloatval_t: x := math.optimize\lbfgs_malloc(2)
        math.optimize\liblbfgs\lbfgsfloatval_t: value
        Standard\assert(x != 0)
        x[0] := 0
        x[1] := 0
        math.optimize\liblbfgs\lbfgs_parameter_t: parameters
        math.optimize\lbfgs_parameter_init(@parameters)
        int: status := math.optimize\lbfgs(2 x @value LbfgsNative\quadraticObjective() 0 0 @parameters)
        Standard\assert(status = LbfgsNative\success())
        Standard\assert(math.fabs(x[0] - 3) < 1e-6 && math.fabs(x[1] + 2) < 1e-6)
        Standard\assert(value < 1e-12)
        math.optimize\lbfgs_free(x)
        Standard\puts("minimum = (3, -2); objective < 1e-12")
        return: 0
```

L-BFGS находит (3,−2) с допуском 10⁻⁶, значение функции меньше 10⁻¹². Освободим вектор, выделенный библиотекой.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quadratic_minimum.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quadratic_minimum.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_1dc3cc24d811870c"></a>
## `lbfgs_free`

Освободите array переменных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@lbfgsfloatval_t` | array переменных, выделенный function ::lbfgs_malloc. |

```c
void lbfgs_free ( lbfgsfloatval_t * x )
```

**Нативный результат:** `void`.

**Форма вызова [`lbfgs_free`](../math.lm2#L37586):**

```lm2
math.optimize\liblbfgs\lbfgs_free(input_x)
```

**Реализация C:** [lbfgs.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-239)

Источник: [lbfgs.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-510) · [Адаптер LMX: math.lm2:37581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37581) · [lbfgs.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-516) · [Адаптер LMX: math.lm2:37581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37581)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:516 (liblbfgs: lbfgs_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-516) · [Адаптер LMX: math.lm2:37581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37581)


<a id="method-capi_8e3faacc08ad183c"></a>
## `lbfgs_malloc`

Выделите array для переменных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Количество переменных. |

**Тип результата LMX:** `@lbfgsfloatval_t`.

```c
lbfgsfloatval_t * lbfgs_malloc ( int n )
```

**Нативный результат:** `lbfgsfloatval_t *`.

**Форма вызова [`lbfgs_malloc`](../math.lm2#L37482):**

```lm2
math.optimize\liblbfgs\lbfgs_malloc(input_n)
```

<a id="worked-capi_8e3faacc08ad183c"></a>
**Пример на LMX · `lbfgs_malloc`**

Сохраним адрес, возвращённый `lbfgs_malloc`, и проверим его перед обращением к данным.

```lm2
@math.optimize\liblbfgs\lbfgsfloatval_t: address := math.optimize\liblbfgs\lbfgs_malloc(n)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function выделяет array переменных для удобства function ::lbfgs; function требует array переменных, когда libLBFGS собирается с помощью процедур оптимизации SSE/SSE2 . Пользователю не обязательно использовать эту function для libLBFGS, созданного без оптимизации SSE/SSE2
.

</details>

**Реализация C:** [lbfgs.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-227)

Источник: [lbfgs.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-497) · [Адаптер LMX: math.lm2:37476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37476) · [lbfgs.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-508) · [Адаптер LMX: math.lm2:37476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37476)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:508 (liblbfgs: lbfgs_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-508) · [Адаптер LMX: math.lm2:37476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37476)


<a id="method-capi_e3835af35a545eca"></a>
## `lbfgs_parameter_init`

Инициализируйте parameter L-BFGS значениями по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `param` | `@lbfgs_parameter_t` | pointer на structure parameter. |

```c
void lbfgs_parameter_init ( lbfgs_parameter_t * param )
```

**Нативный результат:** `void`.

**Форма вызова [`lbfgs_parameter_init`](../math.lm2#L37576):**

```lm2
math.optimize\liblbfgs\lbfgs_parameter_init(input_param)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызовите эту function, чтобы заполнить structure parameter значениями по умолчанию и при необходимости перезаписать значения parameter.

</details>

**Реализация C:** [lbfgs.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-244)

Источник: [lbfgs.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-487) · [Адаптер LMX: math.lm2:37571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37571) · [lbfgs.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:37571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37571)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:495 (liblbfgs: lbfgs_parameter_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:37571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37571)


<a id="method-capi_e8f10d24b8998dfb"></a>
## `lbfgs_strerror`

Получите строковое описание кода возврата lbfgs().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Значение, возвращаемое функцией lbfgs(). |

**Тип результата LMX:** `const: @char`.

```c
const char * lbfgs_strerror ( int err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`lbfgs_strerror`](../math.lm2#L37472):**

```lm2
math.optimize\liblbfgs\lbfgs_strerror(input_err)
```

**Реализация C:** [lbfgs.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-647)

Источник: [lbfgs.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-518) · [Адаптер LMX: math.lm2:37466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37466) · [lbfgs.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-523) · [Адаптер LMX: math.lm2:37466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37466)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:523 (liblbfgs: lbfgs_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-523) · [Адаптер LMX: math.lm2:37466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37466)
