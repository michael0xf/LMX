<details>
<summary>Связанные материалы (4)</summary>

- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [DevDocs: fabs (связанная операция C)](https://devdocs.io/c/numeric/math/fabs)
- [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)
- [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Функции и геометрия чисел](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-functions) · [Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-connection-special-functions) · [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-connection-special-functions) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-special-functions)

<a id="reading-content"></a>

# Зачем нужны special functions и где они возникают

Special functions — именованные математические зависимости, которые снова и снова возникают в похожих задачах. Вместо нового вывода для каждого колебания, распределения или процесса переноса можно узнать знакомую форму и воспользоваться её свойствами.

## Назвать повторяющуюся зависимость

Bessel functions описывают, например, колебания, зависящие от расстояния до оси или центра. Gamma function продолжает factorial — произведение целых от 1 до n — на более широкий набор аргументов. Error function связана с площадью под Gaussian curve, колоколообразной кривой распределения.

Названия объединяют результаты mathematical analysis — изучения функций и их изменения — с задачами физики и геометрии. Более отвлечённый functional analysis рассматривает сами функции как элементы пространств. Для прикладного вычисления важнее понять, какая зависимость описывает именно нашу задачу.

<a id="reading-figure-1"></a>

![Разные задачи — разные функции](images/special-functions-1.ru.svg)

Ветви обозначают отдельные семейства; выбор определяется задачей, а не сходством названий.

<a id="reading-quote-1"></a>

Что помогает узнать одну и ту же специальную функцию в формулах из разных областей математики?

> устоявшиеся благодаря их важности названия и обозначения

перевод [устоявшиеся благодаря их важности названия и обозначения…](https://en.wikipedia.org/w/index.php?title=Special_functions&oldid=1373742460#mw-content-text).

Например, запись B(2, 3) обозначает значение бета-функции. Его можно получить [интегрированием](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-content) выражения x(1 − x)² от 0 до 1. Получится 1/12.


## Одна функция, несколько способов вычисления

Differential equation связывает искомую функцию со скоростью её изменения; integral накапливает её значения по области. Из таких задач и возникают многие special functions. Готовая формула ещё не подсказывает лучший способ вычисления.

Recurrence связывает значения функции в соседних аргументах. Asymptotic approximation описывает главное поведение возле предела, например при большом аргументе. Библиотека выбирает подходящий метод для разных частей domain — области допустимых аргументов — сохраняя для пользователя одно имя функции.

<a id="reading-connection-elementary-functions"></a>

[Elementary functions — степени, exponential и trigonometric зависимости](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-content) служат исходными строительными блоками; special functions часто появляются при их интегрировании или решении уравнений.

<a id="reading-connection-differential-equations"></a>

У [ODE — уравнения состояния и скорости его изменения](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-content) иногда есть решение через special function. Тогда её известные значения позволяют проверить численную траекторию.

<a id="reading-figure-2"></a>

![Выбор численного метода](images/special-functions-2.ru.svg)

Разные области аргумента могут требовать разных способов вычисления одной функции.

<a id="reading-quote-2"></a>

Откуда берутся многие специальные функции?

> возникают как решения дифференциальных уравнений или интегралы от элементарных функций

перевод [возникают как решения дифференциальных уравнений или интегралы от…](https://en.wikipedia.org/w/index.php?title=Special_functions&oldid=1373742460#Tables_of_special_functions).

Верхний предел [интеграла](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-content) можно менять. Например, интеграл от exp(−t²) по t от 0 до x, умноженный на 2/√π, задаёт функцию ошибок erf(x). При x = 0 границы совпадают, поэтому erf(0) = 0.


<a id="reading-quote-4"></a>

> Γ(z+1) = zΓ(z).

перевод [Γ(z+1) = zΓ(z)…](https://dlmf.nist.gov/5.5.E1).


## Точность зависит от масштаба

Absolute error — величина отклонения от правильного ответа. Relative error сравнивает это отклонение с размером самого ответа; возле нуля такое отношение становится неудобным. Tolerance задаёт приемлемое отклонение для конкретной проверки.

Для gamma известны удобные значения: Γ(6) = 5! = 120 и Γ(1/2) = √π. Первое связано с целыми, второе показывает продолжение между ними. В следующем фрагменте double хранит их как floating-point значения с ограниченным количеством значащих цифр.

<a id="reading-figure-3"></a>

![Одна absolute error имеет разный относительный вес](images/special-functions-3.ru.svg)

Обе строки отличаются от верного значения на 0.01. Для значения 100 это 0.01%, а для 0.01 — уже 100%; близость к нулю меняет смысл relative error даже при одинаковой absolute error.

<a id="reading-example-special-functions-lmx-1"></a>

### Почему значение Γ(6) равно факториалу пяти?

Проверим gamma на целом и дробном аргументах; тип double позволяет сохранить приближённое значение √π.

```lmx
double:
    orders := math.gamma(6.0)
    half := math.gamma(0.5)
Standard\assert(orders = 120.0)
Standard\assert(math.fabs(half - math.sqrt(3.14159265358979323846)) < 1e-12)
```

При положительном целом аргументе `Γ(n) = (n − 1)!`. Отсюда `Γ(6) = 5 × 4 × 3 × 2 × 1 = 120`. Сдвиг на единицу легко упустить.

Для `Γ(1/2)` сравниваются два [приближённых числа](../read.html?doc=html/reading/floating-point.ru.md&lang=ru#reading-content). Условие `< 1e-12` требует, чтобы модуль разности с вычисленным значением `√π` был меньше одной триллионной.

Полный пример: [cephes-gamma-factorial.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-gamma-factorial.lm3&lang=ru#line-7).

<a id="reading-figure-4"></a>

![Gamma между integers](images/special-functions-4.ru.svg)

Γ(6) = 120 и Γ(1/2) = √π показывают две области одной функции.

## От вероятности к порогу

CDF, cumulative distribution function, сообщает вероятность получить значение не выше заданного threshold — порога. Quantile задаёт обратный вопрос: какой порог соответствует выбранной вероятности? У normal distribution, колоколообразного распределения, mean задаёт среднее, а standard deviation — характерный разброс.

Для mean 100 и standard deviation 15 порог 95% равен примерно 124.673. Это вывод выбранной модели. Обратный вызов CDF проверяет согласованность вычисления, а соответствие модели измерениям проверяют отдельно.

<a id="reading-connection-random-sampling"></a>

CDF и quantile связывают пороги с вероятностями. При [sampling — получении выборки](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-content) те же свойства distribution объясняют, какие исходы должны встречаться чаще.

<a id="reading-example-special-functions-lmx-2"></a>

### Как найти 95-й процентиль нормального распределения

Сначала ndtri находит quantile стандартного normal distribution с mean 0 и standard deviation 1. Затем результат переносится в шкалу 100 + 15z.

```lmx
double:
    z := math.ndtri(0.95)
    cutoff := 100.0 + 15.0 * z
Standard\assert(math.fabs(cutoff - 124.67280440427209) < 1e-10)
Standard\assert(math.fabs(math.ndtr(z) - 0.95) < 1e-12)
```

ndtr возвращает вероятность для найденного z. Обе проверки относятся к выбранной normal model.

Полный пример: [cephes-normal-quantile.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-quantile.lm3&lang=ru#line-7).

<a id="reading-figure-5"></a>

![Найти 95% threshold](images/special-functions-5.ru.svg)

Threshold ≈ 124.673 проверяется обратным вызовом normal CDF.

## Нули функции и большие значения

Zero функции — аргумент, в котором её значение равно нулю. Для Bessel function J₀ первый положительный zero находится около 2.4048255577. В колебательной модели такой node может обозначать положение, остающееся неподвижным. Пример проверяет и близость к нулю, и знаки по обе стороны.

На другом краю задачи значения могут быстро расти. Log-gamma вычисляет natural logarithm значения gamma, позволяя работать с его масштабом, когда сама величина уже не помещается в числовой формат. Natural logarithm использует основание e. Singularities — особые аргументы, где обычного конечного значения нет, — всё равно требуют отдельного внимания.

<a id="reading-quote-3"></a>

> Натуральный logarithm gamma function

перевод [Натуральный logarithm gamma function…](https://netlib.org/cephes/doubldoc.html#lgam).


<a id="reading-example-special-functions-lmx-3"></a>

### Первый нуль функции Бесселя J₀

J₀ описывает зависимость от радиального расстояния в ряде моделей колебаний; node хранит известное приближение к её первому положительному нулю.

```lmx
node :double 2.4048255576957728
Standard\assert(math.j0(0.0) = 1.0)
Standard\assert(math.fabs(math.j0(node)) < 1e-12)
Standard\assert(math.j0(2.0) > 0.0)
Standard\assert(math.j0(3.0) < 0.0)
```

Значение около node почти нулевое, при 2 положительное, при 3 отрицательное. Это связывает численную проверку с поведением кривой.

Полный пример: [cephes-bessel-radial-node.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-bessel-radial-node.lm3&lang=ru#line-7).

<a id="reading-figure-6"></a>

![Первый ноль Bessel function](images/special-functions-6.ru.svg)

Около 2.4048255577 значение меняет знак; tolerance проверяет выбранный node.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Функции и геометрия чисел](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-functions) · [Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-connection-special-functions) · [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-connection-special-functions) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-special-functions)

<details>
<summary>К разделам полной справки (182)</summary>

**base:cephes — справка по методам**

- [lmx\_cephes\_airy](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_4471672649e43562)
- [lmx\_cephes\_bdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_944098d887a1b712)
- [lmx\_cephes\_bdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_cade60fb8ada0294)
- [lmx\_cephes\_bdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_b89a6ce7ab3a785c)
- [lmx\_cephes\_beta](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_3d4cb6851988156f)
- [lmx\_cephes\_btdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_97ca91320d4524d0)
- [lmx\_cephes\_cabs](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_c97bb84f7b8a882e)
- [lmx\_cephes\_cadd](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_1891ff982e551417)
- [lmx\_cephes\_ccot](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_21d837b2e725e75e)
- [lmx\_cephes\_cdiv](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_849cbfc54ee1a1ad)
- [lmx\_cephes\_chbevl](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_66074631b0733a60)
- [lmx\_cephes\_chdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_4b624741c193ecc4)
- [lmx\_cephes\_chdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_7bd4717bd33137aa)
- [lmx\_cephes\_chdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_604d86165337f9ca)
- [lmx\_cephes\_cmov](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_b0d7f99d1ecf9620)
- [lmx\_cephes\_cmul](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_4a7215282768c204)
- [lmx\_cephes\_cneg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_38193f032414c977)
- [lmx\_cephes\_cosdg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_3b1a44b875dcf302)
- [lmx\_cephes\_cosm1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_800edf20ab65f556)
- [lmx\_cephes\_cot](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_20613088699937fa)
- [lmx\_cephes\_cotdg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_ac1e6f999e920703)
- [lmx\_cephes\_csub](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_476aee6ffab92ca6)
- [lmx\_cephes\_drand](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_abc34594e0e81356)
- [lmx\_cephes\_erf](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_24f08cafb8396540)
- [lmx\_cephes\_erfc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_2244a9b566f386bc)
- [lmx\_cephes\_exp10](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_97202826a3bde671)
- [lmx\_cephes\_expx2](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_0bbde0c5eb7d50c6)
- [lmx\_cephes\_fabs](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_2603c5b1ed9f2fc2)
- [lmx\_cephes\_fdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_c453e31f54c0feda)
- [lmx\_cephes\_fdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_996fbef5919c8956)
- [lmx\_cephes\_fdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_dcae7805832092b5)
- [lmx\_cephes\_gamma](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_6bf54a6c5d8fab87)
- [lmx\_cephes\_gdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_41ebe945bc9f9968)
- [lmx\_cephes\_gdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_566a23eb87d7595d)
- [lmx\_cephes\_hyp2f0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_c15fae9fbbe95bd2)
- [lmx\_cephes\_hyp2f1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_50287f84c7eb321c)
- [lmx\_cephes\_hyperg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_2ab82dd99bb7d232)
- [lmx\_cephes\_hypot](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_20a89ab2d387434d)
- [lmx\_cephes\_i0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_7b69cf027ab912fc)
- [lmx\_cephes\_i0e](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_59ef14d2fa826279)
- [lmx\_cephes\_i1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_b394033154b56874)
- [lmx\_cephes\_i1e](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_f40f329e00ddff66)
- [lmx\_cephes\_igam](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_ed9f71827176b4eb)
- [lmx\_cephes\_igamc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_ff5664c65ac90418)
- [lmx\_cephes\_igami](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_30214e8682b4a6d1)
- [lmx\_cephes\_incbet](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_be93f7badc87f7dd)
- [lmx\_cephes\_incbi](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_58112c544d8114ce)
- [lmx\_cephes\_isfinite](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_df723c3806466f09)
- [lmx\_cephes\_isnan](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_fb1d2f31c3d08586)
- [lmx\_cephes\_iv](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_4c2d3f6dc47dd96f)
- [lmx\_cephes\_j0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_616cc384f435c862)
- [lmx\_cephes\_j1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_fde57f70be327a65)
- [lmx\_cephes\_jn](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_017328047092df67)
- [lmx\_cephes\_jv](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_fbe34eb57b8fec77)
- [lmx\_cephes\_k0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_8a8f219dc59e0f23)
- [lmx\_cephes\_k0e](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_7783b2f99901ada6)
- [lmx\_cephes\_k1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_082329147ff27dab)
- [lmx\_cephes\_k1e](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_fe3606bfbf803200)
- [lmx\_cephes\_kn](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_1f8627eb51453e62)
- [lmx\_cephes\_kolmogi](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_8d0c572c6f8a0a5f)
- [lmx\_cephes\_kolmogorov](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_352d21b2df962a7b)
- [lmx\_cephes\_lbeta](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_c9fb036b4deff8fa)
- [lmx\_cephes\_lgam](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_80a79e8e9c782b07)
- [lmx\_cephes\_log1p](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_ac06760dd65e0edb)
- [lmx\_cephes\_mtherr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_2a187df77e099022)
- [lmx\_cephes\_nbdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_ea507ad91d925964)
- [lmx\_cephes\_nbdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_7807d590b7e6205e)
- [lmx\_cephes\_nbdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_b073c73baa3ee385)
- [lmx\_cephes\_ndtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_b6c2d7ef91645c69)
- [lmx\_cephes\_ndtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_f95e398fdfa64a9a)
- [lmx\_cephes\_onef2](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_3887f01ee3306290)
- [lmx\_cephes\_p1evl](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_a055bd6490b30c33)
- [lmx\_cephes\_pdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_16fdb4ea79d2f459)
- [lmx\_cephes\_pdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_091c70c14424b659)
- [lmx\_cephes\_pdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_a5ad1332305dd793)
- [lmx\_cephes\_polevl](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_36c7d9582c3b9667)
- [lmx\_cephes\_psi](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_9c1524978f2145f9)
- [lmx\_cephes\_radian](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_b34f901217b6203d)
- [lmx\_cephes\_signbit](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_48b8519ef3f82eda)
- [lmx\_cephes\_sindg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_e5fb67267e74e3fb)
- [lmx\_cephes\_smirnov](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_a81ee6f87fe5c0a3)
- [lmx\_cephes\_smirnovi](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_63f7fc0bed4fb38b)
- [lmx\_cephes\_stdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_bf6f05ddc57f5e64)
- [lmx\_cephes\_stdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_e26c6f443f5d18d0)
- [lmx\_cephes\_struve](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_e6aa6da07e327a33)
- [lmx\_cephes\_tandg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_7997c922227d0171)
- [lmx\_cephes\_threef0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_b682b2a0c3c3a97c)
- [lmx\_cephes\_y0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_85e7ada6e657044e)
- [lmx\_cephes\_y1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_978dd0d6fe5fa5f7)
- [lmx\_cephes\_yn](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_a8eb03180ce9191b)
- [lmx\_cephes\_yv](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.ru.md&lang=ru#method-capi_8c7bbe4f67ddc74f)

**Математические операторы**

- [lmx\_cephes\_struve](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_e6aa6da07e327a33)
- [lmx\_cephes\_isfinite](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_df723c3806466f09)
- [lmx\_cephes\_isnan](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_fb1d2f31c3d08586)
- [lmx\_cephes\_signbit](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_48b8519ef3f82eda)
- [lmx\_cephes\_fabs](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_2603c5b1ed9f2fc2)
- [lmx\_cephes\_incbet](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_be93f7badc87f7dd)
- [lmx\_cephes\_incbi](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_58112c544d8114ce)
- [lmx\_cephes\_cosdg](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_3b1a44b875dcf302)
- [lmx\_cephes\_cosm1](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_800edf20ab65f556)
- [lmx\_cephes\_cot](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_20613088699937fa)
- [lmx\_cephes\_cotdg](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_ac1e6f999e920703)
- [lmx\_cephes\_hypot](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_20a89ab2d387434d)
- [lmx\_cephes\_radian](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_b34f901217b6203d)
- [lmx\_cephes\_sindg](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_e5fb67267e74e3fb)
- [lmx\_cephes\_tandg](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_7997c922227d0171)
- [lmx\_cephes\_airy](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_4471672649e43562)
- [lmx\_cephes\_beta](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_3d4cb6851988156f)
- [lmx\_cephes\_erf](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_24f08cafb8396540)
- [lmx\_cephes\_erfc](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_2244a9b566f386bc)
- [lmx\_cephes\_exp10](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_97202826a3bde671)
- [lmx\_cephes\_expx2](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_0bbde0c5eb7d50c6)
- [lmx\_cephes\_gamma](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_6bf54a6c5d8fab87)
- [lmx\_cephes\_hyp2f0](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_c15fae9fbbe95bd2)
- [lmx\_cephes\_hyp2f1](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_50287f84c7eb321c)
- [lmx\_cephes\_hyperg](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_2ab82dd99bb7d232)
- [lmx\_cephes\_i0](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_7b69cf027ab912fc)
- [lmx\_cephes\_i0e](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_59ef14d2fa826279)
- [lmx\_cephes\_i1](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_b394033154b56874)
- [lmx\_cephes\_i1e](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_f40f329e00ddff66)
- [lmx\_cephes\_igam](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_ed9f71827176b4eb)
- [lmx\_cephes\_igamc](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_ff5664c65ac90418)
- [lmx\_cephes\_igami](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_30214e8682b4a6d1)
- [lmx\_cephes\_iv](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_4c2d3f6dc47dd96f)
- [lmx\_cephes\_j0](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_616cc384f435c862)
- [lmx\_cephes\_j1](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_fde57f70be327a65)
- [lmx\_cephes\_jn](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_017328047092df67)
- [lmx\_cephes\_jv](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_fbe34eb57b8fec77)
- [lmx\_cephes\_k0](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_8a8f219dc59e0f23)
- [lmx\_cephes\_k0e](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_7783b2f99901ada6)
- [lmx\_cephes\_k1](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_082329147ff27dab)
- [lmx\_cephes\_k1e](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_fe3606bfbf803200)
- [lmx\_cephes\_kn](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_1f8627eb51453e62)
- [lmx\_cephes\_lbeta](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_c9fb036b4deff8fa)
- [lmx\_cephes\_lgam](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_80a79e8e9c782b07)
- [lmx\_cephes\_log1p](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_ac06760dd65e0edb)
- [lmx\_cephes\_onef2](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_3887f01ee3306290)
- [lmx\_cephes\_psi](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_9c1524978f2145f9)
- [lmx\_cephes\_threef0](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_b682b2a0c3c3a97c)
- [lmx\_cephes\_y0](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_85e7ada6e657044e)
- [lmx\_cephes\_y1](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_978dd0d6fe5fa5f7)
- [lmx\_cephes\_yn](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_a8eb03180ce9191b)
- [lmx\_cephes\_yv](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_8c7bbe4f67ddc74f)
- [lmx\_cephes\_cabs](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_c97bb84f7b8a882e)
- [lmx\_cephes\_cadd](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_1891ff982e551417)
- [lmx\_cephes\_ccot](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_21d837b2e725e75e)
- [lmx\_cephes\_cdiv](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_849cbfc54ee1a1ad)
- [lmx\_cephes\_cmov](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_b0d7f99d1ecf9620)
- [lmx\_cephes\_cmul](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_4a7215282768c204)
- [lmx\_cephes\_cneg](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_38193f032414c977)
- [lmx\_cephes\_csub](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_476aee6ffab92ca6)
- [lmx\_cephes\_chbevl](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_66074631b0733a60)
- [lmx\_cephes\_p1evl](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_a055bd6490b30c33)
- [lmx\_cephes\_polevl](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_36c7d9582c3b9667)
- [lmx\_cephes\_bdtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_944098d887a1b712)
- [lmx\_cephes\_bdtrc](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_cade60fb8ada0294)
- [lmx\_cephes\_bdtri](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_b89a6ce7ab3a785c)
- [lmx\_cephes\_btdtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_97ca91320d4524d0)
- [lmx\_cephes\_chdtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_4b624741c193ecc4)
- [lmx\_cephes\_chdtrc](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_7bd4717bd33137aa)
- [lmx\_cephes\_chdtri](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_604d86165337f9ca)
- [lmx\_cephes\_drand](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_abc34594e0e81356)
- [lmx\_cephes\_fdtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_c453e31f54c0feda)
- [lmx\_cephes\_fdtrc](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_996fbef5919c8956)
- [lmx\_cephes\_fdtri](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_dcae7805832092b5)
- [lmx\_cephes\_gdtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_41ebe945bc9f9968)
- [lmx\_cephes\_gdtrc](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_566a23eb87d7595d)
- [lmx\_cephes\_kolmogi](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_8d0c572c6f8a0a5f)
- [lmx\_cephes\_kolmogorov](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_352d21b2df962a7b)
- [lmx\_cephes\_nbdtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_ea507ad91d925964)
- [lmx\_cephes\_nbdtrc](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_7807d590b7e6205e)
- [lmx\_cephes\_nbdtri](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_b073c73baa3ee385)
- [lmx\_cephes\_ndtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_b6c2d7ef91645c69)
- [lmx\_cephes\_ndtri](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_f95e398fdfa64a9a)
- [lmx\_cephes\_pdtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_16fdb4ea79d2f459)
- [lmx\_cephes\_pdtrc](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_091c70c14424b659)
- [lmx\_cephes\_pdtri](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_a5ad1332305dd793)
- [lmx\_cephes\_smirnov](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_a81ee6f87fe5c0a3)
- [lmx\_cephes\_smirnovi](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_63f7fc0bed4fb38b)
- [lmx\_cephes\_stdtr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_bf6f05ddc57f5e64)
- [lmx\_cephes\_stdtri](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_e26c6f443f5d18d0)
- [lmx\_cephes\_mtherr](../read.html?doc=html/operators/math.ru.md&lang=ru#reading-method-capi_2a187df77e099022)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Special functions — перевод [устоявшиеся благодаря их важности названия и обозначения…](https://en.wikipedia.org/w/index.php?title=Special_functions&oldid=1373742460#mw-content-text).

<a id="reading-source-2"></a>

2. Special functions — перевод [возникают как решения дифференциальных уравнений или интегралы от…](https://en.wikipedia.org/w/index.php?title=Special_functions&oldid=1373742460#Tables_of_special_functions).

<a id="reading-source-3"></a>

3. Cephes: lgam — перевод [Натуральный logarithm gamma function…](https://netlib.org/cephes/doubldoc.html#lgam).

<a id="reading-source-4"></a>

4. NIST DLMF: gamma recurrence — перевод [Γ(z+1) = zΓ(z)…](https://dlmf.nist.gov/5.5.E1).

<details>
<summary>Связанные материалы (4)</summary>

- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [DevDocs: fabs (связанная операция C)](https://devdocs.io/c/numeric/math/fabs)
- [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)
- [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8)

</details>


Wikipedia contributors: [Special functions — авторы и история изменений](https://en.wikipedia.org/wiki/Special_functions?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Stephen L. Moshier: [Cephes: lgam](https://netlib.org/cephes/doubldoc.html). [Условия источника](https://netlib.org/cephes/doubldoc.html#lgam).

NIST Digital Library of Mathematical Functions: [NIST DLMF: gamma recurrence](https://dlmf.nist.gov/5.5.E1).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
