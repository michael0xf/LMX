# Управление и регулирование

[Все группы операторов](../operators.ru.md)

Группа: `control`.

<a id="library-control-extra-pid"></a>
## pid

Дискретное PID-регулирование с фильтрацией производной и ограничениями интегратора и выхода. Контроллер вызывающего сохраняет предыдущую ошибку, измерение и состояние интегратора.

[Справка библиотеки](../../docs/core_catalog/bindings/control_extra_pid.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/control_extra_pid.lm3) · [Каталог операций](../../docs/core_catalog/catalog/control_extra_pid.lmx)

### Пример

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
| `pid` | A PIDController with Kp = 2, Ki = 0, Kd = 0, tau = 1, T = 1, output/integral limits \[-10, 10\], initialized by PIDController\_Init before each test. |
| `setpoint` | `3.0` — Desired setpoint. |
| `measurement` | `1.0` — Measured value. |

Условия примера:

- Reset controller state before repeating the test; T and tau keep the derivative denominator nonzero.

Ожидаемое значение в проверке примера: `4.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/control_extra_pid.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`control\PIDController_Init`](../../third_party/lmx_c99_compact/vendor/pid/PID.h#L36) | `void PIDController_Init ( PIDController * pid )` |
| [`control\PIDController_Update`](../../third_party/lmx_c99_compact/vendor/pid/PID.h#L37) | `float PIDController_Update ( PIDController * pid , float setpoint , float measurement )` |

[Все группы операторов](../operators.ru.md)
