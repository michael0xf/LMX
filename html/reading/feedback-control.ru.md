<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Наблюдение и управление](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-measurements) · [Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-connection-feedback-control) · [Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-connection-feedback-control) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-feedback-control)

**К разделам полной справки:** [PIDController\_Init](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.ru.md&lang=ru#method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.ru.md&lang=ru#method-capi_939f3e869425716a) · [PIDController\_Init](../read.html?doc=html/operators/control.ru.md&lang=ru#reading-method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=html/operators/control.ru.md&lang=ru#reading-method-capi_939f3e869425716a)

<a id="reading-content"></a>

# Как feedback и PID controller приближают систему к цели

Feedback — обратная связь: система измеряет результат своего действия и сравнивает его с целью. PID controller использует эту ошибку, чтобы непрерывно корректировать управляющее воздействие.

## Цель и измерение образуют error

Setpoint задаёт желаемое значение, measurement показывает текущее. Их разность — error. Controller преобразует её в действие: например, изменение мощности нагревателя. Объект реагирует с собственной скоростью, а sensor сообщает новый результат. Задержка измерения или воздействия входит в этот круг и может сделать слишком энергичную реакцию неустойчивой.

<a id="reading-connection-sensor-fusion"></a>

[Sensor fusion](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-content) может дать controller оценку состояния из нескольких несовершенных измерений.

![Замкнутая обратная связь](images/feedback-control-1.ru.svg)

Измеренный результат возвращается к сравнению с целью, замыкая feedback loop.

<a id="reading-quote-1"></a>

> Proportional–integral–derivative (PID) controller, или three-term controller, — механизм control loop на основе feedback, обычно используемый для управления машинами и процессами, которым нужны непрерывное управление и автоматическая подстройка. Он применяется в industrial control systems и других задачах, требующих постоянного управления через modulation без вмешательства человека.

[Источник: PID controller](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Три составляющие смотрят на ошибку по-разному

Proportional term реагирует на текущую error. Integral term накапливает прошлую, помогая устранить устойчивое смещение. Derivative term учитывает скорость изменения и может сдерживать резкое движение. Коэффициенты связывают эти вклады с единицами и периодом обновления. Они требуют настройки под конкретный объект, а не копирования только по похожему названию устройства.

<a id="reading-connection-differential-equations"></a>

Модель процесса часто задаётся [differential equations](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-content); она помогает связать воздействие controller с изменением состояния.

![Три вклада PID](images/feedback-control-2.ru.svg)

Три составляющие по-разному используют текущую error, её накопление и скорость изменения.

<a id="reading-quote-2"></a>

> Integral component (I) учитывает накопленную сумму прошлых ошибок, устраняя остающиеся steady-state errors и длительные отклонения. Derivative component (D) оценивает будущую тенденцию error по скорости её изменения; это помогает уменьшать overshoot и повышать устойчивость, особенно при быстрых изменениях системы.

[Источник: PID controller](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Реальный actuator имеет пределы

Нагреватель не выдаст отрицательную мощность и не превысит свой максимум. При насыщении integral может продолжать накапливаться; anti-windup ограничивает последствия. Derivative чувствителен к шуму и часто требует фильтрации. Испытания включают изменение цели, возмущение и достижение пределов, чтобы увидеть overshoot, время установления и поведение после возвращения в рабочий диапазон.

<a id="reading-connection-fieldbus"></a>

[Fieldbus](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-content) связывает датчики и исполнительные устройства; время обмена становится частью control loop.

<a id="reading-sources"></a>

## Источники, переводы и права

<a id="reading-source-1"></a>

1. **PID controller** — [выбранное место статьи](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text), [авторы и история изменений](https://en.wikipedia.org/wiki/PID_controller?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

<a id="reading-source-2"></a>

2. **PID controller** — [выбранное место статьи](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text), [авторы и история изменений](https://en.wikipedia.org/wiki/PID_controller?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

Новые пояснения, переводы и SVG-рисунки этой страницы подготовлены для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, перечисленные источники, лицензию и собственные изменения. Все рисунки здесь созданы заново; изображения из чужих статей не копировались.

<details>
<summary>Все связанные материалы из справки (8)</summary>

Внешние руководства, DevDocs, исходники и репозитории сохраняют собственные лицензии. DevDocs объединяет документацию разных проектов: её условия следует смотреть у соответствующего upstream. Приведённые ниже ссылки не переносят чужую документацию или код под лицензию этой страницы.

- [Адаптер LMX: control.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-18)
- [Адаптер LMX: control.lm2:32](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=ru#line-32)
- [Исходник C: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-36)
- [Исходник C: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=ru#line-37)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Репозиторий: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Репозиторий: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)
- [Википедия: ПИД-регулятор](https://ru.wikipedia.org/wiki/%D0%9F%D0%98%D0%94-%D1%80%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80)

</details>

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Наблюдение и управление](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-measurements) · [Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru#reading-connection-feedback-control) · [Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru#reading-connection-feedback-control) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-feedback-control)

**К разделам полной справки:** [PIDController\_Init](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.ru.md&lang=ru#method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.ru.md&lang=ru#method-capi_939f3e869425716a) · [PIDController\_Init](../read.html?doc=html/operators/control.ru.md&lang=ru#reading-method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=html/operators/control.ru.md&lang=ru#reading-method-capi_939f3e869425716a)
