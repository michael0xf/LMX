# Управление и регулирование

Управление и регулирование — библиотека PID.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `control`.

PID-регулятор хранит состояние между измерениями. Задайте коэффициенты, период `T` и ограничения, вызовите `PIDController_Init`, затем передавайте заданное и измеренное значения в `PIDController_Update` на каждом шаге.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PID | [Справка](../../docs/core_catalog/bindings/control_extra_pid.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/control.lm2#L4) | Дискретное PID-регулирование с фильтрацией производной и ограничениями интегратора и выхода. |

<a id="purpose-operations"></a>
## Регулирование и управление

`Init` обнуляет накопленный интеграл, историю измерений и выход. `Update` вычисляет ошибку `setpoint − measurement`, обновляет состояние и возвращает управляющее воздействие.

| Аргументы | Назначение и использование |
| --- | --- |
| `pid` | Состояние PID. До первого обновления задают `Kp`, `Ki`, `Kd`, период `T` в секундах и ограничения выхода/интегратора. |
| `setpoint`, `measurement` | Желаемое и измеренное значения; ошибка вычисляется как `setpoint − measurement`, результат — новое управление. |

- [`control\PIDController_Init`](../../docs/core_catalog/bindings/control.lm2#L35)

  **Форма вызова [`PIDController_Init`](../../docs/core_catalog/bindings/control.lm2#L35):**

  ```lm2
  control\pid\PIDController_Init(input_pid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [PID.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=ru#line-3)

  Источник: [PID.h:36](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_pid.ru.md#method-capi_3b81ddd5a532c191).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80) · [Репозиторий: pid: PIDController_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)

- [`control\PIDController_Update`](../../docs/core_catalog/bindings/control.lm2#L26)

  **Форма вызова [`PIDController_Update`](../../docs/core_catalog/bindings/control.lm2#L26):**

  ```lm2
  control\pid\PIDController_Update(input_pid input_setpoint input_measurement)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [PID.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=ru#line-16)

  Источник: [PID.h:37](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_pid.ru.md#method-capi_939f3e869425716a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80) · [Репозиторий: pid: PIDController_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

<a id="example-capi_939f3e869425716a"></a>
### Шаблон вызова: `control\PIDController_Update`

Шаг пропорционального регулятора с коэффициентом 2, уставкой 3 и измерением 1.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @control\pid\PIDController: pid
        float: setpoint
        float: measurement
        return: float
        run:
            return: control\PIDController_Update(pid setpoint measurement)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `pid` | A PIDController with Kp = 2, Ki = 0, Kd = 0, tau = 1, T = 1, output/integral limits [-10, 10], initialized by PIDController_Init before each test. |
| `setpoint` | `3.0` — Desired setpoint. |
| `measurement` | `1.0` — Measured value. |

Условия этого примера:

- Reset controller state before repeating the test; T and tau keep the derivative denominator nonzero.

Проверка ожидает нативный результат: `4.0 ± 0.000001`.

[Пример LMX](../../docs/core_catalog/bindings/control_extra_pid.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/control_extra_pid.help.lm2#L72)

Статус исполнения проверок: `NOT_RUN`.
