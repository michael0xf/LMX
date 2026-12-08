# science_extra:liblsoda — справка по методам

Закреплённая версия исходников: `master snapshot retrieved 2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_beaed5e4b0c57a46"></a>
## `lsoda`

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

интегрировать от t к tout в context ctx.

**Нативный результат:** `int`.

**Форма вызова [`lsoda`](../math.lm2#L37582):**

```lm2
math\ode\liblsoda\lsoda(input_ctx input_y input_t input_tout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lsoda.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-493)

Источник: [lsoda.c:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L490) · [lsoda.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L39)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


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

Источник: [lsoda.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

Источник: [lsoda.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_fce998da4c5b1e9d"></a>
## `lsoda_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | Контекст решателя ОДУ с функцией производных, числом уравнений, пользовательскими данными и состоянием интегрирования. † |

```c
void lsoda_free ( struct lsoda_context_t * ctx )
```

Уничтожьте context, обратите внимание, что memory, содержащая context, не освобождается, поскольку это может быть автоматическая переменная в stack вызывающего объекта.

**Нативный результат:** `void`.

**Форма вызова [`lsoda_free`](../math.lm2#L37606):**

```lm2
math\ode\liblsoda\lsoda_free(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lsoda.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-467)

Источник: [lsoda.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L463) · [lsoda.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L40)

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

**Форма вызова [`lsoda_free_opt`](../math.lm2#L37621):**

```lm2
math\ode\liblsoda\lsoda_free_opt(input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lsoda.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-895)

Источник: [lsoda.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L41)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_a540549d3eed5b8a"></a>
## `lsoda_prepare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | Контекст решателя ОДУ с функцией производных, числом уравнений, пользовательскими данными и состоянием интегрирования. † |
| `opt` | `@struct_lsoda_opt_t` | Настройки интегрирования: относительные и абсолютные допуски, режим задачи, ограничения шагов и порядка метода. † |

**Тип результата LMX:** `int`.

```c
int lsoda_prepare ( struct lsoda_context_t * ctx , struct lsoda_opt_t * opt )
```

готовит lsoda_context_t с опциями. используйте lsoda_free в context после того, как context больше не используется.

обратите внимание, что context можно повторно использовать для решения различных проблем, в этом случае вызовите lsoda_reset, прежде чем начинать решать новую проблему с помощью lsoda.

**Нативный результат:** `int`.

**Форма вызова [`lsoda_prepare`](../math.lm2#L37595):**

```lm2
math\ode\liblsoda\lsoda_prepare(input_ctx input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lsoda.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-436)

Источник: [lsoda.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L427) · [lsoda.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L37)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)


<a id="method-capi_d9932705793db47b"></a>
## `lsoda_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_lsoda_context_t` | Контекст решателя ОДУ с функцией производных, числом уравнений, пользовательскими данными и состоянием интегрирования. † |

```c
void lsoda_reset ( struct lsoda_context_t * ctx )
```

Чтобы повторно использовать context для другой проблемы (не продолжая текущую проблему!), вызовите lsoda_reset.

Все параметры сохраняются, новое memory allocation не производится.
эта function просто сбрасывает все внутренние переменные к значениям по умолчанию.

**Нативный результат:** `void`.

**Форма вызова [`lsoda_reset`](../math.lm2#L37612):**

```lm2
math\ode\liblsoda\lsoda_reset(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lsoda.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-457)

Источник: [lsoda.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L450) · [lsoda.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L38)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)
