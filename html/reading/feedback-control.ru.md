<details>
<summary>Связанные материалы (6)</summary>

- [Исходник C: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-36)
- [Исходник C: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-37)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Репозиторий: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Репозиторий: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)
- [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Наблюдение и управление](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-measurements) · [Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-connection-feedback-control) · [Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-connection-feedback-control) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-feedback-control) · [Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-connection-feedback-control) · [Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru#reading-connection-feedback-control)

<a id="reading-content"></a>

# Как feedback и PID controller приближают систему к цели

Feedback — обратная связь: система измеряет результат своего действия и сравнивает его с целью. Например, нагреватель получает новую команду после измерения температуры. PID controller вырабатывает такую команду из текущей ошибки, её накопления и скорости изменения.

## Измерение замыкает круг

Setpoint — желаемое значение, measurement — измеренное. Их разность задаёт error. Controller, вычислитель управляющего действия, превращает её в команду actuator, исполнительному устройству. Sensor измеряет новый результат, и feedback loop, замкнутый круг обратной связи, повторяется.

Процесс реагирует не мгновенно. Между командой и новым измерением есть задержки, поэтому слишком сильная поправка может прийти, когда состояние уже изменилось. Управление учитывает динамику всего круга.

<a id="reading-connection-fieldbus"></a>

[Fieldbus, сеть обмена устройств](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-content), переносит измерения и команды. Его задержки входят в тот же feedback loop, что и время реакции нагревателя или двигателя.

<a id="reading-connection-sensor-fusion"></a>

[Sensor fusion — объединение нескольких наблюдений](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-content) может дать controller оценку состояния. Важно знать её время и неопределённость, чтобы команда относилась к текущему процессу.

<a id="reading-figure-1"></a>

![Замкнутая обратная связь](images/feedback-control-1.ru.svg)

Измеренный результат возвращается к сравнению с целью, замыкая feedback loop.

<a id="reading-quote-1"></a>

> Proportional–integral–derivative (PID) controller, или three-term controller, — механизм control loop на основе feedback, обычно используемый для управления машинами и процессами, которым нужны непрерывное управление и автоматическая подстройка. Он применяется в industrial control systems и других задачах, требующих постоянного управления через modulation без вмешательства человека.

перевод [Proportional–integral–derivative (PID) controller, или three-term controller, — механизм…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


<a id="reading-example-measure-feedback-control"></a>

### Насколько холоднее, чем нужно?

В оранжерее 18 градусов. Хотим поддерживать 21. Сначала найдём ошибку, то есть разность заданной и измеренной температур.

```lmx
target :int 21
actual :int 18
return: target - actual
```

Сейчас ошибка равна +3.

Полный пример: [reading\_measurements.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_measurements.lm2&lang=ru#line-21).

<a id="reading-figure-7"></a>

![Вверху температура, внизу ошибка](images/feedback-control-7.ru.svg)

При 22 градусах знак меняется. Отрицательное значение сообщает, что температура уже выше заданной.

## Три взгляда на одну ошибку

PID означает proportional–integral–derivative. Proportional term усиливает текущую error. Integral term накапливает её за время и помогает убрать steady-state error — остаточное отклонение после установления режима. Derivative term реагирует на скорость изменения; в некоторых реализациях он берётся по measurement, чтобы скачок setpoint не давал резкого толчка.

Gains Kp, Ki и Kd задают силу этих вкладов. Overshoot означает переход регулируемой величины за цель. Настройка ищет полезное сочетание скорости реакции, устойчивости и допустимого overshoot для конкретного процесса.

<a id="reading-connection-filters"></a>

Derivative реагирует и на быстрый noise. [Filter, обработка сигнала с памятью или соседними значениями](../read.html?doc=html/reading/filters.ru.md&lang=ru#reading-content), может ослабить шум, но его задержка тоже входит в feedback loop.

<a id="reading-figure-2"></a>

![Три вклада PID](images/feedback-control-2.ru.svg)

Три составляющие по-разному используют текущую error, её накопление и скорость изменения.

<a id="reading-quote-2"></a>

> Integral component (I) учитывает накопленную сумму прошлых ошибок, устраняя остающиеся steady-state errors и длительные отклонения. Derivative component (D) оценивает будущую тенденцию error по скорости её изменения; это помогает уменьшать overshoot и повышать устойчивость, особенно при быстрых изменениях системы.

перевод [Integral component (I) учитывает накопленную сумму прошлых ошибок…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Запрос не отменяет предела мощности

Saturation наступает, когда actuator достиг предела. Нагреватель с максимальной мощностью не станет сильнее от ещё большего запроса. Если integral продолжает расти, после изменения условий controller может долго требовать недоступное действие. Это windup.

Anti-windup ограничивает или исправляет накопленный вклад. Один подход — conditional integration: накопление приостанавливается при условиях, когда оно ухудшает выход из saturation. В примере ниже Ki и Kd равны нулю; так можно отдельно увидеть proportional response и clipping, ограничение команды диапазоном.

<a id="reading-figure-3"></a>

![Запрос выше лимита не добавляет мощности](images/feedback-control-3.ru.svg)

Условный heater увеличивает мощность до 100%, после чего кривая остаётся горизонтальной, хотя запрос растёт. Если integral продолжит накапливаться на этом участке, требуемое действие станет недоступным; anti-windup ограничивает или корректирует такой вклад.

<a id="reading-quote-4"></a>

> Другая распространённая anti-windup стратегия основана на условном интегрировании.

перевод [Другая распространённая…](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html#:~:text=Another%20common%20anti-windup%20strategy).


<a id="reading-example-feedback-control-lmx-1"></a>

### Коэффициенты, период и пределы регулятора

pid обнулён, поэтому Ki=Kd=0. Зададим Kp=2, sampling period T=1 и предел output от 0 до 8.

```lmx
pid\Kp := 2
pid\T := 1
pid\tau := 1
pid\limMin := 0
pid\limMax := 8
pid\limMinInt := 0
pid\limMaxInt := 0
control.PIDController_Init(@pid)
```

Подготовлен proportional controller внутри PID-структуры. Накопленная integral часть здесь не участвует.

Полный пример: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=ru#line-9).

<a id="reading-figure-4"></a>

![Задать gains, период и limits](images/feedback-control-4.ru.svg)

Kp=2, период T=1, output ограничен диапазоном 0…8.

## Как регулятор реагирует на большое отклонение

Для setpoint 25 и measurement 20 получаем error 5. При Kp = 2 запрос равен 10, но разрешённый output ограничен 8. Возвращённое число 8 означает применимую команду, а не температуру, которой прибор уже достиг.

В полном процессе после этой команды пройдёт время, объект изменится, а sensor даст новое измерение. Здесь два заданных измерения позволяют проверить вычислительную часть без модели нагрева.

<a id="reading-connection-differential-equations"></a>

Чтобы увидеть, как команда меняет температуру, нужна модель процесса. [ODE — уравнение скорости изменения состояния](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-content) может связать мощность с дальнейшей траекторией температуры.

<a id="reading-connection-elementary-functions"></a>

Простая тепловая модель может использовать [exponential, изменение со скоростью, пропорциональной текущему отклонению](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-content). Так команда и последующее measurement связываются через время.

<a id="reading-example-feedback-control-lmx-2"></a>

### Почему при большой ошибке регулятор выдаёт предельное значение

Подготовленный controller получает цель 25 и измерение 20.

```lmx
Standard\assert(control.PIDController_Update(@pid 25 20) = 8)
```

Расчёт даёт `2 × (25 − 20) = 10`, на выходе получаем предельные 8. Теперь мысленно заменим измерение 20 на 21 при тех же начальных условиях. Запрос станет равен 8, и на выходе снова будут 8.

Одно и то же показание на выходе получилось при двух разных отклонениях. Поэтому для разбора работы регулятора полезно сохранить и [входное измерение](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-content).

Полный пример: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=ru#line-17).

<a id="reading-figure-5"></a>

![Большая error достигает limit](images/feedback-control-5.ru.svg)

Request 2×5=10 ограничивается до 8.

## Как время влияет на память регулятора

Sampling period — промежуток между updates — участвует в integral и derivative. Если вызовы стали реже, прежнее значение периода уже не описывает опыт. State controller хранит накопление и предыдущие значения; reset очищает эту память и меняет последующую реакцию. Разным PID нужны отдельные состояния.

Во втором наблюдении measurement уже равно 24, error равна 1, и команда 2 помещается в диапазон. Этот короткий пример проверяет уменьшение действия у цели; поведение полного PID дополнительно зависит от его памяти, шумов и задержек.

<a id="reading-quote-3"></a>

> Каждый PID controller должен иметь отдельную instance structure.

перевод [Каждый PID controller должен иметь отдельную instance structure…](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html#:~:text=A%20separate%20instance%20structure%20must%20be%20defined%20for%20each%20PID%20Controller.).


<a id="reading-example-feedback-control-lmx-3"></a>

### Как меняется сигнал регулятора при приближении к цели

Цель остаётся 25; новое измерение 24 ближе к ней.

```lmx
Standard\assert(control.PIDController_Update(@pid 25 24) = 2)
```

Команда 2 × (25 − 24) = 2 уже не достигает предела, поэтому clipping её не меняет.

Полный пример: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=ru#line-18).

<a id="reading-figure-6"></a>

![У цели output уменьшается](images/feedback-control-6.ru.svg)

Error 1 даёт output 2, уже без clipping.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Наблюдение и управление](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-measurements) · [Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-connection-feedback-control) · [Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-connection-feedback-control) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-feedback-control) · [Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-connection-feedback-control) · [Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru#reading-connection-feedback-control)

**К разделам полной справки:** [PIDController\_Init](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.ru.md&lang=ru#method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.ru.md&lang=ru#method-capi_939f3e869425716a) · [PIDController\_Init](../read.html?doc=html/operators/control.ru.md&lang=ru#reading-method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=html/operators/control.ru.md&lang=ru#reading-method-capi_939f3e869425716a)

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. PID controller — перевод [Proportional–integral–derivative (PID) controller, или three-term controller, — механизм…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

<a id="reading-source-2"></a>

2. PID controller — перевод [Integral component (I) учитывает накопленную сумму прошлых ошибок…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

<a id="reading-source-3"></a>

3. CMSIS-DSP: PID state — перевод [Каждый PID controller должен иметь отдельную instance structure…](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html#:~:text=A%20separate%20instance%20structure%20must%20be%20defined%20for%20each%20PID%20Controller.).

<a id="reading-source-4"></a>

4. MathWorks: anti-windup control — перевод [Другая распространённая…](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html#:~:text=Another%20common%20anti-windup%20strategy).

<details>
<summary>Связанные материалы (6)</summary>

- [Исходник C: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-36)
- [Исходник C: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-37)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Репозиторий: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Репозиторий: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)
- [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80)

</details>


Wikipedia contributors: [PID controller — авторы и история изменений](https://en.wikipedia.org/wiki/PID_controller?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Arm / CMSIS-DSP contributors: [CMSIS-DSP: PID state](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html). [Условия источника](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html).

The MathWorks, Inc.: [MathWorks: anti-windup control](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
