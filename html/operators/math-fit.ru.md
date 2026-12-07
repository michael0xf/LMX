# Аппроксимация

Аппроксимация — библиотеки CMinpack и CMPFIT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\fit`.

Для подбора параметров задайте начальное приближение и метод вычисления невязок. `lmdif` и `lmder` решают задачу нелинейных наименьших квадратов; `hybrd` и `hybrj` ищут корень системы. Варианты с Якобианом получают его от приложения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMPFIT | [Справка](../../docs/core_catalog/bindings/base_cmpfit.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L2649) | Подгонка по Левенбергу — Марквардту с ограничениями параметров и диагностикой. |
| CMinpack | [Справка](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L1836) | Нелинейный метод наименьших квадратов и поиск корней из MINPACK. |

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

- [`math\fit\lmstr1`](../../docs/core_catalog/bindings/math.lm2#L2324)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\lmstr1(fcnderstr_mn := input_fcnderstr_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; ipvt := input_ipvt; wa := input_wa; lwa := input_lwa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:294](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_0bc0c6425b59a728).

- [`math\fit\lmstr`](../../docs/core_catalog/bindings/math.lm2#L2292)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\lmstr(fcnderstr_mn := input_fcnderstr_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:302](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_b23100bb9a977a8d).

- [`math\fit\hybrj1`](../../docs/core_catalog/bindings/math.lm2#L2236)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\hybrj1(fcnder_nn := input_fcnder_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; wa := input_wa; lwa := input_lwa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:233](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_7369ca7ac0515fd8).

- [`math\fit\hybrj`](../../docs/core_catalog/bindings/math.lm2#L2208)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\hybrj(fcnder_nn := input_fcnder_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; xtol := input_xtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; r := input_r; lr := input_lr; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:241](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_8171e2837f370054).

- [`math\fit\hybrd1`](../../docs/core_catalog/bindings/math.lm2#L2068)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\hybrd1(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; tol := input_tol; wa := input_wa; lwa := input_lwa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:215](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_2ba09feffb6cabc4).

- [`math\fit\hybrd`](../../docs/core_catalog/bindings/math.lm2#L2044)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\hybrd(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; xtol := input_xtol; maxfev := input_maxfev; ml := input_ml; mu := input_mu; epsfcn := input_epsfcn; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; fjac := input_fjac; ldfjac := input_ldfjac; r := input_r; lr := input_lr; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:223](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_ac25b6f8d8f3096c).

- [`math\fit\lmder`](../../docs/core_catalog/bindings/math.lm2#L2156)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\lmder(fcnder_mn := input_fcnder_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:282](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_145d7be088dce97c).

- [`math\fit\lmder1`](../../docs/core_catalog/bindings/math.lm2#L2100)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\lmder1(fcnder_mn := input_fcnder_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; ipvt := input_ipvt; wa := input_wa; lwa := input_lwa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:273](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_426e4f1dc54bb345).

- [`math\fit\lmdif`](../../docs/core_catalog/bindings/math.lm2#L1928)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\lmdif(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; epsfcn := input_epsfcn; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; fjac := input_fjac; ldfjac := input_ldfjac; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:261](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_ebba22cf594ca118).

- [`math\fit\lmdif1`](../../docs/core_catalog/bindings/math.lm2#L1956)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\lmdif1(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; tol := input_tol; iwa := input_iwa; wa := input_wa; lwa := input_lwa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:252](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_cedcb3f6954005a6).

- [`math\fit\mpfit`](../../docs/core_catalog/bindings/math.lm2#L2672)

  Объявления прототипов внешних function

  **Форма вызова:**

  ```lm2
  math\fit\cmpfit\mpfit(funct := input_funct; m := input_m; npar := input_npar; xall := input_xall; pars := input_pars; config := input_config; private_data := input_private_data; result := input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpfit.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cmpfit/mpfit.c#L62) · [mpfit.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cmpfit/mpfit.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cmpfit.ru.md#method-capi_093ab4309a828439).

<a id="example-capi_093ab4309a828439"></a>
### Шаблон вызова: `math\fit\mpfit`

Проверка ошибки отсутствующей функции вычисления невязок до начала подгонки.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.mp_func: funct
        int: m
        int: npar
        @double: xall
        @c.mp_par: pars
        @c.mp_config: config
        @: private_data
        @c.mp_result: result
        return: int
        run:
            return: math\fit\mpfit(funct := funct; m := m; npar := npar; xall := xall; pars := pars; config := config; private_data := private_data; result := result)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `funct` | `0` — A native null callback; this deliberately exercises MP_ERR_FUNC. |
| `m` | `1` — One residual slot, unused because callback validation fails first. |
| `npar` | `1` — One parameter slot, unused because callback validation fails first. |
| `xall` | `0` — Native null, unused on this early error path. |
| `pars` | `0` — Native null parameter constraints. |
| `config` | `0` — Native null configuration selects defaults. |
| `private_data` | `0` — Native null user data. |
| `result` | `0` — Native null result output. |

Условия этого примера:

- Admit an optional native null function pointer; do not substitute an asynchronous Message handler for a C return-value callback.

Проверка ожидает нативный результат: `-17`.

[Пример LMX](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L82) · [Проверка LMX](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L102)

Статус исполнения проверок: `NOT_RUN`.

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

- [`math\fit\chkder`](../../docs/core_catalog/bindings/math.lm2#L2388)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\chkder(m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; xp := input_xp; fvecp := input_fvecp; mode := input_mode; err := input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:311](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_7774c65c31c0e1dd).

- [`math\fit\covar`](../../docs/core_catalog/bindings/math.lm2#L2596)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\covar(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; tol := input_tol; wa := input_wa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:343](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_124d7695c502971c).

- [`math\fit\covar1`](../../docs/core_catalog/bindings/math.lm2#L2412)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\covar1(m := input_m; n := input_n; fsumsq := input_fsumsq; r := input_r; ldr := input_ldr; ipvt := input_ipvt; tol := input_tol; wa := input_wa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:354](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_87fc9bbdeb00a280).

- [`math\fit\dogleg`](../../docs/core_catalog/bindings/math.lm2#L2361)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\dogleg(n := input_n; r := input_r; lr := input_lr; diag := input_diag; qtb := input_qtb; delta := input_delta; x := input_x; wa1 := input_wa1; wa2 := input_wa2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:359](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_cdfb1223f9c4875b).

- [`math\fit\dpmpar`](../../docs/core_catalog/bindings/math.lm2#L1844)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\dpmpar(i := input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:316](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_aa549ecdc1e6355d).

- [`math\fit\enorm`](../../docs/core_catalog/bindings/math.lm2#L2336)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\enorm(n := input_n; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:319](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_a3b86c2a6774e584).

- [`math\fit\fdjac1`](../../docs/core_catalog/bindings/math.lm2#L1988)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\fdjac1(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ml := input_ml; mu := input_mu; epsfcn := input_epsfcn; wa1 := input_wa1; wa2 := input_wa2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:334](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_0938c6c6897a4a61).

- [`math\fit\fdjac2`](../../docs/core_catalog/bindings/math.lm2#L1872)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\fdjac2(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; epsfcn := input_epsfcn; wa := input_wa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:325](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_6597ddabd45c6292).

- [`math\fit\lmpar`](../../docs/core_catalog/bindings/math.lm2#L2552)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\lmpar(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; diag := input_diag; qtb := input_qtb; delta := input_delta; par := input_par; x := input_x; sdiag := input_sdiag; wa1 := input_wa1; wa2 := input_wa2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:380](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_18d5e629fc8b1c52).

- [`math\fit\qform`](../../docs/core_catalog/bindings/math.lm2#L2498)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\qform(m := input_m; n := input_n; q := input_q; ldq := input_ldq; wa := input_wa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:371](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_c2c36b97ffc4f9f5).

- [`math\fit\qrfac`](../../docs/core_catalog/bindings/math.lm2#L2481)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\qrfac(m := input_m; n := input_n; a := input_a; lda := input_lda; pivot := input_pivot; ipvt := input_ipvt; lipvt := input_lipvt; rdiag := input_rdiag; acnorm := input_acnorm; wa := input_wa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:363](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_a50d792843e5bdbb).

- [`math\fit\qrsolv`](../../docs/core_catalog/bindings/math.lm2#L2577)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\qrsolv(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; diag := input_diag; qtb := input_qtb; x := input_x; sdiag := input_sdiag; wa := input_wa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:367](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_1c4b0c1a60bf29d9).

- [`math\fit\r1mpyq`](../../docs/core_catalog/bindings/math.lm2#L2431)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\r1mpyq(m := input_m; n := input_n; a := input_a; lda := input_lda; v := input_v; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:377](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_51818d7d8ba22d95).

- [`math\fit\r1updt`](../../docs/core_catalog/bindings/math.lm2#L2454)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\r1updt(m := input_m; n := input_n; s := input_s; ls := input_ls; u := input_u; v := input_v; w := input_w; sing := input_sing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:374](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_714df8fa0032c0f6).

- [`math\fit\rwupdt`](../../docs/core_catalog/bindings/math.lm2#L2521)

  **Форма вызова:**

  ```lm2
  math\fit\cminpack\rwupdt(n := input_n; r := input_r; ldr := input_ldr; w := input_w; b := input_b; alpha := input_alpha; cos := input_cos; sin := input_sin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cminpack.h:385](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#method-capi_0ae54311ed6ae7be).

<a id="example-capi_a3b86c2a6774e584"></a>
### Шаблон вызова: `math\fit\enorm`

Вычисление евклидовой нормы вектора невязки [3,4] с двойной точностью.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        int: n
        c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b: x
        return: double
        run:
            return: math\fit\enorm(n := n; x := x)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `n` | `2` — Number of vector elements. |
| `x` | An admitted contiguous array of two native doubles, 3.0 and 4.0. |

Условия этого примера:

- Use the double-precision CMINPACK profile matching the catalog declaration.
- The input vector is borrowed read-only for the duration of the call.

Проверка ожидает нативный результат: `5.0`.

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L52) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L66)

Статус исполнения проверок: `NOT_RUN`.
