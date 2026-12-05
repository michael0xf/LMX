# Аппроксимация

Аппроксимация — библиотеки CMinpack и CMPFIT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\fit`.

Для подбора параметров задайте начальное приближение и метод вычисления невязок. `lmdif` и `lmder` решают задачу нелинейных наименьших квадратов; `hybrd` и `hybrj` ищут корень системы. Варианты с Якобианом получают его от приложения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMPFIT | [Справка](../../docs/core_catalog/bindings/base_cmpfit.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_cmpfit.lm3) | Подгонка по Левенбергу — Марквардту с ограничениями параметров и диагностикой. |
| CMinpack | [Справка](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3) | Нелинейный метод наименьших квадратов и поиск корней из MINPACK. |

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

- [`math\fit\lmstr1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L650)
- [`math\fit\lmstr`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L615)
- [`math\fit\hybrj1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L457)
- [`math\fit\hybrj`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L424)
- [`math\fit\hybrd1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L405)
- [`math\fit\hybrd`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L370)
- [`math\fit\lmder`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L478)
- [`math\fit\lmder1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L513)
- [`math\fit\lmdif`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L536)
- [`math\fit\lmdif1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L571)
- [`math\fit\mpfit`](../../docs/core_catalog/bindings/base_cmpfit.lm3#L18)

<a id="example-capi_093ab4309a828439"></a>
### Пример: `math\fit\mpfit`

Проверка ошибки отсутствующего callback до начала подгонки.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_cmpfit\capi_093ab4309a828439(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `funct` | `0` — Нулевой нативный указатель callback; пример намеренно проверяет `MP_ERR_FUNC`. |
| `m` | `1` — Одна ячейка невязки; не используется, поскольку раньше завершается проверка callback. |
| `npar` | `1` — Одна ячейка параметра; не используется, поскольку раньше завершается проверка callback. |
| `xall` | `0` — Нативный `null`; не используется на этом раннем пути ошибки. |
| `pars` | `0` — Нативный `null` вместо ограничений параметров. |
| `config` | `0` — Нативный `null` выбирает конфигурацию по умолчанию. |
| `private_data` | `0` — Нативный `null` вместо пользовательских данных. |
| `result` | `0` — Нативный `null` вместо выходного результата. |

Условия примера:

- Допускается необязательный нулевой нативный указатель на функцию. Асинхронный обработчик Message не заменяет callback, который должен вернуть значение непосредственно в нативный вызов.

В проверке примера ожидается: `-17`.

[Пример на LMX](../../docs/core_catalog/bindings/base_cmpfit.help.lmx#L73) · [Тест на LMX](../../docs/core_catalog/bindings/base_cmpfit.help.lmx#L90)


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

- [`math\fit\chkder`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L236)
- [`math\fit\covar`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L257)
- [`math\fit\covar1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L274)
- [`math\fit\dogleg`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L293)
- [`math\fit\dpmpar`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L226)
- [`math\fit\enorm`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L313)
- [`math\fit\fdjac1`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L326)
- [`math\fit\fdjac2`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L349)
- [`math\fit\lmpar`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L592)
- [`math\fit\qform`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L673)
- [`math\fit\qrfac`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L689)
- [`math\fit\qrsolv`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L710)
- [`math\fit\r1mpyq`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L730)
- [`math\fit\r1updt`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L747)
- [`math\fit\rwupdt`](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3#L766)

<a id="example-capi_a3b86c2a6774e584"></a>
### Пример: `math\fit\enorm`

Вычисление евклидовой нормы вектора невязки [3,4] с двойной точностью.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_cminpack\capi_a3b86c2a6774e584(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_n` | `2` — Число элементов вектора. |
| `arg_x` | Допустимый непрерывный массив из двух нативных `double`: 3.0 и 4.0. |

Условия примера:

- Используйте профиль CMINPACK двойной точности, соответствующий объявлению в каталоге.
- Входной вектор заимствуется только для чтения на время вызова.

В проверке примера ожидается: `5.0`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx#L66)


[Все группы операторов](../operators.ru.md)
