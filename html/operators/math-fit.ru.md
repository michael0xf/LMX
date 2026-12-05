# Аппроксимация

Аппроксимация — библиотеки CMinpack и CMPFIT.

[Все группы операторов](../operators.ru.md)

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

- `math\fit\lmstr1`
- `math\fit\lmstr`
- `math\fit\hybrj1`
- `math\fit\hybrj`
- `math\fit\hybrd1`
- `math\fit\hybrd`
- `math\fit\lmder`
- `math\fit\lmder1`
- `math\fit\lmdif`
- `math\fit\lmdif1`
- `math\fit\mpfit`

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

- `math\fit\chkder`
- `math\fit\covar`
- `math\fit\covar1`
- `math\fit\dogleg`
- `math\fit\dpmpar`
- `math\fit\enorm`
- `math\fit\fdjac1`
- `math\fit\fdjac2`
- `math\fit\lmpar`
- `math\fit\qform`
- `math\fit\qrfac`
- `math\fit\qrsolv`
- `math\fit\r1mpyq`
- `math\fit\r1updt`
- `math\fit\rwupdt`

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
