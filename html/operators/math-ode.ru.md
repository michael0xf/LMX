# Дифференциальные уравнения

Решение систем обыкновенных дифференциальных уравнений — библиотека liblsoda.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\ode`.

Подготовьте контекст и параметры, задайте начальные `y` и `t`, затем вызывайте `lsoda` для требуемого времени `tout`. Метод производной синхронно записывает производные в выходной массив; состояние интегратора сохраняется между вызовами.

Адаптивное интегрирование обыкновенных дифференциальных уравнений с автоматическим выбором метода для жёстких и нежёстких задач.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liblsoda | [Справка](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L37215) | Адаптивное интегрирование обыкновенных дифференциальных уравнений с автоматическим выбором метода для жёстких и нежёстких задач. |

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

  Источник: [lsoda.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-43) · [Описание LMX: science_extra_liblsoda.lmx:43](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscience_extra_liblsoda.lmx&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_186995b9895bbc05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_create_opt`](../../docs/core_catalog/bindings/help/science_extra_liblsoda.md#method-capi_989a0dc62724e5e0)

  **Форма вызова `lsoda_create_opt`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [lsoda.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-889)

  Источник: [lsoda.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-44) · [Описание LMX: science_extra_liblsoda.lmx:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscience_extra_liblsoda.lmx&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_989a0dc62724e5e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_prepare`](../../docs/core_catalog/bindings/math.lm2#L37247)

  готовит lsoda_context_t с опциями. используйте lsoda_free в context после того, как context больше не используется.

  **Форма вызова [`lsoda_prepare`](../../docs/core_catalog/bindings/math.lm2#L37247):**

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

  **Реализация C:** [lsoda.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-436)

  Источник: [lsoda.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-427) · [lsoda.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:37237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37237)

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

- [`math\ode\lsoda`](../../docs/core_catalog/bindings/math.lm2#L37232)

  интегрировать от t к tout в context ctx.

  **Форма вызова [`lsoda`](../../docs/core_catalog/bindings/math.lm2#L37232):**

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

  **Реализация C:** [lsoda.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-493)

  Источник: [lsoda.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-490) · [lsoda.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:37218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37218)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_beaed5e4b0c57a46).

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_beaed5e4b0c57a46"></a>
### Пример на LMX · `lsoda`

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

[`lsoda`](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_beaed5e4b0c57a46) · [Исходные данные](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2#L68) · [Проверка вызова](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lm2#L96)

**Практические примеры**

- [Интегрирование экспоненциального затухания](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#scenario-more_science_exponential_decay)

<a id="purpose-cleanup"></a>
## Сброс и освобождение ресурсов

Сброс состояния интегратора и освобождение контекста и его параметров.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст для reset либо освобождения внутренней рабочей памяти; сам блок контекста остаётся у вызывающего. |
| `opt` | Блок параметров; `lsoda_free_opt` освобождает также принадлежащие ему массивы допусков. |

- [`math\ode\lsoda_free`](../../docs/core_catalog/bindings/math.lm2#L37259)

  Уничтожьте context, обратите внимание, что memory, содержащая context, не освобождается, поскольку это может быть автоматическая переменная в stack вызывающего объекта.

  **Форма вызова [`lsoda_free`](../../docs/core_catalog/bindings/math.lm2#L37259):**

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

  **Реализация C:** [lsoda.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-467)

  Источник: [lsoda.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-463) · [lsoda.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:37252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37252)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_fce998da4c5b1e9d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_free_opt`](../../docs/core_catalog/bindings/math.lm2#L37276)

  **Форма вызова [`lsoda_free_opt`](../../docs/core_catalog/bindings/math.lm2#L37276):**

  ```lm2
  math\ode\liblsoda\lsoda_free_opt(input_opt)
  ```

  **Реализация C:** [lsoda.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-895)

  Источник: [lsoda.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:37271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37271)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_8a5ab182ea4a8ad6).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

- [`math\ode\lsoda_reset`](../../docs/core_catalog/bindings/math.lm2#L37266)

  Чтобы повторно использовать context для другой проблемы (не продолжая текущую проблему!), вызовите lsoda_reset.

  **Форма вызова [`lsoda_reset`](../../docs/core_catalog/bindings/math.lm2#L37266):**

  ```lm2
  math\ode\liblsoda\lsoda_reset(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все параметры сохраняются, новое memory allocation не производится.
  эта function просто сбрасывает все внутренние переменные к значениям по умолчанию.

  </details>

  **Реализация C:** [lsoda.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-457)

  Источник: [lsoda.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.c&lang=ru#line-450) · [lsoda.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblsoda%2Fsrc%2Flsoda.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:37252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37252)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#method-capi_d9932705793db47b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations) · [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5) · [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)

[Все группы операторов](../operators.ru.md)
