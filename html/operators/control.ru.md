# Управление и регулирование

Управление и регулирование — библиотека PID.

[Все группы операторов](../operators.ru.md)

Группа: `control`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| PID | [Справка](../../docs/core_catalog/bindings/control_extra_pid.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_pid.lm3) | [Каталог](../../docs/core_catalog/catalog/control_extra_pid.lmx) |

<a id="purpose-operations"></a>
## Регулирование и управление

- [`control\PIDController_Init`](../../docs/core_catalog/catalog/control_extra_pid.lmx#L41)
- [`control\PIDController_Update`](../../docs/core_catalog/catalog/control_extra_pid.lmx#L42)

<a id="example-capi_939f3e869425716a"></a>
### Пример: `control\PIDController_Update`

Шаг пропорционального регулятора с коэффициентом 2, уставкой 3 и измерением 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_pid\capi_939f3e869425716a(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pid` | `PIDController` с `Kp = 2`, `Ki = 0`, `Kd = 0`, `tau = 1`, `T = 1` и границами выхода и интеграла `[-10, 10]`. Перед каждой проверкой инициализируется через `PIDController_Init`. |
| `setpoint` | `3.0` — Заданное целевое значение. |
| `measurement` | `1.0` — Измеренное значение. |

Условия примера:

- Перед повторной проверкой сбросьте состояние регулятора. Значения `T` и `tau` сохраняют ненулевой знаменатель производной.

В проверке примера ожидается: `4.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/control_extra_pid.help.lmx)

[Все группы операторов](../operators.ru.md)
