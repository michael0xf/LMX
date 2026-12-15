<details>
<summary>Связанные материалы (5)</summary>

- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations)
- [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)
- [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Численные алгоритмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-algorithms) · [Как numerical integration вычисляет накопленную величину по точкам](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-connection-differential-equations) · [Как optimization подбирает параметры и уменьшает ошибку](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-connection-differential-equations) · [Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru#reading-connection-differential-equations) · [Как feedback и PID controller приближают систему к цели](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru#reading-connection-differential-equations)

<a id="reading-content"></a>

# Как ODE solver вычисляет изменение состояния системы

Ordinary differential equation, или ODE, задаёт связь состояния с его скоростью изменения. Зная начальное состояние, численный метод шаг за шагом строит возможную траекторию системы.

## Правило изменения заменяет готовую траекторию

Для движения состояние может включать положение и скорость, а правило — ускорение. На каждом шаге solver получает значения производных для предложенного состояния и времени. Начальные условия выбирают конкретную траекторию из множества возможных. Единицы измерения должны согласовываться: скорость в метрах за секунду нельзя молча смешивать с шагом времени в миллисекундах.

<a id="reading-connection-astronomy"></a>

[Astronomy](../read.html?doc=html/reading/astronomy.ru.md&lang=ru#reading-content) показывает, зачем вместе с уравнениями хранить epoch и согласованные начальные параметры.

<a id="reading-figure-1"></a>

![Один шаг solver](images/differential-equations-1.ru.svg)

Метод использует правило изменения, чтобы продвинуть приближённое состояние вперёд по времени.

<a id="reading-quote-1"></a>

> Как и у любого другого differential equation, неизвестными здесь являются одна или несколько functions, и уравнение включает их derivatives. Термин ordinary используется в отличие от partial differential equations (PDE), которые могут зависеть от нескольких independent variables, а также, реже, в отличие от stochastic differential equations (SDE), где моделируемый процесс случаен.

перевод [Как и у любого другого differential equation, неизвестными…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text).


## Длина шага влияет на результат

Крупный шаг экономит вычисления, но может пропустить быстрое изменение. Маленький шаг требует больше работы. Adaptive solver оценивает локальную ошибку и подбирает шаг под заданные tolerances — пределы оценённой погрешности. Это не делает исходную модель точной автоматически: ошибки измерений, приближённые силы и неверные начальные условия остаются даже при очень аккуратном численном решении.

<a id="reading-connection-integration"></a>

[Numerical integration](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-content) помогает понять переход от мгновенного изменения к результату за интервал.

<a id="reading-figure-2"></a>

![Крупные и мелкие шаги](images/differential-equations-2.ru.svg)

Плотность шагов может меняться вдоль траектории, когда меняются требования к точности.

<a id="reading-quote-2"></a>

> Ordinary differential equations возникают во многих областях математики, социальных и естественных наук. Математическое описание изменений использует differentials и derivatives. Различные differentials, derivatives и functions связываются уравнениями; получившееся differential equation описывает динамически меняющиеся явления, развитие и вариации.

перевод [Ordinary differential equations возникают во многих областях математики…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context).


## Некоторые системы требуют особого подхода

Stiffness возникает, когда устойчивость заставляет некоторые методы брать шаги намного меньше, чем хотелось бы по наблюдаемому изменению. Implicit method задаёт следующий шаг уравнением, в котором новое, ещё неизвестное состояние само участвует в вычислении скорости изменения. Это может помочь с устойчивостью, но на каждом шаге приходится дополнительно решать уравнение или систему уравнений. Отдельно обрабатывают события: контакт с границей, смену режима или остановку. Для проверки полезны сохранение известных величин и сравнение решений при более строгих tolerances.

<a id="reading-connection-optimization"></a>

[Optimization](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-content) использует решения модели для поиска параметров, согласующихся с наблюдениями.

<a id="reading-connection-feedback-control"></a>

[Feedback control](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru#reading-content) использует динамическую модель для выбора воздействий на наблюдаемый процесс.

<a id="reading-figure-3"></a>

![Неизвестное состояние входит в своё уравнение](images/differential-equations-3.ru.svg)

В implicit step неизвестное новое состояние участвует в вычислении производной, а производная — в уравнении этого же шага. Стрелки показывают зависимости; замкнутую часть нужно решать совместно, а не один раз проходить как готовую последовательность.

<a id="reading-example-differential-equations-lmx-1"></a>

### Задать rate и tolerance

context и options обнулены; rtol=[10⁻⁹], atol=[10⁻¹¹], state=[1], time=0.

```lmx
context\function := LsodaNative\decayDerivative()
context\neq := 1
context\state := 1
options\itask := 1
options\rtol := @rtol[0]
options\atol := @atol[0]
Standard\assert(math\ode\lsoda_prepare(@context @options))
```

Callback задаёт y′=−y; подготовка solver ещё не продвигает time.

Пример и операции: [more\_science\_exponential\_decay.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=ru#line-16) · [math\\ode\\lsoda\_prepare](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36424).

<a id="reading-figure-4"></a>

![Задать rate и tolerance](images/differential-equations-4.ru.svg)

Callback задаёт y′=−y; подготовка solver ещё не продвигает time.

## Decay даёт готовую проверку solver

Для equation y′ = −y и initial value y(0) = 1 точное решение равно exp(−t). На t = 2 получается примерно 0.135335. LSODA-пример передаёт derivative callback — функцию вычисления правой части — и сравнивает numeric result с этим значением. Начальное условие обязательно: одна и та же derivative rule описывает целое семейство trajectories.

<a id="reading-quote-3"></a>

> dy/dt = f(t,y)

перевод [dy/dt = f(t,y)…](https://github.com/sdwfrost/liblsoda#liblsoda).


<a id="reading-example-differential-equations-lmx-2"></a>

### Продвинуться до t = 2

Solver подготовлен для initial value y(0)=1.

```lmx
Standard\assert(math\ode\lsoda(@context @state[0] @time 2) = 2)
Standard\assert(context\state = 2 && time = 2)
Standard\assert(math\fabs(state[0] - math\exp(-2.0)) < 2e-9)
math\ode\lsoda_free(@context)
```

Numeric result сравнивается с exp(−2), затем resources освобождаются.

Пример и операции: [more\_science\_exponential\_decay.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=ru#line-23) · [math\\ode\\lsoda](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36409) · [math\\fabs](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36711) · [math\\exp](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36704) · [math\\ode\\lsoda\_free](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36436).

<a id="reading-figure-5"></a>

![Продвинуться до t = 2](images/differential-equations-5.ru.svg)

Numeric result сравнивается с exp(−2), затем resources освобождаются.

## Tolerance относится к ошибке, а не к шагу времени

Relative tolerance ограничивает ошибку относительно размера state, absolute tolerance задаёт полезный порог около нуля. Solver может делать несколько внутренних steps между двумя запрошенными output times. Stiffness — ситуация, когда разные скорости изменения заставляют простой method брать очень маленькие steps ради устойчивости, — меняет выбор algorithm. При discontinuity, скачке правила, интегрирование обычно разбивают на части и передают новое состояние явно.

<a id="reading-example-differential-equations-lmx-3"></a>

### Площадь под тем же decay

Это другой вопрос: integral exp(−t) на [0,+∞), а не value в t=2.

```lmx
error :double
int: evaluations status
integral :double math\integrate\lmx_quadpack_dqagi(QuadpackNative\exponentialIntegrand() 0 1 1e-10 1e-10 @error @evaluations @status 0)
Standard\assert(status = 0 && evaluations > 0)
Standard\assert(math\fabs(integral - 1) < 1e-9 && error < 1e-9)
```

Finite total area 1 сосуществует с бесконечным временем затухания.

Пример и операции: [more\_science\_infinite\_decay\_integral.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.lm3&lang=ru#line-7) · [math\\integrate\\lmx\_quadpack\_dqagi](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3530) · [math\\fabs](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36711).

<a id="reading-figure-6"></a>

![Площадь под тем же decay](images/differential-equations-6.ru.svg)

Finite total area 1 сосуществует с бесконечным временем затухания.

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

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Ordinary differential equation — перевод [Как и у любого другого differential equation, неизвестными…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text).

<a id="reading-source-2"></a>

2. Ordinary differential equation — перевод [Ordinary differential equations возникают во многих областях математики…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context).

<a id="reading-source-3"></a>

3. liblsoda: initial-value equation — перевод [dy/dt = f(t,y)…](https://github.com/sdwfrost/liblsoda#liblsoda).

<details>
<summary>Связанные материалы (5)</summary>

- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations)
- [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)
- [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5)

</details>


Wikipedia contributors: [Ordinary differential equation — авторы и история изменений](https://en.wikipedia.org/wiki/Ordinary_differential_equation?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

liblsoda contributors; Linda Petzold and Alan Hindmarsh (LSODA): [liblsoda: initial-value equation](https://github.com/sdwfrost/liblsoda). [Условия источника](https://github.com/sdwfrost/liblsoda#liblsoda).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
