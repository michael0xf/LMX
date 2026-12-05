# Управление и регулирование

Управление и регулирование — библиотека PID.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `control`.

PID-регулятор хранит состояние между измерениями. Задайте коэффициенты, период `T` и ограничения, вызовите `PIDController_Init`, затем передавайте заданное и измеренное значения в `PIDController_Update` на каждом шаге.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PID | [Справка](../../docs/core_catalog/bindings/control_extra_pid.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_pid.lm3) | Дискретное PID-регулирование с фильтрацией производной и ограничениями интегратора и выхода. |

<a id="purpose-operations"></a>
## Регулирование и управление

`Init` обнуляет накопленный интеграл, историю измерений и выход. `Update` вычисляет ошибку `setpoint − measurement`, обновляет состояние и возвращает управляющее воздействие.

| Аргументы | Назначение и использование |
| --- | --- |
| `pid` | Состояние PID. До первого обновления задают `Kp`, `Ki`, `Kd`, период `T` в секундах и ограничения выхода/интегратора. |
| `setpoint`, `measurement` | Желаемое и измеренное значения; ошибка вычисляется как `setpoint − measurement`, результат — новое управление. |

- [`control\PIDController_Init`](../../docs/core_catalog/bindings/control_extra_pid.lm3#L27)
- [`control\PIDController_Update`](../../docs/core_catalog/bindings/control_extra_pid.lm3#L39)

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

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_pid.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_pid.help.lmx#L69)


[Все группы операторов](../operators.ru.md)
