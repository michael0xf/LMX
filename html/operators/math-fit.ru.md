# Аппроксимация

Аппроксимация — библиотеки CMinpack и CMPFIT.

[Все группы операторов](../operators.ru.md)

Группа: `math\fit`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| CMPFIT | [Справка](../../docs/core_catalog/bindings/base_cmpfit.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_cmpfit.lm3) | [Каталог](../../docs/core_catalog/catalog/base_cmpfit.lmx) |
| CMinpack | [Справка](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_cminpack.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx) |

## Содержание

- [Подбор параметров модели](#purpose-fit)
- [Параметры и рабочая память](#purpose-configuration)

<a id="purpose-fit"></a>
## Подбор параметров модели

- [`math\fit\lmder`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L67)
- [`math\fit\lmder1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L68)
- [`math\fit\lmdif`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L69)
- [`math\fit\lmdif1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L70)
- [`math\fit\mpfit`](../../docs/core_catalog/catalog/base_cmpfit.lmx#L45)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/base_cmpfit.help.lmx)

<a id="purpose-configuration"></a>
## Параметры и рабочая память

- [`math\fit\chkder`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L50)
- [`math\fit\covar`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L56)
- [`math\fit\covar1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L57)
- [`math\fit\dogleg`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L58)
- [`math\fit\dpmpar`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L59)
- [`math\fit\enorm`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L60)
- [`math\fit\fdjac1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L61)
- [`math\fit\fdjac2`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L62)
- [`math\fit\hybrd`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L63)
- [`math\fit\hybrd1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L64)
- [`math\fit\hybrj`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L65)
- [`math\fit\hybrj1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L66)
- [`math\fit\lmpar`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L71)
- [`math\fit\lmstr`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L72)
- [`math\fit\lmstr1`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L73)
- [`math\fit\qform`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L74)
- [`math\fit\qrfac`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L75)
- [`math\fit\qrsolv`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L76)
- [`math\fit\r1mpyq`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L77)
- [`math\fit\r1updt`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L78)
- [`math\fit\rwupdt`](../../docs/core_catalog/catalog/numeric_extra_cminpack.lmx#L79)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lmx)

[Все группы операторов](../operators.ru.md)
