# control_extra:pid — справка по методам

Закреплённая версия исходников: `snapshot b871f94ebbeb`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `PIDController_Update`

В регуляторе оставим только пропорциональный коэффициент 2. Зададим шаг и постоянную фильтра равными 1, границы выхода от −10 до 10 и вызовем `PIDController_Init`.

```lm2
ProportionalResponse:
    @control\pid\PIDController: controller
    return: float
    run:
        float: desired := 3.0
        float: actual := 1.0
        return: control\pid\PIDController_Update(controller desired actual)
```

При цели 3 и измерении 1 отклонение равно 2. Умножаем его на коэффициент и получаем выход 4.

[`PIDController_Update`](#method-capi_939f3e869425716a)

## Практические примеры

- [Ограниченный сигнал нагревателя](#scenario-more_science_bounded_heater_control)

## Примеры вызовов

[`PIDController_Init`](#worked-capi_3b81ddd5a532c191)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_3b81ddd5a532c191"></a>
## `PIDController_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pid` | `@PIDController` | ПИД-регулятор с коэффициентами трёх составляющих, настройками фильтра и периода дискретизации, пределами и состоянием интегратора и предыдущей ошибки. † |

```c
void PIDController_Init ( PIDController * pid )
```

**Нативный результат:** `void`.

**Форма вызова [`PIDController_Init`](../control.lm2#L37):**

```lm2
control\pid\PIDController_Init(input_pid)
```

<a id="worked-capi_3b81ddd5a532c191"></a>
**Пример на LMX · `PIDController_Init`**

Вызовем `PIDController_Init` только при изменении настроек.

```lm2
if: settingsChanged
    control\pid\PIDController_Init(pid)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация C:** [PID.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=ru#line-3)

Источник: [PID.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-36) · [Адаптер LMX: control.lm2:32](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-32)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80) · [Исходник C: PID.h:36 (pid: PIDController_Init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-36) · [Адаптер LMX: control.lm2:32](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-32)


<a id="method-capi_939f3e869425716a"></a>
## `PIDController_Update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pid` | `@PIDController` | ПИД-регулятор с коэффициентами трёх составляющих, настройками фильтра и периода дискретизации, пределами и состоянием интегратора и предыдущей ошибки. † |
| `setpoint` | `float` | Требуемое значение регулируемой величины для вычисления ошибки управления. † |
| `measurement` | `float` | Текущее измеренное значение регулируемой величины, вычитаемое из уставки. † |

**Тип результата LMX:** `float`.

```c
float PIDController_Update ( PIDController * pid , float setpoint , float measurement )
```

**Нативный результат:** `float`.

**Форма вызова [`PIDController_Update`](../control.lm2#L27):**

```lm2
control\pid\PIDController_Update(input_pid input_setpoint input_measurement)
```

**Реализация C:** [PID.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=ru#line-16)

Источник: [PID.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-37) · [Адаптер LMX: control.lm2:17](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80) · [Исходник C: PID.h:37 (pid: PIDController_Update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-37) · [Адаптер LMX: control.lm2:17](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-17)

<a id="scenario-more_science_bounded_heater_control"></a>
**Ограниченный сигнал нагревателя**

Задание температуры равно 25, измерение — 20. Для понятного первого шага включим только пропорциональную часть регулятора с коэффициентом 2 и ограничим выход диапазоном [0,8].

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/control.lm2"

BoundedHeaterControl:
    return: int
    run:
        control\pid\PIDController: pid
        Standard\memset(@pid 0 sizeof(pid))
        pid\Kp := 2
        pid\T := 1
        pid\tau := 1
        pid\limMin := 0
        pid\limMax := 8
        pid\limMinInt := 0
        pid\limMaxInt := 0
        control\PIDController_Init(@pid)
        Standard\assert(control\PIDController_Update(@pid 25 20) = 8)
        Standard\assert(control\PIDController_Update(@pid 25 24) = 2)
        Standard\puts("heater commands = 8, 2")
        return: 0
```

Ошибка 5 дала бы команду 10, поэтому регулятор ограничивает её до 8. При следующем измерении 24 команда равна 2.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=ru&ref=main#line-1)
