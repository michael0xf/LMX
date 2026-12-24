<details>
<summary>Связанные материалы (5)</summary>

- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Википедия: Numerical methods for ordinary differential equations (англ.)](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations)
- [Репозиторий: liblsoda](https://github.com/sdwfrost/liblsoda)
- [Википедия: Обыкновенное дифференциальное уравнение](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8B%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B8%D1%84%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D1%83%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5)

</details>

<a id="reading-navigation-top"></a>

<details>
<summary>К разделам занимательного чтения (7)</summary>

**index.ru.md**

- [Числа и вычислительные методы / Численные алгоритмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-algorithms)

**integration.ru.md**

- [Как numerical integration вычисляет накопленную величину по точкам](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-connection-differential-equations)

**optimization.ru.md**

- [Как optimization подбирает параметры и уменьшает ошибку](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-connection-differential-equations)

**astronomy.ru.md**

- [Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru#reading-connection-differential-equations)

**feedback-control.ru.md**

- [Как feedback и PID controller приближают систему к цели](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru#reading-connection-differential-equations)

**special-functions.ru.md**

- [Зачем нужны special functions и где они возникают](../read.html?doc=html/reading/special-functions.ru.md&lang=ru#reading-connection-differential-equations)

**music-synthesis.ru.md**

- [Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru#reading-connection-differential-equations)

</details>

<a id="reading-content"></a>

# Как ODE solver вычисляет изменение состояния системы

Ordinary differential equation, или ODE, описывает, как состояние меняется, вместо того чтобы сразу задавать всю траекторию. Состоянием могут быть положение и скорость, температура или концентрация. Начальное значение выбирает отправную точку, а numerical solver шаг за шагом продолжает движение по правилу.

## У состояния есть скорость изменения

Derivative — производная — показывает мгновенную скорость изменения. В записи y′ = f(t, y) время t и текущее состояние y определяют эту скорость. Solver — численный решатель — запрашивает f для выбранных промежуточных состояний. Callback передаёт правило библиотеке в виде вызываемой функции.

Ordinary означает зависимость от одной независимой переменной, здесь времени. Partial differential equation, PDE, связывает изменения по нескольким переменным, например по времени и пространству. Stochastic differential equation, SDE, дополнительно включает случайную составляющую. Для следующего примера достаточно обычной ODE.

<a id="reading-connection-astronomy"></a>

В [astrometry — вычислении небесных положений](../read.html?doc=html/reading/astronomy.ru.md&lang=ru#reading-content) начальные данные приходят с epoch, моментом их задания. Без этой временной привязки траекторию нельзя сопоставить наблюдению.

<a id="reading-connection-special-functions"></a>

Повторяющиеся уравнения приводят к [special functions, именованным математическим зависимостям](../read.html?doc=html/reading/special-functions.ru.md&lang=ru#reading-content). Известное выражение решения даёт независимую проверку работы solver.

<a id="reading-figure-1"></a>

![Один шаг solver](images/differential-equations-1.ru.svg)

Метод использует правило изменения, чтобы продвинуть приближённое состояние вперёд по времени.

<a id="reading-quote-1"></a>

> Как и у любого другого differential equation, неизвестными здесь являются одна или несколько functions, и уравнение включает их derivatives. Термин ordinary используется в отличие от partial differential equations (PDE), которые могут зависеть от нескольких independent variables, а также, реже, в отличие от stochastic differential equations (SDE), где моделируемый процесс случаен.

перевод [Как и у любого другого differential equation, неизвестными…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text).


<a id="reading-quote-3"></a>

> dy/dt = f(t,y)

перевод [dy/dt = f(t,y)…](https://github.com/sdwfrost/liblsoda#liblsoda).


<a id="reading-quote-4"></a>

> Решает задачу с начальным условием для системы ODE.

перевод [Решает…](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp).


## Шаг подстраивается под изменение

Adaptive solver оценивает ошибку одного шага и меняет его длину. Relative tolerance задаёт приемлемую ошибку относительно размера состояния; absolute tolerance сохраняет осмысленный порог возле нуля. Они ограничивают оценённую numerical error, а не ошибки исходной физической модели.

Запрошенные output times — моменты выдачи результата — не обязаны совпадать с внутренними шагами. Между двумя наблюдаемыми точками solver может выполнить несколько вычислений. Единицы тоже должны быть согласованы: скорость в секунду предполагает время в секундах.

<a id="reading-figure-2"></a>

![Крупные и мелкие шаги](images/differential-equations-2.ru.svg)

Плотность шагов может меняться вдоль траектории, когда меняются требования к точности.

<a id="reading-quote-2"></a>

> Ordinary differential equations возникают во многих областях математики, социальных и естественных наук. Математическое описание изменений использует differentials и derivatives. Различные differentials, derivatives и functions связываются уравнениями; получившееся differential equation описывает динамически меняющиеся явления, развитие и вариации.

перевод [Ordinary differential equations возникают во многих областях математики…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context).


## Когда маленькие шаги нужны для устойчивости

Stiffness возникает, когда некоторые методы вынуждены брать очень маленький шаг ради устойчивости даже на внешне плавном участке решения. Implicit method включает ещё неизвестное новое состояние в уравнение самого шага. Совместное решение такого уравнения требует работы, но может позволить больший устойчивый шаг.

Для проверки возьмём decay — затухание — по правилу y′ = −y при y(0) = 1. Его точный ответ exp(−t) известен. LSODA, solver с автоматическим выбором режима для разных задач, получает это правило и указанные tolerances.

<a id="reading-connection-music-synthesis"></a>

Колебание струны или затухание звука тоже можно описывать состоянием и его изменением. В [sound synthesis — создании звука вычислением](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru#reading-content) такая модель превращается в последовательность слышимых значений.

<a id="reading-figure-3"></a>

![Неизвестное состояние входит в своё уравнение](images/differential-equations-3.ru.svg)

В implicit step неизвестное новое состояние участвует в вычислении производной, а производная — в уравнении этого же шага. Стрелки показывают зависимости; замкнутую часть нужно решать совместно, а не один раз проходить как готовую последовательность.

<a id="reading-example-differential-equations-lmx-1"></a>

### Что известно до первого шага?

context и options обнулены. Начальное state=[1] задано при time=0; rtol=[10⁻⁹] и atol=[10⁻¹¹] задают относительный и абсолютный допуски.

```lmx
context\function := LsodaNative.decayDerivative()
context\neq := 1
context\state := 1
options\itask := 1
options\rtol := @rtol[0]
options\atol := @atol[0]
Standard\assert(math.ode\lsoda_prepare(@context @options))
```

Функция `decayDerivative` задаёт правило `y′ = −y`. При начальном `y = 1` наклон равен `−1`. Когда значение уменьшится до `0,5`, наклон станет `−0,5`. Так можно заранее предсказать, что убывание замедлится.

Пока выполнена только [подготовка](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#purpose-setup). Чтобы узнать значение в заданный момент времени, нужен следующий шаг — [интегрирование](../read.html?doc=html/operators/math-ode.ru.md&lang=ru#purpose-integration).

Полный пример: [more\_science\_exponential\_decay.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=ru#line-16).

<a id="reading-figure-4"></a>

![Задать rate и tolerance](images/differential-equations-4.ru.svg)

Callback задаёт y′=−y; подготовка solver ещё не продвигает time.

## Сравнить траекторию с известным ответом

В момент t = 2 решение exp(−2) примерно равно 0.135335. Начальное условие важно: без него y′ = −y описывает множество разных кривых. Изменив начальное значение, мы изменим и результат, даже если функция вычисления derivative останется прежней.

Более строгие tolerances позволяют проверить чувствительность численного ответа к настройкам. Если же само правило скачком меняется, такой discontinuity обычно отделяют границей вычисления и начинают следующий участок с явно заданного состояния.

<a id="reading-connection-optimization"></a>

Если параметры правила неизвестны, [optimization, подбор по численной оценке](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-content), может согласовать траекторию с наблюдениями. При этом различают ошибку модели и ошибку её численного решения.

<a id="reading-connection-feedback-control"></a>

В [feedback control, управлении по наблюдаемому результату](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru#reading-content), воздействие меняет правую часть уравнения. Следующее измерение показывает, как система действительно отреагировала.

<a id="reading-example-differential-equations-lmx-2"></a>

### Как вычислить состояние к моменту t = 2

Продолжим подготовленную задачу от y(0)=1 до момента t=2.

```lmx
Standard\assert(math.ode\lsoda(@context @state[0] @time 2) = 2)
Standard\assert(context\state = 2 && time = 2)
Standard\assert(math.fabs(state[0] - math.exp(-2.0)) < 2e-9)
math.ode\lsoda_free(@context)
```

Проверяются успешное завершение, достигнутое время и близость к exp(−2). Затем освобождается память solver.

Полный пример: [more\_science\_exponential\_decay.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=ru#line-23).

<a id="reading-figure-5"></a>

![Продвинуться до t = 2](images/differential-equations-5.ru.svg)

Numeric result сравнивается с exp(−2), затем resources освобождаются.

## Значение в момент и накопленный итог

У затухания можно спросить не только y(2), но и сколько всего накопится под всей кривой. Integral — сумма малых вкладов по времени — для exp(−t) от 0 до +∞ равен 1. Бесконечная длительность не означает бесконечного итога.

Это уже задача quadrature, численного вычисления integral по значениям функции. Одна и та же модель связывает две страницы: ODE восстанавливает траекторию из правила изменения, а integration складывает её вклад.

<a id="reading-connection-integration"></a>

После восстановления траектории можно перейти к [numerical integration, численному суммированию её вкладов](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-content). Значение y(2) и общая площадь под y(t) отвечают на разные вопросы.

<a id="reading-example-differential-equations-lmx-3"></a>

### Площадь под кривой затухания

Callback exponentialIntegrand вычисляет ту же exp(−t), но теперь нужны все её вклады от 0 до +∞.

```lmx
error :double
int: evaluations status
integral :double math.integrate\lmx_quadpack_dqagi(QuadpackNative.exponentialIntegrand() 0 1 1e-10 1e-10 @error @evaluations @status 0)
Standard\assert(status = 0 && evaluations > 0)
Standard\assert(math.fabs(integral - 1) < 1e-9 && error < 1e-9)
```

Полученная площадь сравнивается с 1. Это проверка другого вопроса к той же функции, а не повтор вычисления y(2).

Полный пример: [more\_science\_infinite\_decay\_integral.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.lm3&lang=ru#line-7).

<a id="reading-figure-6"></a>

![Площадь под тем же decay](images/differential-equations-6.ru.svg)

Finite total area 1 сосуществует с бесконечным временем затухания.

<a id="reading-navigation-bottom"></a>

<details>
<summary>К разделам занимательного чтения (7)</summary>

**index.ru.md**

- [Числа и вычислительные методы / Численные алгоритмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-algorithms)

**integration.ru.md**

- [Как numerical integration вычисляет накопленную величину по точкам](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-connection-differential-equations)

**optimization.ru.md**

- [Как optimization подбирает параметры и уменьшает ошибку](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-connection-differential-equations)

**astronomy.ru.md**

- [Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru#reading-connection-differential-equations)

**feedback-control.ru.md**

- [Как feedback и PID controller приближают систему к цели](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru#reading-connection-differential-equations)

**special-functions.ru.md**

- [Зачем нужны special functions и где они возникают](../read.html?doc=html/reading/special-functions.ru.md&lang=ru#reading-connection-differential-equations)

**music-synthesis.ru.md**

- [Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru#reading-connection-differential-equations)

</details>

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

<a id="reading-source-4"></a>

4. SciPy: initial-value integration — перевод [Решает…](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp).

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

SciPy community: [SciPy: initial-value integration](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
