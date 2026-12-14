# Аппроксимация

Аппроксимация — библиотеки CMinpack и CMPFIT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math.fit`.

Для подбора параметров задайте начальное приближение и метод вычисления невязок. `lmdif` и `lmder` решают задачу нелинейных наименьших квадратов; `hybrd` и `hybrj` ищут корень системы. Варианты с Якобианом получают его от приложения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMPFIT | [Справка](../../docs/core_catalog/bindings/base_cmpfit.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_cmpfit.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L2820) | Подгонка по Левенбергу — Марквардту с ограничениями параметров и диагностикой. |
| CMinpack | [Справка](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L2019) | Нелинейный метод наименьших квадратов и поиск корней из MINPACK. |

## Содержание

- [Подбор параметров и корни систем](#purpose-fit)
- [Параметры и рабочая память](#purpose-configuration)

<a id="purpose-fit"></a>
## Подбор параметров и корни систем

| Аргументы | Назначение и использование |
| --- | --- |
| `n`, `m`, `x` | Число искомых параметров, число функций/остатков и массив параметров: на входе начальная оценка, на выходе найденное решение. |
| `fvec`, `fjac`, `ldfjac` | Значения функций/остатков и Jacobian; `ldfjac` задаёт ведущую размерность хранилища Jacobian. |
| `p` | Данные, передаваемые callback функции и Jacobian. |
| `tol`, `xtol`, `ftol`, `gtol`, `maxfev` | Допуски остановки и лимит вычислений функции. |
| `diag`, `mode`, `factor` | Масштабы параметров, способ выбора масштабов и размер начальной области шага. |
| `wa`, `wa1`, `wa2`, `wa3`, `wa4`, `lwa`, `ipvt`, `qtf` | Рабочие массивы, их доступная длина и результаты факторизации; вместимость определяется выбранным solver и n/m. |
| `nfev`, `njev`, `nprint` | Выходные счётчики функций/Jacobian и период диагностического callback. |

- [`math.fit\lmstr1`](../../docs/core_catalog/bindings/math.lm2#L2471)

  **Форма вызова [`lmstr1`](../../docs/core_catalog/bindings/math.lm2#L2471):**

  ```lm2
  math.fit\cminpack\lmstr1(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
  ```

  Источник: [cminpack.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2446)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_0bc0c6425b59a728).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:294 (cminpack: lmstr1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2446)

- [`math.fit\lmstr`](../../docs/core_catalog/bindings/math.lm2#L2517)

  **Форма вызова [`lmstr`](../../docs/core_catalog/bindings/math.lm2#L2517):**

  ```lm2
  math.fit\cminpack\lmstr(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Источник: [cminpack.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-302) · [Адаптер LMX: math.lm2:2476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2476)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_b23100bb9a977a8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:302 (cminpack: lmstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-302) · [Адаптер LMX: math.lm2:2476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2476)

- [`math.fit\hybrj1`](../../docs/core_catalog/bindings/math.lm2#L2394)

  **Форма вызова [`hybrj1`](../../docs/core_catalog/bindings/math.lm2#L2394):**

  ```lm2
  math.fit\cminpack\hybrj1(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_tol input_wa input_lwa)
  ```

  Источник: [cminpack.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2372)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_7369ca7ac0515fd8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:233 (cminpack: hybrj1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2372)

- [`math.fit\hybrj`](../../docs/core_catalog/bindings/math.lm2#L2441)

  **Форма вызова [`hybrj`](../../docs/core_catalog/bindings/math.lm2#L2441):**

  ```lm2
  math.fit\cminpack\hybrj(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_xtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Источник: [cminpack.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2399)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_8171e2837f370054).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:241 (cminpack: hybrj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2399)

- [`math.fit\hybrd1`](../../docs/core_catalog/bindings/math.lm2#L2291)

  **Форма вызова [`hybrd1`](../../docs/core_catalog/bindings/math.lm2#L2291):**

  ```lm2
  math.fit\cminpack\hybrd1(input_fcn_nn input_p input_n input_x input_fvec input_tol input_wa input_lwa)
  ```

  <a id="worked-capi_2ba09feffb6cabc4"></a>
  **Пример на LMX · `hybrd1`**

  Сверим ответ `hybrd1` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := math.fit\cminpack\hybrd1(fcn_nn p n x fvec tol wa lwa)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  Источник: [cminpack.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2273)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_2ba09feffb6cabc4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:215 (cminpack: hybrd1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2273)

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
          int: status := math.fit\hybrd1(CminpackNative\squareRootResidual() 0 1 @x[0] @residual[0] 1e-10 @work[0] 8)
          Standard\assert(status = 1)
          Standard\assert(math.fabs(x[0] - math.sqrt(2.0)) < 1e-10)
          Standard\assert(math.fabs(residual[0]) < 1e-12)
          Standard\puts("root of x^2 - 2 = sqrt(2); residual < 1e-12")
          return: 0
  ```

  Получаем √2 с абсолютной ошибкой меньше 10⁻¹⁰. Проверим статус сходимости и невязку меньше 10⁻¹².

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_nonlinear_square_root.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_nonlinear_square_root.lm3&lang=ru&ref=main#line-1)

- [`math.fit\hybrd`](../../docs/core_catalog/bindings/math.lm2#L2268)

  **Форма вызова [`hybrd`](../../docs/core_catalog/bindings/math.lm2#L2268):**

  ```lm2
  math.fit\cminpack\hybrd(input_fcn_nn input_p input_n input_x input_fvec input_xtol input_maxfev input_ml input_mu input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Источник: [cminpack.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2223)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_ac25b6f8d8f3096c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:223 (cminpack: hybrd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2223)

- [`math.fit\lmder`](../../docs/core_catalog/bindings/math.lm2#L2367)

  **Форма вызова [`lmder`](../../docs/core_catalog/bindings/math.lm2#L2367):**

  ```lm2
  math.fit\cminpack\lmder(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Источник: [cminpack.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:2326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2326)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_145d7be088dce97c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:282 (cminpack: lmder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:2326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2326)

- [`math.fit\lmder1`](../../docs/core_catalog/bindings/math.lm2#L2321)

  **Форма вызова [`lmder1`](../../docs/core_catalog/bindings/math.lm2#L2321):**

  ```lm2
  math.fit\cminpack\lmder1(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
  ```

  Источник: [cminpack.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2296)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_426e4f1dc54bb345).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:273 (cminpack: lmder1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2296)

- [`math.fit\lmdif`](../../docs/core_catalog/bindings/math.lm2#L2163)

  **Форма вызова [`lmdif`](../../docs/core_catalog/bindings/math.lm2#L2163):**

  ```lm2
  math.fit\cminpack\lmdif(input_fcn_mn input_p input_m input_n input_x input_fvec input_ftol input_xtol input_gtol input_maxfev input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Источник: [cminpack.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2120)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_ebba22cf594ca118).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:261 (cminpack: lmdif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2120)

- [`math.fit\lmdif1`](../../docs/core_catalog/bindings/math.lm2#L2189)

  **Форма вызова [`lmdif1`](../../docs/core_catalog/bindings/math.lm2#L2189):**

  ```lm2
  math.fit\cminpack\lmdif1(input_fcn_mn input_p input_m input_n input_x input_fvec input_tol input_iwa input_wa input_lwa)
  ```

  Источник: [cminpack.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2168)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_cedcb3f6954005a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:252 (cminpack: lmdif1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2168)

- [`math.fit\mpfit`](../../docs/core_catalog/bindings/math.lm2#L2846)

  Объявления прототипов внешних function

  **Форма вызова [`mpfit`](../../docs/core_catalog/bindings/math.lm2#L2846):**

  ```lm2
  math.fit\cmpfit\mpfit(input_funct input_m input_npar input_xall input_pars input_config input_private_data input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **********

  подпрограмма mpfit

  Цель mpfit — минимизировать сумму квадратов m нелинейных function от n переменных путем модификации алгоритма Левенберга-Марквардта. пользователь должен предоставить подпрограмму, которая вычисляет function. затем якобиан вычисляется с помощью конечно-разностного приближения.

  mp_funct funct — минимизируемая function int m — количество точек данных int npar — количество подходящих parameter double *xall — array из n начальных значений parameter при возврате, содержит скорректированные значения parameter mp_par *pars — array structure npar, определяющих ограничения; или 0 (null pointer) для неограниченной подгонки [см. README и mpfit.h для определения и использования mp_par]
  mp_config *config — pointer на structure, которая определяет конфигурацию mpfit(); или 0 (null pointer), если будет использоваться конфигурация по умолчанию. См.

  README и mpfit.h для определения и использования конфигурации.
  void *private — любые личные данные пользователя, которые должны быть переданы непосредственно в function без изменения с помощью mpfit().
  mp_result *result - pointer на structure, которая при возврате содержит результаты подгонки. Пользователь должен обнулить эту structure. Если какое-либо из значений array должно быть возвращено, пользователь должен выделить для него память и назначить соответствующий pointer в *result.

  По возвращении *result будет обновлен, и любой из ненулевых array будет заполнен.

  FORTRAN DOCUMENTATION BELOW

  оператор подпрограммы

  подпрограмма lmdif(fcn,m,n,x,fvec,ftol,xtol,gtol,maxfev,epsfcn,diag,mode,factor,nprint,info,nfev,fjac, ldfjac,ipvt,qtf,wa1,wa2,wa3,wa4)

  где

  fcn — это имя пользовательской подпрограммы, которая вычисляет function. fcn должен быть объявлен во внешнем операторе программы вызова пользователя и записан следующим образом.

  подпрограмма fcn(m,n,x,fvec,iflag) integer m,n,iflag
  double точность x(n),fvec(m)
  ---------- вычислим function в точке x и вернем этот вектор в fvec.
  ---------- конец возврата

  значение iflag не должно изменяться с помощью fcn, если только пользователь не хочет прекратить выполнение lmdif.
  в этом случае установите для iflag отрицательное integer.

  m — входная переменная положительного integer, равная количеству function.

  n — входная переменная положительного integer, равная количеству переменных. n не должно превышать m.

  x — array длины n. на входе x должна содержаться начальная оценка вектора решения. на выходе x содержится окончательная оценка вектора решения.

  fvec — выходной array длины m, который содержит function, вычисляемые на выходе x.

  ftol — неотрицательная входная переменная. прекращение происходит, когда и фактическое, и прогнозируемое относительное уменьшение суммы квадратов не превышают ftol.
  следовательно, ftol измеряет желаемую относительную ошибку суммы квадратов.

  xtol — неотрицательная входная переменная. завершение происходит, когда относительная ошибка между двумя последовательными итерациями не превышает xtol. следовательно, xtol измеряет относительную ошибку, желаемую в приближенном решении.

  gtol — неотрицательная входная переменная. завершение происходит, когда косинус угла между fvec и любым столбцом якобиана не превышает gtol по абсолютной величине. следовательно, gtol измеряет желаемую ортогональность между вектором function и столбцами якобиана.

  maxfev — входная переменная положительного integer. завершение происходит, когда количество вызовов fcn к концу итерации становится не менее maxfev.

  epsfcn — входная переменная, используемая при определении подходящей длины шага для аппроксимации прямой разности. это приближение предполагает, что относительные погрешности function порядка epsfcn. если epsfcn меньше точности станка, предполагается, что относительная
  ошибки в function имеют порядок точности станка.

  Diag — это array длины n. если mode = 1 (см. ниже), Diag устанавливается внутри. если mode = 2, Diag должен содержать положительные записи, которые служат мультипликативными коэффициентами масштабирования для переменных.

  mode — integer входная переменная. если mode = 1, переменные будут масштабироваться внутренне. если mode = 2, масштабирование задается входной диаграммой. остальные значения режима эквивалентны режиму = 1.

  коэффициент — положительная входная переменная, используемая при определении начальной границы шага. эта граница устанавливается на произведение фактора и евклидовой нормы diag*x, если оно не равно нулю, или же на сам фактор. в большинстве случаев коэффициент должен находиться в интервале (.1,100.). 100.  — обычно рекомендуемое значение).

  nprint — это integer входная переменная, которая включает контролируемую печать итераций, если она положительна. в этом случае fcn вызывается с iflag = 0 в начале первой итерации и каждой последующей итерации nprint и непосредственно перед возвратом, при этом x и fvec доступны для печати. если nprint не положителен, специальные вызовы fcn с iflag = 0 не выполняются.

  info — integer выходная переменная. если пользователь прекратил выполнение, для информации устанавливается (отрицательное) значение iflag. см. описание fcn. в противном случае информация устанавливается следующим образом.

  info = 0 неправильные входные parameter.

  info = 1 как фактическое, так и прогнозируемое относительное уменьшение суммы квадратов не превышает ftol.

  info = 2 Относительная ошибка между двумя последовательными итерациями не превышает xtol.

  info = 3 условия для info = 1 и info = 2 оба выполняются.

  info = 4 косинус угла между fvec и любым столбцом якобиана не превышает gtol по абсолютной величине.

  info = 5 количество вызовов fcn достигло или превысило maxfev.

  info = 6 ftol слишком мал. дальнейшее уменьшение суммы квадратов невозможно.

  info = 7 xtol слишком мал. дальнейшее улучшение приближенного решения x невозможно.

  info = 8 gtol слишком мал. fvec ортогонален столбцам якобиана точности машины.

  nfev — integer выходная переменная, равная количеству вызовов fcn.

  fjac — это выходной array m на n. верхняя подматрица n на n матрицы fjac содержит верхнюю треугольную матрицу r с диагональными элементами невозрастающей величины такую, что

  t t t p *(jac *jac)*p = r *r,

  где p — матрица перестановок, а jac — окончательный рассчитанный якобиан. столбец j числа p — это столбец ipvt(j) (см. ниже) единичной матрицы. нижняя трапециевидная часть fjac содержит информацию, сгенерированную во время вычисления r.

  ldfjac — входная переменная положительного integer не меньше m, которая определяет ведущий размер array fjac.

  ipvt — integer выходной array длины n. ipvt определяет матрицу перестановок p такую, что jac*p = q*r, где jac — окончательный вычисленный якобиан, q — ортогональный (не сохраняется), а r — верхний треугольный с диагональными элементами невозрастающей величины.
  столбец j из p является столбцом ipvt(j) единичной матрицы.

  qtf — выходной array длины n, который содержит первые n элементов вектора (q транспонирование)*fvec.

  wa1, wa2 и wa3 — рабочие array длины n.

  wa4 — рабочий array длиной m.

  подпрограммы, называемые

  предоставлено пользователем ...... fcn

  поставляется с минпаком ... dpmpar,enorm,fdjac2,lmpar,qrfac

  поставляется с фортраном ... dabs,dmax1,dmin1,dsqrt,mod

  Аргоннская национальная лаборатория. проект минпак. март 1980.
  Бертон С. Гарбоу, Кеннет Э. Хиллстрем, Хорхе Дж. больше

  **********

  </details>

  **Реализация C:** [mpfit.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.c&lang=ru#line-272)

  Источник: [mpfit.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.c&lang=ru#line-62) · [mpfit.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.h&lang=ru#line-171) · [Адаптер LMX: math.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cmpfit.ru.md#method-capi_093ab4309a828439).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходники автора: cmpfit](https://pages.physics.wisc.edu/~craigm/idl/cmpfit.html)

  <a id="scenario-more_science_fit_calibration_line"></a>
  **Подбор линейной калибровки**

  Подберём свободный член и наклон по четырём точкам (0,1), (1,3), (2,5), (3,7), начиная с нулевых параметров. Функция невязок возвращает разность модели и каждого измерения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_cmpfit.lm2"

  FitCalibrationLine:
      return: int
      run:
          [2]double: parameters := [0, 0]
          math.fit\cmpfit\mp_result: result
          Standard\memset(@result 0 sizeof(result))
          int: status := math.fit\mpfit(CmpfitNative\calibrationResidual() 4 2 @parameters[0] 0 0 0 @result)
          Standard\assert(status >= CmpfitNative\chiConverged() && status <= CmpfitNative\directionConverged())
          Standard\assert(math.fabs(parameters[0] - 1) < 1e-9 && math.fabs(parameters[1] - 2) < 1e-9)
          Standard\assert(result\bestnorm < 1e-18)
          Standard\puts("fitted calibration: y = 1 + 2*x")
          return: 0
  ```

  Метод наименьших квадратов находит y=1+2x. Проверим оба параметра с допуском 10⁻⁹, положительный статус сходимости и сумму квадратов невязок меньше 10⁻¹⁸.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fit_calibration_line.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fit_calibration_line.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_093ab4309a828439"></a>
### Пример на LMX · `mpfit`

Чтобы подобрать один параметр по одному измерению, CMPFIT нужна функция расчёта отклонения от модели. Передадим в `residual` пустой указатель C. Остальные указатели в этом примере тоже пустые.

```lm2
MissingResidualFunction:
    math.fit\cmpfit\mp_func: residual
    @double: parameters
    @math.fit\cmpfit\mp_par: limits
    @math.fit\cmpfit\mp_config: options
    @: userData
    @math.fit\cmpfit\mp_result: report
    return: int
    run:
        int: samples := 1, parameterCount := 1
        return: math.fit\cmpfit\mpfit(residual samples parameterCount parameters limits options userData report)
```

Код `MP_ERR_FUNC` (−17) означает, что вычислять отклонение нечем. Это позволяет сообщить о пропущенном аргументе до начала подгонки.

[`mpfit`](../../docs/core_catalog/bindings/help/base_cmpfit.ru.md#method-capi_093ab4309a828439) · [Исходные данные](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L95) · [Проверка вызова](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L115)

**Практические примеры**

- [Подбор линейной калибровки](../../docs/core_catalog/bindings/help/base_cmpfit.ru.md#scenario-more_science_fit_calibration_line)

<a id="purpose-configuration"></a>
## Параметры и рабочая память

Размер рабочей памяти зависит от числа параметров и невязок. Допуски задают условие остановки, а результат включает код завершения, по которому оценивают исход подбора.

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `n`, `x`, `fvec` | Размеры задачи, точка вычисления и значения функций. |
| `fjac`, `ldfjac`, `r`, `ldr` | Матрица Jacobian/треугольный множитель и ведущая размерность каждого хранилища. |
| `diag`, `delta`, `par` | Масштабирование, радиус допустимого шага и параметр Levenberg–Marquardt. |
| `wa`, `wa1`, `wa2`, `sdiag`, `qtb`, `ipvt` | Рабочие буферы, диагональ/преобразованный правый вектор и перестановка столбцов. |
| `tol`, `epsfcn`, `p` | Допуск, оценка относительной ошибки функции и данные callback. |

- [`math.fit\chkder`](../../docs/core_catalog/bindings/math.lm2#L2577)

  **Форма вызова [`chkder`](../../docs/core_catalog/bindings/math.lm2#L2577):**

  ```lm2
  math.fit\cminpack\chkder(input_m input_n input_x input_fvec input_fjac input_ldfjac input_xp input_fvecp input_mode input_err)
  ```

  **Реализация C:** [chkder.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fchkder.c&lang=ru#line-11)

  Источник: [cminpack.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2556)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_7774c65c31c0e1dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:311 (cminpack: chkder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2556)

- [`math.fit\covar`](../../docs/core_catalog/bindings/math.lm2#L2767)

  **Форма вызова [`covar`](../../docs/core_catalog/bindings/math.lm2#L2767):**

  ```lm2
  math.fit\cminpack\covar(input_n input_r input_ldr input_ipvt input_tol input_wa)
  ```

  **Реализация C:** [covar.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar.c&lang=ru#line-6)

  Источник: [cminpack.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-343) · [Адаптер LMX: math.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2753)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_124d7695c502971c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:343 (cminpack: covar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-343) · [Адаптер LMX: math.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2753)

- [`math.fit\covar1`](../../docs/core_catalog/bindings/math.lm2#L2600)

  **Форма вызова [`covar1`](../../docs/core_catalog/bindings/math.lm2#L2600):**

  ```lm2
  math.fit\cminpack\covar1(input_m input_n input_fsumsq input_r input_ldr input_ipvt input_tol input_wa)
  ```

  **Реализация C:** [covar1.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar1.c&lang=ru#line-12)

  Источник: [cminpack.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-354) · [Адаптер LMX: math.lm2:2582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2582)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_87fc9bbdeb00a280).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:354 (cminpack: covar1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-354) · [Адаптер LMX: math.lm2:2582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2582)

- [`math.fit\dogleg`](../../docs/core_catalog/bindings/math.lm2#L2551)

  **Форма вызова [`dogleg`](../../docs/core_catalog/bindings/math.lm2#L2551):**

  ```lm2
  math.fit\cminpack\dogleg(input_n input_r input_lr input_diag input_qtb input_delta input_x input_wa1 input_wa2)
  ```

  **Реализация C:** [dogleg.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdogleg.c&lang=ru#line-13)

  Источник: [cminpack.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2534)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_cdfb1223f9c4875b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:359 (cminpack: dogleg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2534)

- [`math.fit\dpmpar`](../../docs/core_catalog/bindings/math.lm2#L2088)

  **Форма вызова [`dpmpar`](../../docs/core_catalog/bindings/math.lm2#L2088):**

  ```lm2
  math.fit\cminpack\dpmpar(input_i)
  ```

  <a id="worked-capi_aa549ecdc1e6355d"></a>
  **Пример на LMX · `dpmpar`**

  Узнаем расстояние от единицы до следующего большего числа выбранного машинного формата.

  ```lm2
  int: parameter := 1
  double: epsilon := math.fit\cminpack\dpmpar(parameter)
  ```

  Для стандартной двойной точности получим около 2,22 × 10⁻¹⁶.

  **Реализация C:** [dpmpar.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdpmpar.c&lang=ru#line-9)

  Источник: [cminpack.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:2082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2082)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_aa549ecdc1e6355d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:316 (cminpack: dpmpar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:2082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2082)

- [`math.fit\enorm`](../../docs/core_catalog/bindings/math.lm2#L2529)

  **Форма вызова [`enorm`](../../docs/core_catalog/bindings/math.lm2#L2529):**

  ```lm2
  math.fit\cminpack\enorm(input_n input_x)
  ```

  **Реализация C:** [enorm.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fenorm.c&lang=ru#line-98)

  Источник: [cminpack.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:2522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2522)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_a3b86c2a6774e584).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:319 (cminpack: enorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:2522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2522)

- [`math.fit\fdjac1`](../../docs/core_catalog/bindings/math.lm2#L2218)

  **Форма вызова [`fdjac1`](../../docs/core_catalog/bindings/math.lm2#L2218):**

  ```lm2
  math.fit\cminpack\fdjac1(input_fcn_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_ml input_mu input_epsfcn input_wa1 input_wa2)
  ```

  Источник: [cminpack.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:2194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2194)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_0938c6c6897a4a61).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:334 (cminpack: fdjac1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:2194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2194)

- [`math.fit\fdjac2`](../../docs/core_catalog/bindings/math.lm2#L2115)

  **Форма вызова [`fdjac2`](../../docs/core_catalog/bindings/math.lm2#L2115):**

  ```lm2
  math.fit\cminpack\fdjac2(input_fcn_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_epsfcn input_wa)
  ```

  Источник: [cminpack.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2093)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_6597ddabd45c6292).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:325 (cminpack: fdjac2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2093)

- [`math.fit\lmpar`](../../docs/core_catalog/bindings/math.lm2#L2725)

  **Форма вызова [`lmpar`](../../docs/core_catalog/bindings/math.lm2#L2725):**

  ```lm2
  math.fit\cminpack\lmpar(input_n input_r input_ldr input_ipvt input_diag input_qtb input_delta input_par input_x input_sdiag input_wa1 input_wa2)
  ```

  **Реализация C:** [lmpar.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Flmpar.c&lang=ru#line-11)

  Источник: [cminpack.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-380) · [Адаптер LMX: math.lm2:2702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2702)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_18d5e629fc8b1c52).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:380 (cminpack: lmpar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-380) · [Адаптер LMX: math.lm2:2702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2702)

- [`math.fit\qform`](../../docs/core_catalog/bindings/math.lm2#L2677)

  **Форма вызова [`qform`](../../docs/core_catalog/bindings/math.lm2#L2677):**

  ```lm2
  math.fit\cminpack\qform(input_m input_n input_q input_ldq input_wa)
  ```

  **Реализация C:** [qform.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqform.c&lang=ru#line-10)

  Источник: [cminpack.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:2666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2666)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_c2c36b97ffc4f9f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:371 (cminpack: qform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:2666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2666)

- [`math.fit\qrfac`](../../docs/core_catalog/bindings/math.lm2#L2661)

  **Форма вызова [`qrfac`](../../docs/core_catalog/bindings/math.lm2#L2661):**

  ```lm2
  math.fit\cminpack\qrfac(input_m input_n input_a input_lda input_pivot input_ipvt input_lipvt input_rdiag input_acnorm input_wa)
  ```

  **Реализация C:** [qrfac.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrfac.c&lang=ru#line-12)

  Источник: [cminpack.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-363) · [Адаптер LMX: math.lm2:2643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2643)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_a50d792843e5bdbb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:363 (cminpack: qrfac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-363) · [Адаптер LMX: math.lm2:2643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2643)

- [`math.fit\qrsolv`](../../docs/core_catalog/bindings/math.lm2#L2748)

  **Форма вызова [`qrsolv`](../../docs/core_catalog/bindings/math.lm2#L2748):**

  ```lm2
  math.fit\cminpack\qrsolv(input_n input_r input_ldr input_ipvt input_diag input_qtb input_x input_sdiag input_wa)
  ```

  **Реализация C:** [qrsolv.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrsolv.c&lang=ru#line-6)

  Источник: [cminpack.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:2730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2730)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_1c4b0c1a60bf29d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:367 (cminpack: qrsolv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:2730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2730)

- [`math.fit\r1mpyq`](../../docs/core_catalog/bindings/math.lm2#L2617)

  **Форма вызова [`r1mpyq`](../../docs/core_catalog/bindings/math.lm2#L2617):**

  ```lm2
  math.fit\cminpack\r1mpyq(input_m input_n input_a input_lda input_v input_w)
  ```

  **Реализация C:** [r1mpyq.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1mpyq.c&lang=ru#line-11)

  Источник: [cminpack.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-377) · [Адаптер LMX: math.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2605)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_51818d7d8ba22d95).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:377 (cminpack: r1mpyq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-377) · [Адаптер LMX: math.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2605)

- [`math.fit\r1updt`](../../docs/core_catalog/bindings/math.lm2#L2638)

  **Форма вызова [`r1updt`](../../docs/core_catalog/bindings/math.lm2#L2638):**

  ```lm2
  math.fit\cminpack\r1updt(input_m input_n input_s input_ls input_u input_v input_w input_sing)
  ```

  **Реализация C:** [r1updt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1updt.c&lang=ru#line-11)

  Источник: [cminpack.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:2622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2622)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_714df8fa0032c0f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:374 (cminpack: r1updt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:2622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2622)

- [`math.fit\rwupdt`](../../docs/core_catalog/bindings/math.lm2#L2697)

  **Форма вызова [`rwupdt`](../../docs/core_catalog/bindings/math.lm2#L2697):**

  ```lm2
  math.fit\cminpack\rwupdt(input_n input_r input_ldr input_w input_b input_alpha input_cos input_sin)
  ```

  **Реализация C:** [rwupdt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Frwupdt.c&lang=ru#line-11)

  Источник: [cminpack.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-385) · [Адаптер LMX: math.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2682)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_0ae54311ed6ae7be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Алгоритм Левенберга — Марквардта](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9B%D0%B5%D0%B2%D0%B5%D0%BD%D0%B1%D0%B5%D1%80%D0%B3%D0%B0_%E2%80%94_%D0%9C%D0%B0%D1%80%D0%BA%D0%B2%D0%B0%D1%80%D0%B4%D1%82%D0%B0) · [Исходник C: cminpack.h:385 (cminpack: rwupdt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=ru#line-385) · [Адаптер LMX: math.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-2682)

<a id="example-capi_a3b86c2a6774e584"></a>
### Пример на LMX · `enorm`

Два отклонения модели от измерений равны 3 и 4. Запишем их подряд в массив чисел двойной точности и найдём общую длину вектора.

```lm2
ResidualLength:
    const: @double: residuals
    return: double
    run:
        int: count := 2
        return: math.fit\cminpack\enorm(count residuals)
```

Квадраты дают в сумме 25. Евклидова норма равна 5.

[`enorm`](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_a3b86c2a6774e584) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L60) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L75)

**Практические примеры**

- [Корень нелинейного уравнения](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#scenario-more_science_nonlinear_square_root)
