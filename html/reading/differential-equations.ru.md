<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Численные алгоритмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-algorithms) · [Как numerical integration вычисляет накопленную величину по точкам](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-connection-differential-equations) · [Как optimization подбирает параметры и уменьшает ошибку](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-connection-differential-equations) · [Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru#reading-connection-differential-equations) · [Как feedback и PID controller приближают систему к цели](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru#reading-connection-differential-equations)

<details>
<summary>К разделам полной справки (14)</summary>

**science\_extra:liblsoda — справка по методам**

- [lsoda](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_beaed5e4b0c57a46)
- [lsoda\_create\_ctx](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_186995b9895bbc05)
- [lsoda\_create\_opt](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_989a0dc62724e5e0)
- [lsoda\_free](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_fce998da4c5b1e9d)
- [lsoda\_free\_opt](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_8a5ab182ea4a8ad6)
- [lsoda\_prepare](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_a540549d3eed5b8a)
- [lsoda\_reset](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_d9932705793db47b)

**Дифференциальные уравнения**

- [lsoda\_create\_ctx](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_186995b9895bbc05)
- [lsoda\_create\_opt](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_989a0dc62724e5e0)
- [lsoda\_prepare](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_a540549d3eed5b8a)
- [lsoda](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_beaed5e4b0c57a46)
- [lsoda\_free](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_fce998da4c5b1e9d)
- [lsoda\_free\_opt](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_8a5ab182ea4a8ad6)
- [lsoda\_reset](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_d9932705793db47b)

</details>

<a id="reading-content"></a>

# Как ODE solver вычисляет изменение состояния системы

Ordinary differential equation, или ODE, задаёт связь состояния с его скоростью изменения. Зная начальное состояние, численный метод шаг за шагом строит возможную траекторию системы.

## Правило изменения заменяет готовую траекторию

Для движения состояние может включать положение и скорость, а правило — ускорение. На каждом шаге solver получает значения производных для предложенного состояния и времени. Начальные условия выбирают конкретную траекторию из множества возможных. Единицы измерения должны согласовываться: скорость в метрах за секунду нельзя молча смешивать с шагом времени в миллисекундах.

<a id="reading-connection-astronomy"></a>

[Astronomy](../read.html?doc=html/reading/astronomy.ru.md&lang=ru#reading-content) показывает, зачем вместе с уравнениями хранить epoch и согласованные начальные параметры.

![Один шаг solver](images/differential-equations-1.ru.svg)

Метод использует правило изменения, чтобы продвинуть приближённое состояние вперёд по времени.

<a id="reading-quote-1"></a>

> Как и у любого другого differential equation, неизвестными здесь являются одна или несколько functions, и уравнение включает их derivatives. Термин ordinary используется в отличие от partial differential equations (PDE), которые могут зависеть от нескольких independent variables, а также, реже, в отличие от stochastic differential equations (SDE), где моделируемый процесс случаен.

[Источник: Ordinary differential equation](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text).


## Длина шага влияет на результат

Крупный шаг экономит вычисления, но может пропустить быстрое изменение. Маленький шаг требует больше работы. Adaptive solver оценивает локальную ошибку и подбирает шаг под заданные tolerances. Это не делает исходную модель точной автоматически: ошибки измерений, приближённые силы и неверные начальные условия остаются даже при очень аккуратном численном решении.

<a id="reading-connection-integration"></a>

[Numerical integration](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-content) помогает понять переход от мгновенного изменения к результату за интервал.

![Крупные и мелкие шаги](images/differential-equations-2.ru.svg)

Плотность шагов может меняться вдоль траектории, когда меняются требования к точности.

<a id="reading-quote-2"></a>

> Ordinary differential equations возникают во многих областях математики, социальных и естественных наук. Математическое описание изменений использует differentials и derivatives. Различные differentials, derivatives и functions связываются уравнениями; получившееся differential equation описывает динамически меняющиеся явления, развитие и вариации.

[Источник: Ordinary differential equation](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context).


## Некоторые системы требуют особого подхода

Stiffness возникает, когда устойчивость заставляет некоторые методы брать шаги намного меньше, чем хотелось бы по наблюдаемому изменению. Неявные методы могут помочь, ценой дополнительных вычислений. Отдельно обрабатывают события: контакт с границей, смену режима или остановку. Для проверки полезны сохранение известных величин и сравнение решений при более строгих tolerances.

<a id="reading-connection-optimization"></a>

[Optimization](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-content) использует решения модели для поиска параметров, согласующихся с наблюдениями.

<a id="reading-connection-feedback-control"></a>

[Feedback control](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru#reading-content) использует динамическую модель для выбора воздействий на наблюдаемый процесс.

<a id="reading-sources"></a>

## Источники, переводы и права

<a id="reading-source-1"></a>

1. **Ordinary differential equation** — [выбранное место статьи](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text), [авторы и история изменений](https://en.wikipedia.org/wiki/Ordinary_differential_equation?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

<a id="reading-source-2"></a>

2. **Ordinary differential equation** — [выбранное место статьи](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context), [авторы и история изменений](https://en.wikipedia.org/wiki/Ordinary_differential_equation?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

Новые пояснения, переводы и SVG-рисунки этой страницы подготовлены для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, перечисленные источники, лицензию и собственные изменения. Все рисунки здесь созданы заново; изображения из чужих статей не копировались.

<details>
<summary>Все связанные материалы из справки (5)</summary>

Внешние руководства, DevDocs, исходники и репозитории сохраняют собственные лицензии. DevDocs объединяет документацию разных проектов: её условия следует смотреть у соответствующего upstream. Приведённые ниже ссылки не переносят чужую документацию или код под лицензию этой страницы.

- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations)
- [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)
- [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5)

</details>

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Численные алгоритмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-algorithms) · [Как numerical integration вычисляет накопленную величину по точкам](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-connection-differential-equations) · [Как optimization подбирает параметры и уменьшает ошибку](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-connection-differential-equations) · [Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru#reading-connection-differential-equations) · [Как feedback и PID controller приближают систему к цели](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru#reading-connection-differential-equations)

<details>
<summary>К разделам полной справки (14)</summary>

**science\_extra:liblsoda — справка по методам**

- [lsoda](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_beaed5e4b0c57a46)
- [lsoda\_create\_ctx](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_186995b9895bbc05)
- [lsoda\_create\_opt](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_989a0dc62724e5e0)
- [lsoda\_free](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_fce998da4c5b1e9d)
- [lsoda\_free\_opt](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_8a5ab182ea4a8ad6)
- [lsoda\_prepare](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_a540549d3eed5b8a)
- [lsoda\_reset](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md&lang=ru#method-capi_d9932705793db47b)

**Дифференциальные уравнения**

- [lsoda\_create\_ctx](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_186995b9895bbc05)
- [lsoda\_create\_opt](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_989a0dc62724e5e0)
- [lsoda\_prepare](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_a540549d3eed5b8a)
- [lsoda](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_beaed5e4b0c57a46)
- [lsoda\_free](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_fce998da4c5b1e9d)
- [lsoda\_free\_opt](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_8a5ab182ea4a8ad6)
- [lsoda\_reset](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#reading-method-capi_d9932705793db47b)

</details>
