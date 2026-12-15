<details>
<summary>Связанные материалы (8)</summary>

- [LMX adapter: control.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-18)
- [LMX adapter: control.lm2:32](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-32)
- [Исходник C: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-36)
- [Исходник C: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-37)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Репозиторий: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Репозиторий: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)
- [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Наблюдение и управление](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-measurements) · [Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-connection-feedback-control) · [Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-connection-feedback-control) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-feedback-control)

<a id="reading-content"></a>

# Как feedback и PID controller приближают систему к цели

Feedback — обратная связь: система измеряет результат своего действия и сравнивает его с целью. PID controller использует текущую ошибку, её накопление и скорость изменения, чтобы непрерывно корректировать управляющее воздействие.

## Цель и измерение образуют error

Setpoint задаёт желаемое значение, measurement показывает текущее. Их разность — error. Controller преобразует её в действие: например, изменение мощности нагревателя. Объект реагирует с собственной скоростью, а sensor сообщает новый результат. Задержка измерения или воздействия входит в этот круг и может сделать слишком энергичную реакцию неустойчивой.

<a id="reading-connection-sensor-fusion"></a>

[Sensor fusion](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-content) может дать controller оценку состояния из нескольких несовершенных измерений.

<a id="reading-figure-1"></a>

![Замкнутая обратная связь](images/feedback-control-1.ru.svg)

Измеренный результат возвращается к сравнению с целью, замыкая feedback loop.

<a id="reading-quote-1"></a>

> Proportional–integral–derivative (PID) controller, или three-term controller, — механизм control loop на основе feedback, обычно используемый для управления машинами и процессами, которым нужны непрерывное управление и автоматическая подстройка. Он применяется в industrial control systems и других задачах, требующих постоянного управления через modulation без вмешательства человека.

перевод [Proportional–integral–derivative (PID) controller, или three-term controller, — механизм…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Три составляющие смотрят на ошибку по-разному

Proportional term реагирует на текущую error. Integral term накапливает прошлую, помогая устранить устойчивое смещение. Derivative term учитывает скорость изменения и может сдерживать резкое движение. Коэффициенты связывают эти вклады с единицами и периодом обновления. Они требуют настройки под конкретный объект, а не копирования только по похожему названию устройства.

<a id="reading-connection-differential-equations"></a>

Модель процесса часто задаётся [differential equations](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-content); она помогает связать воздействие controller с изменением состояния.

<a id="reading-figure-2"></a>

![Три вклада PID](images/feedback-control-2.ru.svg)

Три составляющие по-разному используют текущую error, её накопление и скорость изменения.

<a id="reading-quote-2"></a>

> Integral component (I) учитывает накопленную сумму прошлых ошибок, устраняя остающиеся steady-state errors и длительные отклонения. Derivative component (D) оценивает будущую тенденцию error по скорости её изменения; это помогает уменьшать overshoot и повышать устойчивость, особенно при быстрых изменениях системы.

перевод [Integral component (I) учитывает накопленную сумму прошлых ошибок…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Реальный actuator имеет пределы

Нагреватель не выдаст отрицательную мощность и не превысит свой максимум. При достижении такого предела integral может продолжать накапливаться. Anti-windup ограничивает или корректирует этот накопленный вклад, чтобы controller не продолжал требовать недоступное воздействие. Derivative чувствителен к шуму и часто требует фильтрации. Испытания включают изменение цели, возмущение и достижение пределов, чтобы увидеть overshoot — переход регулируемой величины за целевой уровень, — время установления и поведение после возвращения в рабочий диапазон.

<a id="reading-connection-fieldbus"></a>

[Fieldbus](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-content) связывает датчики и исполнительные устройства; время обмена становится частью control loop.

<a id="reading-figure-3"></a>

![Запрос выше лимита не добавляет мощности](images/feedback-control-3.ru.svg)

Условный heater увеличивает мощность до 100%, после чего кривая остаётся горизонтальной, хотя запрос растёт. Если integral продолжит накапливаться на этом участке, требуемое действие станет недоступным; anti-windup ограничивает или корректирует такой вклад.

<a id="reading-example-feedback-control-lmx-1"></a>

### Задать gains, период и limits

pid объявлен и обнулён, поэтому Ki=Kd=0.

```lmx
pid\Kp := 2
pid\T := 1
pid\tau := 1
pid\limMin := 0
pid\limMax := 8
pid\limMinInt := 0
pid\limMaxInt := 0
control\PIDController_Init(@pid)
```

Kp=2, период T=1, output ограничен диапазоном 0…8.

Пример и операции: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=ru#line-9) · [control\\PIDController\_Init](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-37).

<a id="reading-figure-4"></a>

![Задать gains, период и limits](images/feedback-control-4.ru.svg)

Kp=2, период T=1, output ограничен диапазоном 0…8.

## Ограничение мощности видно в двух числах

В heater-примере setpoint 25 и measurement 20 дают error 5. При Kp = 2 proportional request равен 10, но actuator limit обрезает output до 8. Когда measurement становится 24, request падает до 2 и помещается в допустимый диапазон. Здесь Ki и Kd равны нулю: пример намеренно отделяет proportional response от memory остальных частей PID.

<a id="reading-quote-3"></a>

> Каждый PID controller должен иметь отдельную instance structure.

перевод [Каждый PID controller должен иметь отдельную instance structure…](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html#:~:text=A%20separate%20instance%20structure%20must%20be%20defined%20for%20each%20PID%20Controller.).


<a id="reading-example-feedback-control-lmx-2"></a>

### Большая error достигает limit

Используется подготовленный PID; setpoint=25, measurement=20.

```lmx
Standard\assert(control\PIDController_Update(@pid 25 20) = 8)
```

Request 2×5=10 ограничивается до 8.

Пример и операции: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=ru#line-17) · [control\\PIDController\_Update](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-27).

<a id="reading-figure-5"></a>

![Большая error достигает limit](images/feedback-control-5.ru.svg)

Request 2×5=10 ограничивается до 8.

## State controller нужно согласовать со временем

Sampling period — интервал между updates — участвует в integral и derivative terms. Если update вызывается вдвое реже, нельзя молча считать прежний период правильным. Anti-windup ограничивает накопление integral при насыщении actuator. Reset очищает state и потому тоже меняет дальнейшую реакцию. Проверять controller удобно сначала на известной model и записанном signal, где видны error, output и ограничения во времени.

<a id="reading-example-feedback-control-lmx-3"></a>

### У цели output уменьшается

Тот же controller получает новое measurement 24.

```lmx
Standard\assert(control\PIDController_Update(@pid 25 24) = 2)
```

Error 1 даёт output 2, уже без clipping.

Пример и операции: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=ru#line-18) · [control\\PIDController\_Update](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-27).

<a id="reading-figure-6"></a>

![У цели output уменьшается](images/feedback-control-6.ru.svg)

Error 1 даёт output 2, уже без clipping.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Наблюдение и управление](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-measurements) · [Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-connection-feedback-control) · [Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-connection-feedback-control) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-feedback-control)

**К разделам полной справки:** [PIDController\_Init](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.ru.md&lang=ru#method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.ru.md&lang=ru#method-capi_939f3e869425716a) · [PIDController\_Init](../read.html?doc=html/operators/control.ru.md&lang=ru#reading-method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=html/operators/control.ru.md&lang=ru#reading-method-capi_939f3e869425716a)

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. PID controller — перевод [Proportional–integral–derivative (PID) controller, или three-term controller, — механизм…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

<a id="reading-source-2"></a>

2. PID controller — перевод [Integral component (I) учитывает накопленную сумму прошлых ошибок…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

<a id="reading-source-3"></a>

3. CMSIS-DSP: PID state — перевод [Каждый PID controller должен иметь отдельную instance structure…](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html#:~:text=A%20separate%20instance%20structure%20must%20be%20defined%20for%20each%20PID%20Controller.).

<details>
<summary>Связанные материалы (8)</summary>

- [LMX adapter: control.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-18)
- [LMX adapter: control.lm2:32](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-32)
- [Исходник C: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-36)
- [Исходник C: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-37)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Репозиторий: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Репозиторий: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)
- [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80)

</details>


Wikipedia contributors: [PID controller — авторы и история изменений](https://en.wikipedia.org/wiki/PID_controller?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Arm / CMSIS-DSP contributors: [CMSIS-DSP: PID state](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html). [Условия источника](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
