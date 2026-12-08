# Дифференциальные уравнения

Решение систем обыкновенных дифференциальных уравнений — библиотека liblsoda.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\ode`.

Подготовьте контекст и параметры, задайте начальные `y` и `t`, затем вызывайте `lsoda` для требуемого времени `tout`. Метод производной синхронно записывает производные в выходной массив; состояние интегратора сохраняется между вызовами.

Адаптивное интегрирование обыкновенных дифференциальных уравнений с автоматическим выбором метода для жёстких и нежёстких задач.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liblsoda | [Справка](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L37567) | Адаптивное интегрирование обыкновенных дифференциальных уравнений с автоматическим выбором метода для жёстких и нежёстких задач. |

## Содержание

- [Создание и подготовка задачи](#purpose-setup)
- [Интегрирование системы уравнений](#purpose-integration)
- [Сброс и освобождение ресурсов](#purpose-cleanup)

<a id="purpose-setup"></a>
## Создание и подготовка задачи

Создание контекста, настройка параметров и подготовка задачи к интегрированию.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст: `neq` задаёт число уравнений, `function` — синхронное вычисление производных, `data` — его данные; `state = 1` начинает задачу. |
| `opt` | Параметры solver: массивы `rtol`/`atol` по `neq` элементов, режим `itask`, ограничения шага и числа шагов. |

- [`math\ode\lsoda_create_ctx`](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_186995b9895bbc05)

  **Форма вызова `lsoda_create_ctx`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [lsoda.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-883)

  Источник: [lsoda.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_186995b9895bbc05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_create_opt`](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_989a0dc62724e5e0)

  **Форма вызова `lsoda_create_opt`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [lsoda.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-889)

  Источник: [lsoda.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_989a0dc62724e5e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_prepare`](../../docs/core_catalog/bindings/math.lm2#L37595)

  готовит lsoda_context_t с опциями. используйте lsoda_free в context после того, как context больше не используется.

  **Форма вызова [`lsoda_prepare`](../../docs/core_catalog/bindings/math.lm2#L37595):**

  ```lm2
  math\ode\liblsoda\lsoda_prepare(input_ctx input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lsoda.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-436)

  Источник: [lsoda.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L427) · [lsoda.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_a540549d3eed5b8a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

<a id="purpose-integration"></a>
## Интегрирование системы уравнений

Вычисление решения системы обыкновенных дифференциальных уравнений до заданного момента.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Подготовленный контекст, сохраняемый для продолжения интегрирования. |
| `y` | Изменяемый массив из `ctx.neq` значений: начальное состояние на входе, найденное решение на выходе. |
| `t`, `tout` | `t` — изменяемое текущее время, `tout` — целевое. Их единицы должны совпадать с независимой переменной callback. |

- [`math\ode\lsoda`](../../docs/core_catalog/bindings/math.lm2#L37582)

  интегрировать от t к tout в context ctx.

  **Форма вызова [`lsoda`](../../docs/core_catalog/bindings/math.lm2#L37582):**

  ```lm2
  math\ode\liblsoda\lsoda(input_ctx input_y input_t input_tout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lsoda.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-493)

  Источник: [lsoda.c:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L490) · [lsoda.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_beaed5e4b0c57a46).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

<a id="example-capi_beaed5e4b0c57a46"></a>
### Шаблон вызова: `math\ode\lsoda`

Интегрирование y'=-y от y(0)=1 до t=1 для одного уравнения и проверка кода завершения 2.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @math\ode\liblsoda\struct_lsoda_context_t: ctx
        @double: y
        @double: t
        double: tout
        return: int
        run:
            return: math\ode\lsoda(ctx y t tout)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `ctx` | A prepared lsoda_context_t with neq=1, state=1, synchronous derivative callback ydot[0]=-y[0], and a successfully prepared option block. |
| `y` | A writable one-double array initially containing 1.0. |
| `t` | A writable native double initially containing 0.0. |
| `tout` | `1.0` — Requested endpoint. |

Условия этого примера:

- Set itask=1, rtol[0]=1e-9 and atol[0]=1e-12 in live arrays; zero-initialize remaining option fields and check lsoda_prepare.
- The derivative callback writes its output and returns during the C call; it cannot depend on an asynchronous Message result.
- The fixture keeps the context, callback, option block and arrays live, then calls lsoda_free. The callback receives borrowed y and ydot arrays.

Проверка ожидает нативный результат: `2`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Integrated solution e^(-1). | `0.36787944117144233 ± 0.00000001` |
| Requested output time. | `1.0` |

[Пример LMX](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2#L68) · [Проверка LMX](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2#L96)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-cleanup"></a>
## Сброс и освобождение ресурсов

Сброс состояния интегратора и освобождение контекста и его параметров.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст для reset либо освобождения внутренней рабочей памяти; сам блок контекста остаётся у вызывающего. |
| `opt` | Блок параметров; `lsoda_free_opt` освобождает также принадлежащие ему массивы допусков. |

- [`math\ode\lsoda_free`](../../docs/core_catalog/bindings/math.lm2#L37606)

  Уничтожьте context, обратите внимание, что memory, содержащая context, не освобождается, поскольку это может быть автоматическая переменная в stack вызывающего объекта.

  **Форма вызова [`lsoda_free`](../../docs/core_catalog/bindings/math.lm2#L37606):**

  ```lm2
  math\ode\liblsoda\lsoda_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lsoda.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-467)

  Источник: [lsoda.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L463) · [lsoda.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_fce998da4c5b1e9d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_free_opt`](../../docs/core_catalog/bindings/math.lm2#L37621)

  **Форма вызова [`lsoda_free_opt`](../../docs/core_catalog/bindings/math.lm2#L37621):**

  ```lm2
  math\ode\liblsoda\lsoda_free_opt(input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lsoda.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-895)

  Источник: [lsoda.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_8a5ab182ea4a8ad6).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_reset`](../../docs/core_catalog/bindings/math.lm2#L37612)

  Чтобы повторно использовать context для другой проблемы (не продолжая текущую проблему!), вызовите lsoda_reset.

  **Форма вызова [`lsoda_reset`](../../docs/core_catalog/bindings/math.lm2#L37612):**

  ```lm2
  math\ode\liblsoda\lsoda_reset(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lsoda.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-457)

  Источник: [lsoda.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L450) · [lsoda.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_d9932705793db47b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

[Все группы операторов](../operators.ru.md)
