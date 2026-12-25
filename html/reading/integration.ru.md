<details>
<summary>Связанные материалы (9)</summary>

- [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin)
- [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK)
- [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid)
- [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)
- [Исходники автора: sparse\_grid\_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)
- [Исходники автора: stroud\_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)
- [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Численные алгоритмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-algorithms) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-integration) · [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-connection-integration) · [Как control points задают форму spline](../read.html?doc=html/reading/splines.ru.md&lang=ru#reading-connection-integration) · [Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru#reading-connection-integration)

<a id="reading-content"></a>

# Как numerical integration вычисляет накопленную величину по точкам

Numerical integration приближённо складывает множество малых вкладов в одну величину. По скорости получают пройденный путь, по мощности — энергию, по плотности вероятности — вероятность. Площадь под кривой помогает увидеть, что именно накапливается.

## Из значений функции получается сумма

Definite integral — накопленное значение между заданными границами. Quadrature rule заменяет его взвешенной суммой: nodes задают точки вычисления функции, weights — вклад каждой точки. Прямоугольники на рисунке дают самый простой образ этой идеи.

Название quadrature пришло из геометрической задачи о равной площади. Сегодня в численных вычислениях им обычно называют правила такого суммирования; для нескольких переменных встречается и название cubature.

<a id="reading-connection-differential-equations"></a>

Родственная задача — восстановить состояние по его скорости изменения. Её задаёт [differential equation — уравнение между функцией и её производными](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-content); накопление малых изменений связывает её с integration.

<a id="reading-figure-1"></a>

![Сложить площади](images/integration-1.ru.svg)

Площади прямоугольников дают приближение интеграла на выбранном интервале.

<a id="reading-quote-1"></a>

[Численное интегрирование даёт приближённое значение](https://en.wikipedia.org/w/index.php?title=Numerical_integration&oldid=1388403696#mw-content-text) определённого интеграла по значениям функции в отдельных точках. Так по показаниям спидометра можно оценить пройденный путь.

Пусть скорость за две секунды равномерно растёт от 0 до 6 метров в секунду. Под графиком скорости получился треугольник с основанием 2 и высотой 6. Его площадь `2 × 6 / 2 = 6` даёт путь в метрах. С такого ответа удобно начинать проверку [численного интегрирования](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#purpose-quadrature) скорости вдоль [траектории](../read.html?doc=html/reading/splines.ru.md&lang=ru#reading-content).


<a id="reading-quote-2"></a>

[Изначально задача квадратуры состояла в](https://en.wikipedia.org/w/index.php?title=Numerical_integration&oldid=1388403696#mw-content-text) том, чтобы построить квадрат той же площади, что и заданная фигура. В численных расчётах квадратурой называют способ приближённого вычисления интеграла.

Площадь прямоугольника со сторонами 2 и 8 равна 16. У квадрата той же площади сторона равна 4. Периметры различны — 20 у прямоугольника и 16 у квадрата.


<a id="reading-quote-5"></a>

[Если известны лишь отдельные значения](https://numpy.org/doc/stable/reference/generated/numpy.trapezoid.html#:~:text=using%20the%20composite%20trapezoidal%20rule) функции, интеграл можно приближённо вычислить методом трапеций. На каждом промежутке этот метод берёт среднее арифметическое значений на концах.

В составной формуле соседние точки соединяют отрезками, получают по трапеции на каждом промежутке и складывают их площади. Начнём с одного промежутка.


<a id="reading-example-offset-integration"></a>

### Что даёт одна трапеция?

За четыре секунды скорость равномерно выросла с 2 до 6 метров в секунду. Вычислим площадь под графиком скорости.

```lmx
width :int 4
leftHeight :int 2
rightHeight :int 6
return: width * (leftHeight + rightHeight) / 2
```

Средняя скорость равна 4 метрам в секунду, пройдено 16 метров. При криволинейном графике соединение крайних точек отрезком даёт лишь оценку. Уточнить её помогают [промежуточные значения](../read.html?doc=html/reading/splines.ru.md&lang=ru#reading-content).

Полный пример: [reading\_offsets.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_offsets.lm2&lang=ru#line-47).

<a id="reading-figure-7"></a>

![Путь как площадь под графиком](images/integration-7.ru.svg)

Время отсчитывается вправо, скорость вверх. Нижний прямоугольник даёт 8 метров. Треугольник над ним добавляет ещё 8.

## Уточнять там, где меняется форма

Adaptive quadrature сравнивает приближения и делит трудные участки. Absolute tolerance задаёт допустимое отклонение самого числа, relative tolerance — долю от величины результата. Эти настройки направляют работу, а полученная error estimate оценивает оставшуюся ошибку.

Узкий пик между nodes может остаться незамеченным. Поэтому известные discontinuities — скачки функции — и singularities, точки с особым поведением вроде неограниченного роста, сообщают методу через разбиение или выбор подходящего правила. Оценка по просмотренным точкам не заменяет знания о функции.

<a id="reading-figure-2"></a>

![Больше внимания сложному участку](images/integration-2.ru.svg)

Adaptive refinement размещает дополнительные точки там, где текущая оценка требует уточнения.

## Что добавляет ещё одна координата

Tensor grid — полный набор сочетаний nodes по всем осям. Три позиции на одной оси дают 3 точки, на двух — 9, на трёх — 27. Sparse grid оставляет специально выбранную часть сочетаний; выигрыш зависит от гладкости и структуры функции.

Сначала проверим правило на одной оси. Gaussian quadrature выбирает nodes и weights так, чтобы точно интегрировать определённый класс polynomials — сумм степеней аргумента. Три nodes следующего примера достаточно для x⁴ на [0, 1]; вычисление в машине всё равно округляется.

<a id="reading-connection-random-sampling"></a>

Вместо полной сетки можно оценивать вклад функции по [sampling — выбранному набору точек](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-content). Случайная выборка и Sobol-покрытие используют разные свойства расположения этих точек.

<a id="reading-connection-scientific-arrays"></a>

Значения функции могут уже лежать в [scientific array, многомерном наборе измерений](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru#reading-content). Координаты и единицы осей тогда помогают выбрать weights и понять смысл полученного integral.

<a id="reading-figure-3"></a>

![Каждая ось умножает число точек полной сетки](images/integration-3.ru.svg)

При трёх положениях вдоль каждой оси полный набор содержит 3, 3 × 3 и 3 × 3 × 3 точек. Справа третья координата выбирает один из трёх слоёв; рост числа комбинаций объясняет цену многомерной quadrature.

<a id="reading-quote-4"></a>

[В формуле Гаусса заранее выбирают](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.fixed_quad.html#scipy.integrate.fixed_quad) число узлов. Значение функции в каждом узле умножают на его вес, затем складывают полученные произведения.


<a id="reading-example-integration-lmx-1"></a>

### Три узла для интегрирования x⁴

x содержит три nodes, w — соответствующие weights; накопители value и mass начинаются с нуля.

```lmx
math.integrate\lmx_sparse_gqu(3 @x[0] @w[0])
i :int 0
while: i < 3
    value := value + w[i] * x[i] * x[i] * x[i] * x[i]
    mass := mass + w[i]
    i := i + 1
standard.assert(math.fabs(mass - 1.0) < 1e-14)
standard.assert(math.fabs(value - 0.2) < 1e-14)
```

value приближает integral x⁴, а mass отдельно проверяет длину области. Здесь ожидаются 1/5 и 1.

Полный пример: [more\_science\_gaussian\_quadrature.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.lm3&lang=ru#line-11).

<a id="reading-figure-4"></a>

![Три nodes для x⁴](images/integration-4.ru.svg)

Весовая сумма даёт 1/5 на [0,1], а сумма weights — 1.

## Проверить не только ответ, но и область

Сумма weights показывает, что правило делает с постоянной функцией 1. На [0, 1] получается длина 1; на square [−1, 1]² — площадь 4. Такая проверка обнаруживает ошибку масштаба или границ ещё до сложного вычисления.

Во втором примере суммируется x² + y². Для выбранного квадрата известен ответ 8/3. Совместная проверка площади и integral полезнее одного совпавшего числа: она отдельно проверяет смысл области.

<a id="reading-connection-splines"></a>

У [spline — кривой из согласованных участков](../read.html?doc=html/reading/splines.ru.md&lang=ru#reading-content) накопленная длина связывает parameter с пройденным путём. Это ещё один пример того, как integral превращается в полезную физическую величину.

<a id="reading-example-integration-lmx-2"></a>

### Интеграл по квадрату

nodes содержит координаты четырёх двумерных точек, weights — их веса. integral и mass изначально равны нулю.

```lmx
standard.assert(math.integrate\lmx_stroud_cn_leg_03_1_size(2) = 4)
math.integrate\lmx_stroud_cn_leg_03_1(2 4 @nodes[0] @weights[0])
i :int 0
while: i < 4
    double:
        x := nodes[2 * i]
        y := nodes[2 * i + 1]
    integral := integral + weights[i] * (x * x + y * y)
    mass := mass + weights[i]
    i := i + 1
standard.assert(math.fabs(mass - 4) < 1e-12)
standard.assert(math.fabs(integral - 8.0 / 3.0) < 1e-12)
```

Проверки получают площадь 4 и integral 8/3. Координаты и веса должны относиться к одному и тому же правилу.

Полный пример: [more\_science\_square\_energy\_integral.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_energy_integral.lm3&lang=ru#line-12).

<a id="reading-figure-5"></a>

![Integral по square](images/integration-5.ru.svg)

Область имеет площадь 4. Quadrature из примера интегрирует по ней x²+y² и сравнивает результат с 8/3; positions внутренних nodes здесь не изображены.

## Бесконечная область может дать конечную сумму

Функция exp(−x) убывает всё медленнее, но её остаточный вклад становится всё меньше: integral от 0 до +∞ равен 1. Для таких границ нужен метод, рассчитанный на бесконечный interval. QUADPACK — семейство numerical integration routines — включает такие методы.

Callback — функция, которую библиотека вызывает для нужных ей аргументов, — сообщает значения exp(−x). В ответе проверяют status, причину завершения, количество вычислений и error estimate, а затем сравнивают число с известным результатом.

<a id="reading-quote-3"></a>

[У определённого интеграла один из](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html#:~:text=Compute%20a%20definite%20integral.) пределов может быть бесконечным. Например, если отодвигать правую границу всё дальше, площадь под убывающей кривой может стремиться к конечному числу.


<a id="reading-example-integration-lmx-3"></a>

### Конечный интеграл на бесконечном промежутке

Callback exponentialIntegrand возвращает exp(−x); границы задают область от 0 до +∞.

```lmx
error :double
int: evaluations status
integral :double math.integrate\lmx_quadpack_dqagi(base_cquadpack.exponentialIntegrand() 0 1 1e-10 1e-10 @error @evaluations @status 0)
standard.assert(status = 0 && evaluations > 0)
standard.assert(math.fabs(integral - 1) < 1e-9 && error < 1e-9)
```

Конечный ответ 1 согласуется с известной площадью под кривой; status и error estimate проверены отдельно.

Полный пример: [more\_science\_infinite\_decay\_integral.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.lm3&lang=ru#line-7).

<a id="reading-figure-6"></a>

![Бесконечный interval, конечный integral](images/integration-6.ru.svg)

Integral на [0,+∞) равен 1; отдельно проверяются status и error estimate.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Численные алгоритмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-algorithms) · [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru#reading-connection-integration) · [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-connection-integration) · [Как control points задают форму spline](../read.html?doc=html/reading/splines.ru.md&lang=ru#reading-connection-integration) · [Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru#reading-connection-integration)

<details>
<summary>К разделам полной справки (734)</summary>

**base:cquadpack — справка по методам**

- [c99\_quad\_dqagi](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_7b935e9c40a7af12)
- [c99\_quad\_dqags](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_38c8a21c4af2c115)
- [c99\_quad\_dqk21](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_54d41e5bca757aee)
- [c99\_quad\_qmc\_sobol](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_bfe184924f58ef50)
- [lmx\_quadpack\_G\_K15](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_503910d32201e417)
- [lmx\_quadpack\_G\_K15I](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_4ad1d122c9cf0e29)
- [lmx\_quadpack\_G\_K15W](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_e8c5411c6cf317f1)
- [lmx\_quadpack\_G\_K21](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_2e6d36976c9173b7)
- [lmx\_quadpack\_G\_K31](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_eec263c026e1be57)
- [lmx\_quadpack\_G\_K41](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_64922beb7488b62e)
- [lmx\_quadpack\_G\_K51](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_dba2592ecfa43e3e)
- [lmx\_quadpack\_G\_K61](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_eb980b36bb702032)
- [lmx\_quadpack\_dqag](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_a382b3fa4037ba3e)
- [lmx\_quadpack\_dqage](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_219e355f12062827)
- [lmx\_quadpack\_dqagi](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_9389898cca6fcde1)
- [lmx\_quadpack\_dqagp](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_72153020ea6b03ef)
- [lmx\_quadpack\_dqags](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_81215fa712490452)
- [lmx\_quadpack\_dqawc](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_440b608fb8f9d7e0)
- [lmx\_quadpack\_dqawce](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_0f4ff5e7194ca835)
- [lmx\_quadpack\_dqawf](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_1fbd99f93a607102)
- [lmx\_quadpack\_dqawfe](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_aafa8fef1ef45378)
- [lmx\_quadpack\_dqawo](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_e6e672d3c4396ba9)
- [lmx\_quadpack\_dqaws](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_a4952e18580db977)
- [lmx\_quadpack\_dqawse](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_b02dabc0d587e44b)
- [lmx\_quadpack\_dqc25c](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_cd789348e974e9da)
- [lmx\_quadpack\_dqc25o](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_7aa5e37a0eea92f0)
- [lmx\_quadpack\_dqc25s](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_ac5d8c554e2f2dc9)
- [lmx\_quadpack\_dqcheb](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_cc67f6ee532b4a27)
- [lmx\_quadpack\_dqext](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_77bfb95c3e90f9c8)
- [lmx\_quadpack\_dqfour](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_09e8995e5e6c6360)
- [lmx\_quadpack\_dqmomo](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_02c064fd694cb0a5)
- [lmx\_quadpack\_dqng](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_aae7fd6985114d60)
- [lmx\_quadpack\_dqsort](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_60c93f9fa0e1d57b)
- [lmx\_quadpack\_dqwgtc](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_1ac1cfcc2ebda39f)
- [lmx\_quadpack\_dqwgto](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_fd00fcd6e99cabca)
- [lmx\_quadpack\_dqwgts](../read.html?doc=docs/core_catalog/bindings/help/base_cquadpack.ru.md&lang=ru#method-capi_33fa07ad58d3ad1a)

**base:sparse\_grid\_hw — справка по методам**

- [lmx\_sparse\_cc](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_fa156a7169e8f8e5)
- [lmx\_sparse\_cce\_order](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_3f328afa80aba66f)
- [lmx\_sparse\_ccl\_order](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_0bb0caf1568caef1)
- [lmx\_sparse\_ccs\_order](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_a03526b6db4d8f63)
- [lmx\_sparse\_fn\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_d9a08dbbd164a0cd)
- [lmx\_sparse\_fn\_value](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_243072d639cc1dc5)
- [lmx\_sparse\_fu\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_f5494d257c69f42e)
- [lmx\_sparse\_fu\_value](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_f034acd3ce33d027)
- [lmx\_sparse\_get\_seq](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_825e28996303e99b)
- [lmx\_sparse\_gqn](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_054f664d7cc7334b)
- [lmx\_sparse\_gqn2\_order](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_ae2124eb7d074bc9)
- [lmx\_sparse\_gqn\_order](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_f71b55cd3e6f56bf)
- [lmx\_sparse\_gqu](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_71a0683b022c6735)
- [lmx\_sparse\_gqu\_order](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_bdbbee1ccb7cb112)
- [lmx\_sparse\_i4\_choose](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_32d2ef686613e5ab)
- [lmx\_sparse\_i4\_factorial2](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_6a4ebd4d5476d844)
- [lmx\_sparse\_i4\_max](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_f1098ad99975f5bd)
- [lmx\_sparse\_i4\_min](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_35f0ec3f3cabee4a)
- [lmx\_sparse\_i4\_mop](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_af88064caed3e68e)
- [lmx\_sparse\_i4\_power](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_f2d8ab7c06fde24b)
- [lmx\_sparse\_i4mat\_print](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_b748b42163c8afa5)
- [lmx\_sparse\_i4mat\_print\_some](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_b34539324294eec9)
- [lmx\_sparse\_i4vec\_cum0\_new](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_1d0abb9cdf9922b3)
- [lmx\_sparse\_i4vec\_print](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_23a5d0bfa4e94e7d)
- [lmx\_sparse\_i4vec\_product](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_c206b04bde242206)
- [lmx\_sparse\_i4vec\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_dc74f509b3ff66a9)
- [lmx\_sparse\_i4vec\_transpose\_print](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_39df382874b79cad)
- [lmx\_sparse\_kpn](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_a1aab498d4e8cea6)
- [lmx\_sparse\_kpn\_order](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_f756b6934fee4c63)
- [lmx\_sparse\_kpu](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_de3c2cb2f132d4a4)
- [lmx\_sparse\_kpu\_order](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_36c3d264245cd136)
- [lmx\_sparse\_num\_seq](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_131b799265049547)
- [lmx\_sparse\_nwspgr](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_8ef60fba332a9c76)
- [lmx\_sparse\_nwspgr\_size](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_40334215c1498655)
- [lmx\_sparse\_quad\_rule\_print](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_4d71ee1acfcfe636)
- [lmx\_sparse\_r8\_uniform\_01](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_dfc10c309502fbe4)
- [lmx\_sparse\_r8cvv\_offset](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_dded2b400a27c4fb)
- [lmx\_sparse\_r8cvv\_print](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_b7e47b9e7be4a1b6)
- [lmx\_sparse\_r8cvv\_rget\_new](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_8d6e703a8830ddf7)
- [lmx\_sparse\_r8cvv\_rset](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_87e59a5c74bba415)
- [lmx\_sparse\_r8mat\_normal\_01\_new](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_d69cc6c96f475a19)
- [lmx\_sparse\_r8mat\_transpose\_print](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_4a168f806e29c712)
- [lmx\_sparse\_r8mat\_transpose\_print\_some](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_26cf9f010176a88f)
- [lmx\_sparse\_r8mat\_uniform\_01\_new](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_79507666fe5f37b4)
- [lmx\_sparse\_r8vec\_copy](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_2d856230c5e48b71)
- [lmx\_sparse\_r8vec\_direct\_product](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_70a197e5934a0973)
- [lmx\_sparse\_r8vec\_direct\_product2](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_c51bfc183c00966c)
- [lmx\_sparse\_r8vec\_dot\_product](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_9ac12f74d9bc8647)
- [lmx\_sparse\_r8vec\_normal\_01\_new](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_df9e8b5ad8dfe5d4)
- [lmx\_sparse\_r8vec\_print](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_59e36911b4825f45)
- [lmx\_sparse\_r8vec\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_1e1fc2a0f21cba3a)
- [lmx\_sparse\_r8vec\_transpose\_print](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_c275a9d34f8ccf4a)
- [lmx\_sparse\_r8vec\_uniform\_01\_new](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_b451e74d53563739)
- [lmx\_sparse\_rule\_adjust](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_b9402640310133f9)
- [lmx\_sparse\_rule\_sort](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_f9361a2476db9801)
- [lmx\_sparse\_sort\_heap\_external](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_2e76b0db8c0f4d12)
- [lmx\_sparse\_symmetric\_sparse\_size](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_aef59598771a4dfc)
- [lmx\_sparse\_tensor\_product](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_2e10068388e92b71)
- [lmx\_sparse\_tensor\_product\_cell](../read.html?doc=docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md&lang=ru#method-capi_05de92f1b3ab9f8d)

**base:stroud\_rule — справка по методам**

- [lmx\_stroud\_ball\_f1\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_dd7e63da60204428)
- [lmx\_stroud\_ball\_f3\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_98a0cbc63989ff6b)
- [lmx\_stroud\_ball\_monomial\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0d3dd27267a1c095)
- [lmx\_stroud\_ball\_unit\_07\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fa293bef8e8da13c)
- [lmx\_stroud\_ball\_unit\_14\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_3b973aabd259539f)
- [lmx\_stroud\_ball\_unit\_15\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9504484a69cb4842)
- [lmx\_stroud\_ball\_unit\_f1\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_ecd70706460ff447)
- [lmx\_stroud\_ball\_unit\_f3\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a6fb7da4f2653517)
- [lmx\_stroud\_ball\_unit\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_2b4c9c5c84be171a)
- [lmx\_stroud\_ball\_unit\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_50f15f82b50d24fb)
- [lmx\_stroud\_ball\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_cf2e9df10c3e64ab)
- [lmx\_stroud\_ball\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_72f369207abfc050)
- [lmx\_stroud\_c1\_geg\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d30265383ff5ca27)
- [lmx\_stroud\_c1\_jac\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1bdab8dbd676df1f)
- [lmx\_stroud\_c1\_leg\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_cf09a54c2f25b567)
- [lmx\_stroud\_circle\_annulus](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_2d12d70a31307ab8)
- [lmx\_stroud\_circle\_annulus\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c2f66fb8690d7d00)
- [lmx\_stroud\_circle\_annulus\_sector](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f97c252d46251905)
- [lmx\_stroud\_circle\_annulus\_sector\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_38cf4392d684cba6)
- [lmx\_stroud\_circle\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a3dc068ea23ecc18)
- [lmx\_stroud\_circle\_cap\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_44d81b678a05c09b)
- [lmx\_stroud\_circle\_cum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_22716804c9d869b6)
- [lmx\_stroud\_circle\_rt\_set](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f2a82be6f69e6472)
- [lmx\_stroud\_circle\_rt\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_2f7d3d83a39965f4)
- [lmx\_stroud\_circle\_rt\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fe4463ccaba2852f)
- [lmx\_stroud\_circle\_sector](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_23aced4951d3a3e5)
- [lmx\_stroud\_circle\_sector\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_dc2bf4584b255c2b)
- [lmx\_stroud\_circle\_triangle\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c5434ef19de85a68)
- [lmx\_stroud\_circle\_xy\_set](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_609bf4e9a98107e9)
- [lmx\_stroud\_circle\_xy\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b2cf54c765dbd05c)
- [lmx\_stroud\_circle\_xy\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1b6cf91ad3eba4fc)
- [lmx\_stroud\_cn\_geg\_00\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_e69f21b031d76d1d)
- [lmx\_stroud\_cn\_geg\_00\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_14b5bd5cc7148e3e)
- [lmx\_stroud\_cn\_geg\_01\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_792c48473feaf000)
- [lmx\_stroud\_cn\_geg\_01\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f26c435625cf9050)
- [lmx\_stroud\_cn\_geg\_02\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_71c7da98339021d0)
- [lmx\_stroud\_cn\_geg\_02\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6098b458c3e91061)
- [lmx\_stroud\_cn\_geg\_03\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f96b3e082d5727d6)
- [lmx\_stroud\_cn\_geg\_03\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_61c8765f2641491f)
- [lmx\_stroud\_cn\_geg\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_ea9c2af2fcfcb492)
- [lmx\_stroud\_cn\_jac\_00\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f3b9239df41014be)
- [lmx\_stroud\_cn\_jac\_00\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_058f59116bd7ae10)
- [lmx\_stroud\_cn\_jac\_01\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a1e6f8e1b55e5e1c)
- [lmx\_stroud\_cn\_jac\_01\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0440c5b309b2d4ef)
- [lmx\_stroud\_cn\_jac\_02\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_e68e2b611bd16758)
- [lmx\_stroud\_cn\_jac\_02\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_89f2f4dee6a03815)
- [lmx\_stroud\_cn\_jac\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_49f70a3a7bfc106c)
- [lmx\_stroud\_cn\_leg\_01\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b776effc8a3c2eeb)
- [lmx\_stroud\_cn\_leg\_01\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6bb91a01010280b8)
- [lmx\_stroud\_cn\_leg\_02\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_cbe61848e0d74b3f)
- [lmx\_stroud\_cn\_leg\_02\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d4362c8c29e61711)
- [lmx\_stroud\_cn\_leg\_03\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0d2b38adde2fa606)
- [lmx\_stroud\_cn\_leg\_03\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9ab55009c97ace03)
- [lmx\_stroud\_cn\_leg\_03\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1cad0adb909f1205)
- [lmx\_stroud\_cn\_leg\_03\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f91b7a26995db3a1)
- [lmx\_stroud\_cn\_leg\_05\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b9557d07e5b3d1a1)
- [lmx\_stroud\_cn\_leg\_05\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_773ea8b4868cba1b)
- [lmx\_stroud\_cn\_leg\_05\_2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9ef9a454ae21c815)
- [lmx\_stroud\_cn\_leg\_05\_2\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_4ba8b64fe66829fa)
- [lmx\_stroud\_cn\_leg\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_47f8576b21f5750a)
- [lmx\_stroud\_cone\_unit\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fb8d50ab928dedf6)
- [lmx\_stroud\_cone\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_572cf84ee3cf5792)
- [lmx\_stroud\_cube\_shell\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_db7fddc183a5a1aa)
- [lmx\_stroud\_cube\_shell\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_3ad2d3904aa03331)
- [lmx\_stroud\_cube\_unit\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c8c34e0e241c1059)
- [lmx\_stroud\_cube\_unit\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_908f661e789c0d11)
- [lmx\_stroud\_cube\_unit\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a050f42cffbcd016)
- [lmx\_stroud\_ellipse\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b6d5faaaa754c9b1)
- [lmx\_stroud\_ellipse\_circumference\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1d7a5a3499cf6da3)
- [lmx\_stroud\_ellipse\_eccentricity\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_98e3616312addd46)
- [lmx\_stroud\_ellipsoid\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0f2da83b17aa628c)
- [lmx\_stroud\_en\_r2\_01\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_17888aa5a879320f)
- [lmx\_stroud\_en\_r2\_01\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_69e6e1d6ee7836de)
- [lmx\_stroud\_en\_r2\_02\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c567f3e65d243d98)
- [lmx\_stroud\_en\_r2\_02\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_66643105b2f99693)
- [lmx\_stroud\_en\_r2\_03\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_98a32c2f5121d91a)
- [lmx\_stroud\_en\_r2\_03\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c64c3f7c9569ad5d)
- [lmx\_stroud\_en\_r2\_03\_2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_52647cba0eabab94)
- [lmx\_stroud\_en\_r2\_03\_2\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_3624c52ef1c6345f)
- [lmx\_stroud\_en\_r2\_03\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f6f5e2bc311479f6)
- [lmx\_stroud\_en\_r2\_03\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_63f3037f3b547b7c)
- [lmx\_stroud\_en\_r2\_05\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_8ccec4fb63a43774)
- [lmx\_stroud\_en\_r2\_05\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_638308d5b8f5843a)
- [lmx\_stroud\_en\_r2\_05\_2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_148bc8672ed345c8)
- [lmx\_stroud\_en\_r2\_05\_2\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_8c8d0718769b0286)
- [lmx\_stroud\_en\_r2\_05\_3](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_24535b1adbda406e)
- [lmx\_stroud\_en\_r2\_05\_3\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_7af75b64601b26aa)
- [lmx\_stroud\_en\_r2\_05\_4](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_8afeefe2beb54ab2)
- [lmx\_stroud\_en\_r2\_05\_4\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9c9b47f9bce50b38)
- [lmx\_stroud\_en\_r2\_05\_5](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6d92c734d6d36a58)
- [lmx\_stroud\_en\_r2\_05\_5\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_711539856ebe7055)
- [lmx\_stroud\_en\_r2\_05\_6](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_4771dc46dacec44a)
- [lmx\_stroud\_en\_r2\_05\_6\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_5e6799fe509d509b)
- [lmx\_stroud\_en\_r2\_07\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_906238075cd2e91c)
- [lmx\_stroud\_en\_r2\_07\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f44cedbb0e53b6aa)
- [lmx\_stroud\_en\_r2\_07\_2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_cc261d05297fb562)
- [lmx\_stroud\_en\_r2\_07\_2\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_8ce2d02c52774653)
- [lmx\_stroud\_en\_r2\_07\_3](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c3ed75496d716a88)
- [lmx\_stroud\_en\_r2\_07\_3\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_4a28ab7452a942d8)
- [lmx\_stroud\_en\_r2\_09\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_81b97906a7509ec2)
- [lmx\_stroud\_en\_r2\_09\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_7af94166149cd83d)
- [lmx\_stroud\_en\_r2\_11\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c6701baf8424a524)
- [lmx\_stroud\_en\_r2\_11\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_47247b31203b552f)
- [lmx\_stroud\_en\_r2\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a23250b88bb97457)
- [lmx\_stroud\_ep1\_glg\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_832770604fa2bd8d)
- [lmx\_stroud\_ep1\_lag\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_46d810aa43eb3a4b)
- [lmx\_stroud\_epn\_glg\_00\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d687654142b67731)
- [lmx\_stroud\_epn\_glg\_00\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_04676ed7c50d81b5)
- [lmx\_stroud\_epn\_glg\_01\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c2c387d25b1e8a37)
- [lmx\_stroud\_epn\_glg\_01\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d491621c48e71016)
- [lmx\_stroud\_epn\_glg\_02\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9ac5c1040a023ff1)
- [lmx\_stroud\_epn\_glg\_02\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6179eacb9bf67af0)
- [lmx\_stroud\_epn\_glg\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_4833be718d34293e)
- [lmx\_stroud\_epn\_lag\_00\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_50fda1e14f50a70f)
- [lmx\_stroud\_epn\_lag\_00\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0ae0895581218962)
- [lmx\_stroud\_epn\_lag\_01\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c09ff87ac4bdb54f)
- [lmx\_stroud\_epn\_lag\_01\_1\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9e7c38d44f7e35a8)
- [lmx\_stroud\_epn\_lag\_02\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6fe157419b928b12)
- [lmx\_stroud\_epn\_lag\_02\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_78bc9c4a16e01b94)
- [lmx\_stroud\_epn\_lag\_monomial\_integral](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_dd81d3b068254bfe)
- [lmx\_stroud\_gw\_02\_xiu](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0e8382774b43c3a0)
- [lmx\_stroud\_gw\_02\_xiu\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f4de8928e99cfac6)
- [lmx\_stroud\_hexagon\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c76c47c23ddadf36)
- [lmx\_stroud\_hexagon\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1a913caf6954ba3d)
- [lmx\_stroud\_hexagon\_unit\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_cff0bee98231bf5e)
- [lmx\_stroud\_hexagon\_unit\_set](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_91a9f7639092519d)
- [lmx\_stroud\_hexagon\_unit\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_efe95e54e83b627b)
- [lmx\_stroud\_i4\_factorial](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_55c7d37256505edc)
- [lmx\_stroud\_i4\_factorial2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_686766daeca40dcd)
- [lmx\_stroud\_i4\_max](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_ec4b8edab8b710f0)
- [lmx\_stroud\_i4\_min](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6da25bda5604ac78)
- [lmx\_stroud\_i4\_power](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_79b18c5f020905a4)
- [lmx\_stroud\_i4vec\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_70de51bb5a33c4ea)
- [lmx\_stroud\_i4vec\_zero](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_dbf365fb3b64ed62)
- [lmx\_stroud\_ksub\_next2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_98eb53ce6a889d55)
- [lmx\_stroud\_legendre\_set](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_437361ec9b788f1a)
- [lmx\_stroud\_legendre\_set\_x1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_3b68b120f764242d)
- [lmx\_stroud\_legendre\_set\_x2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6e9bb3a75ea5d683)
- [lmx\_stroud\_lens\_half\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_688a31987eff7ef5)
- [lmx\_stroud\_lens\_half\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_135a24308bbb4716)
- [lmx\_stroud\_lens\_half\_h\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_354fd849422721c6)
- [lmx\_stroud\_lens\_half\_w\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_176d780814271bbe)
- [lmx\_stroud\_monomial\_value](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9a3a7e6df36aa051)
- [lmx\_stroud\_octahedron\_unit\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_2fac9c4d461dade6)
- [lmx\_stroud\_octahedron\_unit\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_8c758c9e35d8c67a)
- [lmx\_stroud\_parallelipiped\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_3dffc84cf54a6eda)
- [lmx\_stroud\_parallelipiped\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_e1fc1a8b15d4f862)
- [lmx\_stroud\_polygon\_1\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_231bbb7d10dc87a6)
- [lmx\_stroud\_polygon\_x\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_41634e90b2cc5f99)
- [lmx\_stroud\_polygon\_xx\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a86e0cfa2f39a577)
- [lmx\_stroud\_polygon\_xy\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1b8c9cb3a4110e5c)
- [lmx\_stroud\_polygon\_y\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_28164b187a8b5a70)
- [lmx\_stroud\_polygon\_yy\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_560f1d80c8ae6ecc)
- [lmx\_stroud\_pyramid\_unit\_monomial\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_2862f92b6a919883)
- [lmx\_stroud\_pyramid\_unit\_o01\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b754b34389ee17f3)
- [lmx\_stroud\_pyramid\_unit\_o05\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_64711bbda706d308)
- [lmx\_stroud\_pyramid\_unit\_o06\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_daec2873563bffa7)
- [lmx\_stroud\_pyramid\_unit\_o08\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_23726ee6f65dcb20)
- [lmx\_stroud\_pyramid\_unit\_o08b\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_311c62b98ae4404f)
- [lmx\_stroud\_pyramid\_unit\_o09\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_df9f4d7e26f96214)
- [lmx\_stroud\_pyramid\_unit\_o13\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_74de34f117fb6478)
- [lmx\_stroud\_pyramid\_unit\_o18\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_66bd758422c2ceaf)
- [lmx\_stroud\_pyramid\_unit\_o27\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0a9fb039e4efcc89)
- [lmx\_stroud\_pyramid\_unit\_o48\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_846ce70db78c96ee)
- [lmx\_stroud\_pyramid\_unit\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_825a9f718ccc554b)
- [lmx\_stroud\_pyramid\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_2ddb6f4bcca9dbfc)
- [lmx\_stroud\_qmdpt](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_91fbaec1439513f6)
- [lmx\_stroud\_qmult\_1d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0d077bca53284fc9)
- [lmx\_stroud\_qmult\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_eb2606fb3163c367)
- [lmx\_stroud\_qmult\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b156f6c65a98dbd2)
- [lmx\_stroud\_r8\_asin](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_06d730f60840ade4)
- [lmx\_stroud\_r8\_choose](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_dafb17e3da67d36c)
- [lmx\_stroud\_r8\_factorial](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_878fdb997abdcda7)
- [lmx\_stroud\_r8\_hyper\_2f1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_df817a91b497b93a)
- [lmx\_stroud\_r8\_mop](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a8f58ed01db375c3)
- [lmx\_stroud\_r8\_psi](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_594e080715f4c13e)
- [lmx\_stroud\_r8\_swap](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fe1904e4d45e6e4a)
- [lmx\_stroud\_r8\_swap3](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b372d6b809fb2caf)
- [lmx\_stroud\_r8\_uniform\_01](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_113be0e0bd81cd96)
- [lmx\_stroud\_r8ge\_det](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_78311f7283ee1eaa)
- [lmx\_stroud\_r8ge\_fa](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_3654498da42fab71)
- [lmx\_stroud\_r8vec\_dot\_product](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_291939d55f6b2d0d)
- [lmx\_stroud\_r8vec\_even\_select](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a83af54682d689ff)
- [lmx\_stroud\_r8vec\_mirror\_next](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_7385b5e6bc48357d)
- [lmx\_stroud\_r8vec\_print](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_03e5a330d4dbcb28)
- [lmx\_stroud\_r8vec\_zero](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fe3874572f45b73b)
- [lmx\_stroud\_rectangle\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_cc8e623267a53e7a)
- [lmx\_stroud\_rectangle\_sub\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_7886309de41437ad)
- [lmx\_stroud\_rule\_adjust](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6b1e9ebcdcbfdfc7)
- [lmx\_stroud\_s\_len\_trim](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_2db24fdd5bc2ff0a)
- [lmx\_stroud\_simplex\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_638bc8fd28783e1b)
- [lmx\_stroud\_simplex\_unit\_01\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9bcf273291216dd1)
- [lmx\_stroud\_simplex\_unit\_03\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_7c167de3555ea3ab)
- [lmx\_stroud\_simplex\_unit\_05\_2\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_50f44660c03a5bbe)
- [lmx\_stroud\_simplex\_unit\_05\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_087efc5f0be7edfa)
- [lmx\_stroud\_simplex\_unit\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1cade9a6934b73dd)
- [lmx\_stroud\_simplex\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d86937e6bd9efc46)
- [lmx\_stroud\_sin\_power\_int](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f741d67df8d64840)
- [lmx\_stroud\_sphere\_05\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_f6d68dd0260c559b)
- [lmx\_stroud\_sphere\_07\_1\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6258ae52432076ba)
- [lmx\_stroud\_sphere\_area\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_20f9091bcc02157d)
- [lmx\_stroud\_sphere\_area\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_56ce6b37a0fcb9ac)
- [lmx\_stroud\_sphere\_cap\_area\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_dfd9ab89bdd8c37e)
- [lmx\_stroud\_sphere\_cap\_area\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_cdba077df56ae8f6)
- [lmx\_stroud\_sphere\_cap\_area\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0bcae6515d3cd37d)
- [lmx\_stroud\_sphere\_cap\_volume\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d64fe6462b34a6a8)
- [lmx\_stroud\_sphere\_cap\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_e0310a682ecdf295)
- [lmx\_stroud\_sphere\_cap\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_46e051d0c7410440)
- [lmx\_stroud\_sphere\_k](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fe859a2408942225)
- [lmx\_stroud\_sphere\_monomial\_int\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_92a76218d04791e6)
- [lmx\_stroud\_sphere\_shell\_03\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fcda054ab246c9c9)
- [lmx\_stroud\_sphere\_shell\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_3ca30e418d302981)
- [lmx\_stroud\_sphere\_unit\_03\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c50d53e96bf97df7)
- [lmx\_stroud\_sphere\_unit\_04\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c7c6da63ea9848c9)
- [lmx\_stroud\_sphere\_unit\_05\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1423c40ad1d67950)
- [lmx\_stroud\_sphere\_unit\_07\_1\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_a6ca06bb237fd880)
- [lmx\_stroud\_sphere\_unit\_07\_2\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_575bbaa38ca64ab5)
- [lmx\_stroud\_sphere\_unit\_07\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_3dac4e9fdca2523f)
- [lmx\_stroud\_sphere\_unit\_11\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0c8ec1c4811ba231)
- [lmx\_stroud\_sphere\_unit\_11\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_7f99ba9f88c2a9e6)
- [lmx\_stroud\_sphere\_unit\_14\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_26d176bf0a272d2d)
- [lmx\_stroud\_sphere\_unit\_15\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_cece0dc1fde58636)
- [lmx\_stroud\_sphere\_unit\_area\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d931db6581491aa1)
- [lmx\_stroud\_sphere\_unit\_area\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_54f14aebc41f176f)
- [lmx\_stroud\_sphere\_unit\_area\_values](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_8bb4df016378959e)
- [lmx\_stroud\_sphere\_unit\_monomial\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_5068d79d710a9bac)
- [lmx\_stroud\_sphere\_unit\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_686734ce6906027f)
- [lmx\_stroud\_sphere\_unit\_volume\_values](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_63d6ed83ea9d4736)
- [lmx\_stroud\_sphere\_volume\_2d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_26031916c88d5fff)
- [lmx\_stroud\_sphere\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_519591a25f865f06)
- [lmx\_stroud\_sphere\_volume\_nd](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_6d9280d2623df6ef)
- [lmx\_stroud\_square\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_513cecbaf69d35f0)
- [lmx\_stroud\_square\_unit\_set](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c36fd3100a8ccda2)
- [lmx\_stroud\_square\_unit\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_4cdb1c8af4b16393)
- [lmx\_stroud\_square\_unit\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fd3bffe810130ae9)
- [lmx\_stroud\_subset\_gray\_next](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_db077263fe2bcc74)
- [lmx\_stroud\_tetra\_07](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_34093cdb29fe3e68)
- [lmx\_stroud\_tetra\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d7f8213cbca89d4b)
- [lmx\_stroud\_tetra\_tproduct](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fff4421576ecd1d0)
- [lmx\_stroud\_tetra\_unit\_set](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_228cc93902b1a2d5)
- [lmx\_stroud\_tetra\_unit\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_17bdfe1fcdbaefee)
- [lmx\_stroud\_tetra\_unit\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_d6594da25572b01a)
- [lmx\_stroud\_tetra\_unit\_volume](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_9fcfb641ec13ff33)
- [lmx\_stroud\_tetra\_volume](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0a6bdeb3a26cdad1)
- [lmx\_stroud\_torus\_1](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c913fc611506bfef)
- [lmx\_stroud\_torus\_14s](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0574f5136588a64a)
- [lmx\_stroud\_torus\_5s2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fca3c2110183fe58)
- [lmx\_stroud\_torus\_6s2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fe5bd0d78b5a7ca5)
- [lmx\_stroud\_torus\_area\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_edbef63f63cdb301)
- [lmx\_stroud\_torus\_square\_14c](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b5a1f00e7c2d3b84)
- [lmx\_stroud\_torus\_square\_5c2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_898ca0376dff73c3)
- [lmx\_stroud\_torus\_square\_area\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_053e897b2ea2ce93)
- [lmx\_stroud\_torus\_square\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_51aeec639df46f93)
- [lmx\_stroud\_torus\_volume\_3d](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_7285e9a2c0927a6b)
- [lmx\_stroud\_triangle\_rule\_adjust](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b6d422f34e77a568)
- [lmx\_stroud\_triangle\_sub](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_34b7a4f599c158a3)
- [lmx\_stroud\_triangle\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_ec049ef3a0729dca)
- [lmx\_stroud\_triangle\_sum\_adjusted](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_8b1f78284e0ef887)
- [lmx\_stroud\_triangle\_unit\_product\_set](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_bfdfcb41539082bd)
- [lmx\_stroud\_triangle\_unit\_product\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_815d8b0d1fb82cd7)
- [lmx\_stroud\_triangle\_unit\_set](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_1220b55eedb438ac)
- [lmx\_stroud\_triangle\_unit\_size](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_aa91749e92415a8e)
- [lmx\_stroud\_triangle\_unit\_sum](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_76ff4808627daff9)
- [lmx\_stroud\_triangle\_unit\_volume](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_df9cad8b7a94296e)
- [lmx\_stroud\_triangle\_volume](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_ba67fe1070d93816)
- [lmx\_stroud\_tvec\_even](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_53c913ac511ebbec)
- [lmx\_stroud\_tvec\_even2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_b961159c5b0d5022)
- [lmx\_stroud\_tvec\_even3](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c04d0a8f01ab0803)
- [lmx\_stroud\_tvec\_even\_bracket](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_692f4b29891587f9)
- [lmx\_stroud\_tvec\_even\_bracket2](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_0422b1d89e5a14c9)
- [lmx\_stroud\_tvec\_even\_bracket3](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_fa87ef4031b567f2)
- [lmx\_stroud\_vec\_lex\_next](../read.html?doc=docs/core_catalog/bindings/help/base_stroud_rule.ru.md&lang=ru#method-capi_c132bc5496d5f0bb)

**Численное интегрирование**

- [lmx\_stroud\_cn\_geg\_00\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_e69f21b031d76d1d)
- [lmx\_stroud\_cn\_geg\_00\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_14b5bd5cc7148e3e)
- [lmx\_stroud\_cn\_geg\_01\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_792c48473feaf000)
- [lmx\_stroud\_cn\_geg\_01\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f26c435625cf9050)
- [lmx\_stroud\_cn\_geg\_02\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_71c7da98339021d0)
- [lmx\_stroud\_cn\_geg\_02\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6098b458c3e91061)
- [lmx\_stroud\_cn\_geg\_03\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f96b3e082d5727d6)
- [lmx\_stroud\_cn\_geg\_03\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_61c8765f2641491f)
- [lmx\_stroud\_cn\_geg\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_ea9c2af2fcfcb492)
- [lmx\_stroud\_cn\_jac\_00\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f3b9239df41014be)
- [lmx\_stroud\_cn\_jac\_00\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_058f59116bd7ae10)
- [lmx\_stroud\_cn\_jac\_01\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a1e6f8e1b55e5e1c)
- [lmx\_stroud\_cn\_jac\_01\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0440c5b309b2d4ef)
- [lmx\_stroud\_cn\_jac\_02\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_e68e2b611bd16758)
- [lmx\_stroud\_cn\_jac\_02\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_89f2f4dee6a03815)
- [lmx\_stroud\_cn\_jac\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_49f70a3a7bfc106c)
- [lmx\_stroud\_cn\_leg\_01\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b776effc8a3c2eeb)
- [lmx\_stroud\_cn\_leg\_01\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6bb91a01010280b8)
- [lmx\_stroud\_cn\_leg\_02\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cbe61848e0d74b3f)
- [lmx\_stroud\_cn\_leg\_02\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d4362c8c29e61711)
- [lmx\_stroud\_cn\_leg\_03\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0d2b38adde2fa606)
- [lmx\_stroud\_cn\_leg\_03\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9ab55009c97ace03)
- [lmx\_stroud\_cn\_leg\_03\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1cad0adb909f1205)
- [lmx\_stroud\_cn\_leg\_03\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f91b7a26995db3a1)
- [lmx\_stroud\_cn\_leg\_05\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b9557d07e5b3d1a1)
- [lmx\_stroud\_cn\_leg\_05\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_773ea8b4868cba1b)
- [lmx\_stroud\_cn\_leg\_05\_2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9ef9a454ae21c815)
- [lmx\_stroud\_cn\_leg\_05\_2\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_4ba8b64fe66829fa)
- [lmx\_stroud\_cn\_leg\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_47f8576b21f5750a)
- [lmx\_stroud\_en\_r2\_01\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_17888aa5a879320f)
- [lmx\_stroud\_en\_r2\_01\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_69e6e1d6ee7836de)
- [lmx\_stroud\_en\_r2\_02\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c567f3e65d243d98)
- [lmx\_stroud\_en\_r2\_02\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_66643105b2f99693)
- [lmx\_stroud\_en\_r2\_03\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_98a32c2f5121d91a)
- [lmx\_stroud\_en\_r2\_03\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c64c3f7c9569ad5d)
- [lmx\_stroud\_en\_r2\_03\_2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_52647cba0eabab94)
- [lmx\_stroud\_en\_r2\_03\_2\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3624c52ef1c6345f)
- [lmx\_stroud\_en\_r2\_03\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f6f5e2bc311479f6)
- [lmx\_stroud\_en\_r2\_03\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_63f3037f3b547b7c)
- [lmx\_stroud\_en\_r2\_05\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8ccec4fb63a43774)
- [lmx\_stroud\_en\_r2\_05\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_638308d5b8f5843a)
- [lmx\_stroud\_en\_r2\_05\_2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_148bc8672ed345c8)
- [lmx\_stroud\_en\_r2\_05\_2\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8c8d0718769b0286)
- [lmx\_stroud\_en\_r2\_05\_3](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_24535b1adbda406e)
- [lmx\_stroud\_en\_r2\_05\_3\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7af75b64601b26aa)
- [lmx\_stroud\_en\_r2\_05\_4](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8afeefe2beb54ab2)
- [lmx\_stroud\_en\_r2\_05\_4\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9c9b47f9bce50b38)
- [lmx\_stroud\_en\_r2\_05\_5](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6d92c734d6d36a58)
- [lmx\_stroud\_en\_r2\_05\_5\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_711539856ebe7055)
- [lmx\_stroud\_en\_r2\_05\_6](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_4771dc46dacec44a)
- [lmx\_stroud\_en\_r2\_05\_6\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_5e6799fe509d509b)
- [lmx\_stroud\_en\_r2\_07\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_906238075cd2e91c)
- [lmx\_stroud\_en\_r2\_07\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f44cedbb0e53b6aa)
- [lmx\_stroud\_en\_r2\_07\_2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cc261d05297fb562)
- [lmx\_stroud\_en\_r2\_07\_2\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8ce2d02c52774653)
- [lmx\_stroud\_en\_r2\_07\_3](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c3ed75496d716a88)
- [lmx\_stroud\_en\_r2\_07\_3\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_4a28ab7452a942d8)
- [lmx\_stroud\_en\_r2\_09\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_81b97906a7509ec2)
- [lmx\_stroud\_en\_r2\_09\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7af94166149cd83d)
- [lmx\_stroud\_en\_r2\_11\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c6701baf8424a524)
- [lmx\_stroud\_en\_r2\_11\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_47247b31203b552f)
- [lmx\_stroud\_en\_r2\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a23250b88bb97457)
- [lmx\_stroud\_epn\_glg\_00\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d687654142b67731)
- [lmx\_stroud\_epn\_glg\_00\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_04676ed7c50d81b5)
- [lmx\_stroud\_epn\_glg\_01\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c2c387d25b1e8a37)
- [lmx\_stroud\_epn\_glg\_01\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d491621c48e71016)
- [lmx\_stroud\_epn\_glg\_02\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9ac5c1040a023ff1)
- [lmx\_stroud\_epn\_glg\_02\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6179eacb9bf67af0)
- [lmx\_stroud\_epn\_glg\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_4833be718d34293e)
- [lmx\_stroud\_epn\_lag\_00\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_50fda1e14f50a70f)
- [lmx\_stroud\_epn\_lag\_00\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0ae0895581218962)
- [lmx\_stroud\_epn\_lag\_01\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c09ff87ac4bdb54f)
- [lmx\_stroud\_epn\_lag\_01\_1\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9e7c38d44f7e35a8)
- [lmx\_stroud\_epn\_lag\_02\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6fe157419b928b12)
- [lmx\_stroud\_epn\_lag\_02\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_78bc9c4a16e01b94)
- [lmx\_stroud\_epn\_lag\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dd81d3b068254bfe)
- [lmx\_stroud\_gw\_02\_xiu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0e8382774b43c3a0)
- [lmx\_stroud\_gw\_02\_xiu\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f4de8928e99cfac6)
- [lmx\_stroud\_hexagon\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c76c47c23ddadf36)
- [lmx\_stroud\_hexagon\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1a913caf6954ba3d)
- [lmx\_stroud\_hexagon\_unit\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cff0bee98231bf5e)
- [lmx\_stroud\_hexagon\_unit\_set](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_91a9f7639092519d)
- [lmx\_stroud\_hexagon\_unit\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_efe95e54e83b627b)
- [lmx\_stroud\_polygon\_1\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_231bbb7d10dc87a6)
- [lmx\_stroud\_polygon\_x\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_41634e90b2cc5f99)
- [lmx\_stroud\_polygon\_xx\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a86e0cfa2f39a577)
- [lmx\_stroud\_polygon\_xy\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1b8c9cb3a4110e5c)
- [lmx\_stroud\_polygon\_y\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_28164b187a8b5a70)
- [lmx\_stroud\_polygon\_yy\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_560f1d80c8ae6ecc)
- [lmx\_stroud\_pyramid\_unit\_monomial\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2862f92b6a919883)
- [lmx\_stroud\_pyramid\_unit\_o01\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b754b34389ee17f3)
- [lmx\_stroud\_pyramid\_unit\_o05\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_64711bbda706d308)
- [lmx\_stroud\_pyramid\_unit\_o06\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_daec2873563bffa7)
- [lmx\_stroud\_pyramid\_unit\_o08\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_23726ee6f65dcb20)
- [lmx\_stroud\_pyramid\_unit\_o08b\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_311c62b98ae4404f)
- [lmx\_stroud\_pyramid\_unit\_o09\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_df9f4d7e26f96214)
- [lmx\_stroud\_pyramid\_unit\_o13\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_74de34f117fb6478)
- [lmx\_stroud\_pyramid\_unit\_o18\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_66bd758422c2ceaf)
- [lmx\_stroud\_pyramid\_unit\_o27\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0a9fb039e4efcc89)
- [lmx\_stroud\_pyramid\_unit\_o48\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_846ce70db78c96ee)
- [lmx\_stroud\_pyramid\_unit\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_825a9f718ccc554b)
- [lmx\_stroud\_pyramid\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2ddb6f4bcca9dbfc)
- [lmx\_stroud\_legendre\_set](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_437361ec9b788f1a)
- [lmx\_stroud\_legendre\_set\_x1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3b68b120f764242d)
- [lmx\_stroud\_legendre\_set\_x2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6e9bb3a75ea5d683)
- [lmx\_stroud\_qmult\_1d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0d077bca53284fc9)
- [lmx\_stroud\_qmult\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_eb2606fb3163c367)
- [lmx\_stroud\_qmult\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b156f6c65a98dbd2)
- [lmx\_stroud\_sin\_power\_int](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f741d67df8d64840)
- [lmx\_stroud\_sphere\_monomial\_int\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_92a76218d04791e6)
- [lmx\_stroud\_tvec\_even](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_53c913ac511ebbec)
- [lmx\_stroud\_tvec\_even2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b961159c5b0d5022)
- [lmx\_stroud\_tvec\_even3](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c04d0a8f01ab0803)
- [lmx\_stroud\_tvec\_even\_bracket](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_692f4b29891587f9)
- [lmx\_stroud\_tvec\_even\_bracket2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0422b1d89e5a14c9)
- [lmx\_stroud\_tvec\_even\_bracket3](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fa87ef4031b567f2)
- [lmx\_stroud\_ball\_f1\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dd7e63da60204428)
- [lmx\_stroud\_ball\_f3\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_98a0cbc63989ff6b)
- [lmx\_stroud\_ball\_monomial\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0d3dd27267a1c095)
- [lmx\_stroud\_ball\_unit\_07\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fa293bef8e8da13c)
- [lmx\_stroud\_ball\_unit\_14\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3b973aabd259539f)
- [lmx\_stroud\_ball\_unit\_15\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9504484a69cb4842)
- [lmx\_stroud\_ball\_unit\_f1\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_ecd70706460ff447)
- [lmx\_stroud\_ball\_unit\_f3\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a6fb7da4f2653517)
- [lmx\_stroud\_ball\_unit\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2b4c9c5c84be171a)
- [lmx\_stroud\_ball\_unit\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_50f15f82b50d24fb)
- [lmx\_stroud\_ball\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cf2e9df10c3e64ab)
- [lmx\_stroud\_ball\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_72f369207abfc050)
- [lmx\_stroud\_cube\_shell\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_db7fddc183a5a1aa)
- [lmx\_stroud\_cube\_shell\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3ad2d3904aa03331)
- [lmx\_stroud\_ellipsoid\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0f2da83b17aa628c)
- [lmx\_stroud\_sphere\_05\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f6d68dd0260c559b)
- [lmx\_stroud\_sphere\_07\_1\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6258ae52432076ba)
- [lmx\_stroud\_sphere\_area\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_20f9091bcc02157d)
- [lmx\_stroud\_sphere\_area\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_56ce6b37a0fcb9ac)
- [lmx\_stroud\_sphere\_cap\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dfd9ab89bdd8c37e)
- [lmx\_stroud\_sphere\_cap\_area\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cdba077df56ae8f6)
- [lmx\_stroud\_sphere\_cap\_area\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0bcae6515d3cd37d)
- [lmx\_stroud\_sphere\_cap\_volume\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d64fe6462b34a6a8)
- [lmx\_stroud\_sphere\_cap\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_e0310a682ecdf295)
- [lmx\_stroud\_sphere\_cap\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_46e051d0c7410440)
- [lmx\_stroud\_sphere\_k](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fe859a2408942225)
- [lmx\_stroud\_sphere\_shell\_03\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fcda054ab246c9c9)
- [lmx\_stroud\_sphere\_shell\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3ca30e418d302981)
- [lmx\_stroud\_sphere\_unit\_03\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c50d53e96bf97df7)
- [lmx\_stroud\_sphere\_unit\_04\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c7c6da63ea9848c9)
- [lmx\_stroud\_sphere\_unit\_05\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1423c40ad1d67950)
- [lmx\_stroud\_sphere\_unit\_07\_1\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a6ca06bb237fd880)
- [lmx\_stroud\_sphere\_unit\_07\_2\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_575bbaa38ca64ab5)
- [lmx\_stroud\_sphere\_unit\_07\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3dac4e9fdca2523f)
- [lmx\_stroud\_sphere\_unit\_11\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0c8ec1c4811ba231)
- [lmx\_stroud\_sphere\_unit\_11\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7f99ba9f88c2a9e6)
- [lmx\_stroud\_sphere\_unit\_14\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_26d176bf0a272d2d)
- [lmx\_stroud\_sphere\_unit\_15\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cece0dc1fde58636)
- [lmx\_stroud\_sphere\_unit\_area\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d931db6581491aa1)
- [lmx\_stroud\_sphere\_unit\_area\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_54f14aebc41f176f)
- [lmx\_stroud\_sphere\_unit\_area\_values](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8bb4df016378959e)
- [lmx\_stroud\_sphere\_unit\_monomial\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_5068d79d710a9bac)
- [lmx\_stroud\_sphere\_unit\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_686734ce6906027f)
- [lmx\_stroud\_sphere\_unit\_volume\_values](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_63d6ed83ea9d4736)
- [lmx\_stroud\_sphere\_volume\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_26031916c88d5fff)
- [lmx\_stroud\_sphere\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_519591a25f865f06)
- [lmx\_stroud\_sphere\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6d9280d2623df6ef)
- [lmx\_stroud\_circle\_triangle\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c5434ef19de85a68)
- [lmx\_stroud\_simplex\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_638bc8fd28783e1b)
- [lmx\_stroud\_simplex\_unit\_01\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9bcf273291216dd1)
- [lmx\_stroud\_simplex\_unit\_03\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7c167de3555ea3ab)
- [lmx\_stroud\_simplex\_unit\_05\_2\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_50f44660c03a5bbe)
- [lmx\_stroud\_simplex\_unit\_05\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_087efc5f0be7edfa)
- [lmx\_stroud\_simplex\_unit\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1cade9a6934b73dd)
- [lmx\_stroud\_simplex\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d86937e6bd9efc46)
- [lmx\_stroud\_tetra\_07](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_34093cdb29fe3e68)
- [lmx\_stroud\_tetra\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d7f8213cbca89d4b)
- [lmx\_stroud\_tetra\_tproduct](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fff4421576ecd1d0)
- [lmx\_stroud\_tetra\_unit\_set](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_228cc93902b1a2d5)
- [lmx\_stroud\_tetra\_unit\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_17bdfe1fcdbaefee)
- [lmx\_stroud\_tetra\_unit\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d6594da25572b01a)
- [lmx\_stroud\_tetra\_unit\_volume](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9fcfb641ec13ff33)
- [lmx\_stroud\_tetra\_volume](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0a6bdeb3a26cdad1)
- [lmx\_stroud\_triangle\_rule\_adjust](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b6d422f34e77a568)
- [lmx\_stroud\_triangle\_sub](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_34b7a4f599c158a3)
- [lmx\_stroud\_triangle\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_ec049ef3a0729dca)
- [lmx\_stroud\_triangle\_sum\_adjusted](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8b1f78284e0ef887)
- [lmx\_stroud\_triangle\_unit\_product\_set](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_bfdfcb41539082bd)
- [lmx\_stroud\_triangle\_unit\_product\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_815d8b0d1fb82cd7)
- [lmx\_stroud\_triangle\_unit\_set](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1220b55eedb438ac)
- [lmx\_stroud\_triangle\_unit\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_aa91749e92415a8e)
- [lmx\_stroud\_triangle\_unit\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_76ff4808627daff9)
- [lmx\_stroud\_triangle\_unit\_volume](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_df9cad8b7a94296e)
- [lmx\_stroud\_triangle\_volume](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_ba67fe1070d93816)
- [lmx\_stroud\_cube\_unit\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c8c34e0e241c1059)
- [lmx\_stroud\_cube\_unit\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_908f661e789c0d11)
- [lmx\_stroud\_cube\_unit\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a050f42cffbcd016)
- [lmx\_stroud\_rectangle\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cc8e623267a53e7a)
- [lmx\_stroud\_rectangle\_sub\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7886309de41437ad)
- [lmx\_stroud\_square\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_513cecbaf69d35f0)
- [lmx\_stroud\_square\_unit\_set](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c36fd3100a8ccda2)
- [lmx\_stroud\_square\_unit\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_4cdb1c8af4b16393)
- [lmx\_stroud\_square\_unit\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fd3bffe810130ae9)
- [lmx\_stroud\_torus\_square\_14c](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b5a1f00e7c2d3b84)
- [lmx\_stroud\_torus\_square\_5c2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_898ca0376dff73c3)
- [lmx\_stroud\_torus\_square\_area\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_053e897b2ea2ce93)
- [lmx\_stroud\_torus\_square\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_51aeec639df46f93)
- [lmx\_stroud\_circle\_annulus](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2d12d70a31307ab8)
- [lmx\_stroud\_circle\_annulus\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c2f66fb8690d7d00)
- [lmx\_stroud\_circle\_annulus\_sector](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f97c252d46251905)
- [lmx\_stroud\_circle\_annulus\_sector\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_38cf4392d684cba6)
- [lmx\_stroud\_circle\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a3dc068ea23ecc18)
- [lmx\_stroud\_circle\_cap\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_44d81b678a05c09b)
- [lmx\_stroud\_circle\_cum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_22716804c9d869b6)
- [lmx\_stroud\_circle\_rt\_set](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f2a82be6f69e6472)
- [lmx\_stroud\_circle\_rt\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2f7d3d83a39965f4)
- [lmx\_stroud\_circle\_rt\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fe4463ccaba2852f)
- [lmx\_stroud\_circle\_sector](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_23aced4951d3a3e5)
- [lmx\_stroud\_circle\_sector\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dc2bf4584b255c2b)
- [lmx\_stroud\_circle\_xy\_set](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_609bf4e9a98107e9)
- [lmx\_stroud\_circle\_xy\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b2cf54c765dbd05c)
- [lmx\_stroud\_circle\_xy\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1b6cf91ad3eba4fc)
- [lmx\_stroud\_cone\_unit\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fb8d50ab928dedf6)
- [lmx\_stroud\_cone\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_572cf84ee3cf5792)
- [lmx\_stroud\_torus\_1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c913fc611506bfef)
- [lmx\_stroud\_torus\_14s](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0574f5136588a64a)
- [lmx\_stroud\_torus\_5s2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fca3c2110183fe58)
- [lmx\_stroud\_torus\_6s2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fe5bd0d78b5a7ca5)
- [lmx\_stroud\_torus\_area\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_edbef63f63cdb301)
- [lmx\_stroud\_torus\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7285e9a2c0927a6b)
- [lmx\_quadpack\_G\_K15](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_503910d32201e417)
- [lmx\_quadpack\_G\_K15I](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_4ad1d122c9cf0e29)
- [lmx\_quadpack\_G\_K15W](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_e8c5411c6cf317f1)
- [lmx\_quadpack\_G\_K21](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2e6d36976c9173b7)
- [lmx\_quadpack\_G\_K31](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_eec263c026e1be57)
- [lmx\_quadpack\_G\_K41](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_64922beb7488b62e)
- [lmx\_quadpack\_G\_K51](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dba2592ecfa43e3e)
- [lmx\_quadpack\_G\_K61](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_eb980b36bb702032)
- [lmx\_sparse\_cc](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fa156a7169e8f8e5)
- [lmx\_sparse\_cce\_order](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3f328afa80aba66f)
- [lmx\_sparse\_ccl\_order](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0bb0caf1568caef1)
- [lmx\_sparse\_ccs\_order](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a03526b6db4d8f63)
- [lmx\_sparse\_gqn](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_054f664d7cc7334b)
- [lmx\_sparse\_gqn2\_order](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_ae2124eb7d074bc9)
- [lmx\_sparse\_gqn\_order](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f71b55cd3e6f56bf)
- [lmx\_sparse\_gqu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_71a0683b022c6735)
- [lmx\_sparse\_gqu\_order](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_bdbbee1ccb7cb112)
- [lmx\_sparse\_kpn](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a1aab498d4e8cea6)
- [lmx\_sparse\_kpn\_order](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f756b6934fee4c63)
- [lmx\_sparse\_kpu](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_de3c2cb2f132d4a4)
- [lmx\_sparse\_kpu\_order](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_36c3d264245cd136)
- [lmx\_sparse\_quad\_rule\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_4d71ee1acfcfe636)
- [lmx\_sparse\_rule\_adjust](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b9402640310133f9)
- [lmx\_sparse\_rule\_sort](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f9361a2476db9801)
- [lmx\_stroud\_rule\_adjust](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6b1e9ebcdcbfdfc7)
- [lmx\_sparse\_fn\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d9a08dbbd164a0cd)
- [lmx\_sparse\_fn\_value](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_243072d639cc1dc5)
- [lmx\_sparse\_fu\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f5494d257c69f42e)
- [lmx\_sparse\_fu\_value](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f034acd3ce33d027)
- [lmx\_sparse\_get\_seq](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_825e28996303e99b)
- [lmx\_sparse\_i4\_choose](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_32d2ef686613e5ab)
- [lmx\_sparse\_i4\_factorial2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6a4ebd4d5476d844)
- [lmx\_sparse\_i4\_max](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f1098ad99975f5bd)
- [lmx\_sparse\_i4\_min](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_35f0ec3f3cabee4a)
- [lmx\_sparse\_i4\_mop](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_af88064caed3e68e)
- [lmx\_sparse\_i4\_power](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_f2d8ab7c06fde24b)
- [lmx\_sparse\_i4mat\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b748b42163c8afa5)
- [lmx\_sparse\_i4mat\_print\_some](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b34539324294eec9)
- [lmx\_sparse\_i4vec\_cum0\_new](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1d0abb9cdf9922b3)
- [lmx\_sparse\_i4vec\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_23a5d0bfa4e94e7d)
- [lmx\_sparse\_i4vec\_product](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c206b04bde242206)
- [lmx\_sparse\_i4vec\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dc74f509b3ff66a9)
- [lmx\_sparse\_i4vec\_transpose\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_39df382874b79cad)
- [lmx\_sparse\_num\_seq](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_131b799265049547)
- [lmx\_sparse\_nwspgr](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8ef60fba332a9c76)
- [lmx\_sparse\_nwspgr\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_40334215c1498655)
- [lmx\_sparse\_r8\_uniform\_01](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dfc10c309502fbe4)
- [lmx\_sparse\_r8cvv\_offset](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dded2b400a27c4fb)
- [lmx\_sparse\_r8cvv\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b7e47b9e7be4a1b6)
- [lmx\_sparse\_r8cvv\_rget\_new](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8d6e703a8830ddf7)
- [lmx\_sparse\_r8cvv\_rset](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_87e59a5c74bba415)
- [lmx\_sparse\_r8mat\_normal\_01\_new](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d69cc6c96f475a19)
- [lmx\_sparse\_r8mat\_transpose\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_4a168f806e29c712)
- [lmx\_sparse\_r8mat\_transpose\_print\_some](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_26cf9f010176a88f)
- [lmx\_sparse\_r8mat\_uniform\_01\_new](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_79507666fe5f37b4)
- [lmx\_sparse\_r8vec\_copy](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2d856230c5e48b71)
- [lmx\_sparse\_r8vec\_direct\_product](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_70a197e5934a0973)
- [lmx\_sparse\_r8vec\_direct\_product2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c51bfc183c00966c)
- [lmx\_sparse\_r8vec\_dot\_product](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9ac12f74d9bc8647)
- [lmx\_sparse\_r8vec\_normal\_01\_new](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_df9e8b5ad8dfe5d4)
- [lmx\_sparse\_r8vec\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_59e36911b4825f45)
- [lmx\_sparse\_r8vec\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1e1fc2a0f21cba3a)
- [lmx\_sparse\_r8vec\_transpose\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c275a9d34f8ccf4a)
- [lmx\_sparse\_r8vec\_uniform\_01\_new](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b451e74d53563739)
- [lmx\_sparse\_sort\_heap\_external](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2e76b0db8c0f4d12)
- [lmx\_sparse\_symmetric\_sparse\_size](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_aef59598771a4dfc)
- [lmx\_sparse\_tensor\_product](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2e10068388e92b71)
- [lmx\_sparse\_tensor\_product\_cell](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_05de92f1b3ab9f8d)
- [c99\_quad\_dqagi](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7b935e9c40a7af12)
- [c99\_quad\_dqags](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_38c8a21c4af2c115)
- [c99\_quad\_dqk21](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_54d41e5bca757aee)
- [c99\_quad\_qmc\_sobol](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_bfe184924f58ef50)
- [lmx\_quadpack\_dqag](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a382b3fa4037ba3e)
- [lmx\_quadpack\_dqage](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_219e355f12062827)
- [lmx\_quadpack\_dqagi](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9389898cca6fcde1)
- [lmx\_quadpack\_dqagp](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_72153020ea6b03ef)
- [lmx\_quadpack\_dqags](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_81215fa712490452)
- [lmx\_quadpack\_dqawc](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_440b608fb8f9d7e0)
- [lmx\_quadpack\_dqawce](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_0f4ff5e7194ca835)
- [lmx\_quadpack\_dqawf](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1fbd99f93a607102)
- [lmx\_quadpack\_dqawfe](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_aafa8fef1ef45378)
- [lmx\_quadpack\_dqawo](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_e6e672d3c4396ba9)
- [lmx\_quadpack\_dqaws](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a4952e18580db977)
- [lmx\_quadpack\_dqawse](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b02dabc0d587e44b)
- [lmx\_quadpack\_dqc25c](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cd789348e974e9da)
- [lmx\_quadpack\_dqc25o](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7aa5e37a0eea92f0)
- [lmx\_quadpack\_dqc25s](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_ac5d8c554e2f2dc9)
- [lmx\_quadpack\_dqcheb](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cc67f6ee532b4a27)
- [lmx\_quadpack\_dqext](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_77bfb95c3e90f9c8)
- [lmx\_quadpack\_dqfour](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_09e8995e5e6c6360)
- [lmx\_quadpack\_dqmomo](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_02c064fd694cb0a5)
- [lmx\_quadpack\_dqng](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_aae7fd6985114d60)
- [lmx\_quadpack\_dqsort](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_60c93f9fa0e1d57b)
- [lmx\_quadpack\_dqwgtc](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1ac1cfcc2ebda39f)
- [lmx\_quadpack\_dqwgto](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fd00fcd6e99cabca)
- [lmx\_quadpack\_dqwgts](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_33fa07ad58d3ad1a)
- [lmx\_stroud\_c1\_geg\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_d30265383ff5ca27)
- [lmx\_stroud\_c1\_jac\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1bdab8dbd676df1f)
- [lmx\_stroud\_c1\_leg\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_cf09a54c2f25b567)
- [lmx\_stroud\_ellipse\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b6d5faaaa754c9b1)
- [lmx\_stroud\_ep1\_glg\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_832770604fa2bd8d)
- [lmx\_stroud\_ep1\_lag\_monomial\_integral](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_46d810aa43eb3a4b)
- [lmx\_stroud\_lens\_half\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_135a24308bbb4716)
- [lmx\_stroud\_lens\_half\_h\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_354fd849422721c6)
- [lmx\_stroud\_lens\_half\_w\_area\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_176d780814271bbe)
- [lmx\_stroud\_monomial\_value](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_9a3a7e6df36aa051)
- [lmx\_stroud\_octahedron\_unit\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_8c758c9e35d8c67a)
- [lmx\_stroud\_parallelipiped\_volume\_3d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3dffc84cf54a6eda)
- [lmx\_stroud\_parallelipiped\_volume\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_e1fc1a8b15d4f862)
- [lmx\_stroud\_ellipse\_circumference\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_1d7a5a3499cf6da3)
- [lmx\_stroud\_ellipse\_eccentricity\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_98e3616312addd46)
- [lmx\_stroud\_i4\_factorial](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_55c7d37256505edc)
- [lmx\_stroud\_i4\_factorial2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_686766daeca40dcd)
- [lmx\_stroud\_i4\_max](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_ec4b8edab8b710f0)
- [lmx\_stroud\_i4\_min](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_6da25bda5604ac78)
- [lmx\_stroud\_i4\_power](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_79b18c5f020905a4)
- [lmx\_stroud\_i4vec\_sum](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_70de51bb5a33c4ea)
- [lmx\_stroud\_i4vec\_zero](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dbf365fb3b64ed62)
- [lmx\_stroud\_ksub\_next2](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_98eb53ce6a889d55)
- [lmx\_stroud\_lens\_half\_2d](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_688a31987eff7ef5)
- [lmx\_stroud\_octahedron\_unit\_nd](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2fac9c4d461dade6)
- [lmx\_stroud\_qmdpt](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_91fbaec1439513f6)
- [lmx\_stroud\_r8\_asin](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_06d730f60840ade4)
- [lmx\_stroud\_r8\_choose](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_dafb17e3da67d36c)
- [lmx\_stroud\_r8\_factorial](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_878fdb997abdcda7)
- [lmx\_stroud\_r8\_hyper\_2f1](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_df817a91b497b93a)
- [lmx\_stroud\_r8\_mop](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a8f58ed01db375c3)
- [lmx\_stroud\_r8\_psi](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_594e080715f4c13e)
- [lmx\_stroud\_r8\_swap](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fe1904e4d45e6e4a)
- [lmx\_stroud\_r8\_swap3](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_b372d6b809fb2caf)
- [lmx\_stroud\_r8\_uniform\_01](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_113be0e0bd81cd96)
- [lmx\_stroud\_r8ge\_det](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_78311f7283ee1eaa)
- [lmx\_stroud\_r8ge\_fa](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_3654498da42fab71)
- [lmx\_stroud\_r8vec\_dot\_product](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_291939d55f6b2d0d)
- [lmx\_stroud\_r8vec\_even\_select](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_a83af54682d689ff)
- [lmx\_stroud\_r8vec\_mirror\_next](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_7385b5e6bc48357d)
- [lmx\_stroud\_r8vec\_print](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_03e5a330d4dbcb28)
- [lmx\_stroud\_r8vec\_zero](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_fe3874572f45b73b)
- [lmx\_stroud\_s\_len\_trim](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_2db24fdd5bc2ff0a)
- [lmx\_stroud\_subset\_gray\_next](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_db077263fe2bcc74)
- [lmx\_stroud\_vec\_lex\_next](../read.html?doc=html/operators/math-integrate.ru.md&lang=ru#reading-method-capi_c132bc5496d5f0bb)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. [Numerical integration](https://en.wikipedia.org/w/index.php?title=Numerical_integration&oldid=1388403696#mw-content-text).

<a id="reading-source-2"></a>

2. [Numerical integration](https://en.wikipedia.org/w/index.php?title=Numerical_integration&oldid=1388403696#mw-content-text).

<a id="reading-source-3"></a>

3. [SciPy: quad / QUADPACK](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html#:~:text=Compute%20a%20definite%20integral.).

<a id="reading-source-4"></a>

4. [SciPy: fixed-order quadrature](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.fixed_quad.html#scipy.integrate.fixed_quad).

<a id="reading-source-5"></a>

5. [NumPy — trapezoid](https://numpy.org/doc/stable/reference/generated/numpy.trapezoid.html#:~:text=using%20the%20composite%20trapezoidal%20rule).

<details>
<summary>Связанные материалы (9)</summary>

- [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin)
- [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK)
- [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid)
- [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)
- [Исходники автора: sparse\_grid\_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)
- [Исходники автора: stroud\_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)
- [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5)

</details>


Wikipedia contributors: [Numerical integration — авторы и история изменений](https://en.wikipedia.org/wiki/Numerical_integration?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

SciPy developers: [SciPy: quad / QUADPACK](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html). [Условия источника](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html).

SciPy community: [SciPy: fixed-order quadrature](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.fixed_quad.html).

NumPy Developers: [NumPy — trapezoid](https://numpy.org/doc/stable/reference/generated/numpy.trapezoid.html). [Условия источника](https://numpy.org/doc/stable/license.html).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
