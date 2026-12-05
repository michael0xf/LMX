# Дифференциальные уравнения

Решение систем обыкновенных дифференциальных уравнений — библиотека liblsoda.

[Все группы операторов](../operators.ru.md)

Группа: `math\ode`.

Адаптивное интегрирование обыкновенных дифференциальных уравнений с автоматическим выбором метода для жёстких и нежёстких задач.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liblsoda | [Справка](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/science_extra_liblsoda.lm3) | [Каталог](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx) |

## Содержание

- [Создание и подготовка задачи](#purpose-setup)
- [Интегрирование системы уравнений](#purpose-integration)
- [Сброс и освобождение ресурсов](#purpose-cleanup)

<a id="purpose-setup"></a>
## Создание и подготовка задачи

Создание контекста, настройка параметров и подготовка задачи к интегрированию.

- [`math\ode\lsoda_create_ctx`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L43) — Выделить память для контекста решателя.
- [`math\ode\lsoda_create_opt`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L44) — Выделить память для параметров решателя.
- [`math\ode\lsoda_prepare`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L47) — Проверить параметры и выделить рабочую память решателя.

<a id="purpose-integration"></a>
## Интегрирование системы уравнений

Вычисление решения системы обыкновенных дифференциальных уравнений до заданного момента.

- [`math\ode\lsoda`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L42) — Численно интегрировать систему обыкновенных дифференциальных уравнений до указанного времени.

<a id="example-capi_beaed5e4b0c57a46"></a>
### Пример: `math\ode\lsoda`

Интегрирование y'=-y от y(0)=1 до t=1 для одного уравнения и проверка кода завершения 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_science_extra_liblsoda\capi_beaed5e4b0c57a46(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_ctx` | Подготовленный `lsoda_context_t` с `neq = 1`, `state = 1`, синхронным callback производной `ydot[0] = -y[0]` и успешно подготовленным блоком параметров. |
| `arg_y` | Доступный для записи массив из одного `double`, первоначально содержащий 1.0. |
| `arg_t` | Доступный для записи нативный `double`, первоначально равный 0.0. |
| `arg_tout` | `1.0` — Требуемая конечная точка. |

Условия примера:

- Задайте `itask = 1`, сохраните `rtol[0] = 1e-9` и `atol[0] = 1e-12` в массивах допусков. Остальные поля параметров заполните нулями и проверьте результат `lsoda_prepare`.
- Callback синхронно вычисляет производную и записывает результат во время вызова нативной функции.
- Контекст, callback, блок параметров и массивы сохраняются на время вычисления; после него вызывается `lsoda_free`. Callback получает массивы `y` и `ydot` во временное пользование.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lmx)

<a id="purpose-cleanup"></a>
## Сброс и освобождение ресурсов

Сброс состояния интегратора и освобождение контекста и его параметров.

- [`math\ode\lsoda_free`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L45) — Освободить рабочую память решателя; сам объект контекста остаётся у вызывающего.
- [`math\ode\lsoda_free_opt`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L46) — Освободить массивы допусков `atol`, `rtol` и блок параметров.
- [`math\ode\lsoda_reset`](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx#L48) — Подготовить контекст к новой задаче, сохранив параметры и выделенную память.

[Все группы операторов](../operators.ru.md)
