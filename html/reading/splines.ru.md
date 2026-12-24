<details>
<summary>Связанные материалы (5)</summary>

- [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)
- [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Функции и геометрия чисел](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-functions) · [Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-connection-splines) · [Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-connection-splines) · [Как numerical integration вычисляет накопленную величину по точкам](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-connection-splines) · [Как sprites образуют движущуюся сцену и рисуются через batching](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-connection-splines) · [Как optimization подбирает параметры и уменьшает ошибку](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-connection-splines)

<a id="reading-content"></a>

# Как control points задают форму spline

Spline — кривая из нескольких согласованных частей. Вместо сотен точек вдоль линии мы задаём небольшую управляющую конструкцию, а библиотека восстанавливает промежуточные положения. Так можно рисовать контур, подбирать кривую к измерениям или задавать путь движения.

## Точки направляют форму

Control points — управляющие точки — изменяют форму кривой. У B-spline, разновидности spline с локальными весами, положение получается как взвешенное сочетание этих точек. Parameter — число, которое выбирает место вдоль кривой, — меняет их вклад.

Кривая обычно не проходит через каждую control point. Interpolation решает другой вопрос: построить кривую, которая проходит через заданные точки данных. Управляющие точки такой кривой могут находиться совсем в других местах.

<a id="reading-connection-elementary-functions"></a>

Каждый polynomial кусочек использует [elementary functions, базовые математические зависимости](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-content). Spline соединяет такие кусочки так, чтобы описывать более гибкую форму.

<a id="reading-figure-1"></a>

![Ломаная и гладкая линия](images/splines-1.ru.svg)

Управляющая ломаная показывает опоры формы; spline не обязан проходить через все control points.

<a id="reading-quote-3"></a>

> B-Splines любых degree и dimensionality

перевод [B-Splines любых degree и dimensionality…](https://github.com/msteinbeck/tinyspline#features).


## Как кусочки соединяются

Каждый кусочек описывает polynomial — сумма степеней parameter с коэффициентами. Degree, наибольшая степень, влияет на доступную форму: degree 1 даёт прямые, degree 3 — cubic pieces. Knot vector — упорядоченный список значений parameter — задаёт границы участков. Multiplicity сообщает, сколько раз повторён knot; от неё зависит гладкость соединения.

Basis functions задают веса control points. У B-spline каждая действует лишь на ограниченном участке, поэтому перемещение одной точки меняет местную форму. Derivative описывает скорость изменения кривой по parameter. Для C2 smooth совпадают сама кривая и две первые производные в стыках; именно такую гладкость указывает SciPy для cubic interpolation.

<a id="reading-connection-vectors-transforms"></a>

Control points заданы координатами, поэтому [transformation — преобразование координат](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-content) может перемещать или поворачивать всю кривую вместе с её управляющей конструкцией.

<a id="reading-figure-2"></a>

![Локальные вклады](images/splines-2.ru.svg)

Перекрывающиеся локальные веса показывают, какие control points участвуют в данном участке.

<a id="reading-quote-1"></a>

> Она строится из частей, соединяющихся в knots; непрерывность функции и её derivatives зависит от того, сколько раз повторяется каждый knot, то есть от его multiplicity. Любая spline function определённой степени единственным образом выражается как linear combination B-splines той же степени на тех же knots, что делает их универсальными для математического моделирования. Особый вид, cardinal B-splines, использует равноотстоящие knots.

перевод [Она строится из частей, соединяющихся в knots; непрерывность…](https://en.wikipedia.org/w/index.php?title=B-spline&oldid=1383141232#mw-content-text).


<a id="reading-quote-4"></a>

> Кусочная cubic interpolation заданных значений с гладкостью C2.

перевод [Кусочная cubic…](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline).

У кубической кривой с гладкостью `C2` в месте стыка совпадают значение и первые две производные с обеих сторон. Представьте, что по горизонтали отложено время, по вертикали — положение [персонажа](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-content). Тогда на стыке сохраняются и скорость, и ускорение. Их можно проверить, [вычислив производные](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#purpose-derivatives) по обе стороны стыка.


## Как задать скорость движения вдоль кривой

Одинаковые шаги parameter могут давать разные расстояния вдоль кривой. Arc length измеряет именно пройденный путь. Для постоянной скорости связывают parameter с накопленной arc length; для рисунка выбирают достаточно точек, чтобы изгибы выглядели плавно.

Поэтому один spline полезен и в CAD, computer-aided design — проектировании форм на компьютере, — и при обработке данных. Curve fitting подбирает форму по измерениям, а numerical differentiation оценивает её скорость изменения. Начнём с простейшей формы, чтобы каждое число можно было проверить вручную.

<a id="reading-connection-integration"></a>

Arc length можно получить через [integration — накопление малых вкладов вдоль кривой](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-content). Поэтому равномерное движение требует не только вычислять точки spline, но и учитывать расстояния между ними.

<a id="reading-connection-optimization"></a>

При curve fitting полезна [optimization — подбор параметров по ошибке](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-content). Она может приблизить шумные измерения, тогда как interpolation специально требует пройти через заданные точки.

<a id="reading-figure-3"></a>

![Равные шаги параметра дают разный путь](images/splines-3.ru.svg)

Обе строки показывают одну и ту же кривую. Верхние отметки получены одинаковыми шагами параметра и расположены неравномерно; нижние приблизительно делят arc length поровну, что нужно для постоянной скорости движения.

<a id="reading-quote-2"></a>

> B-splines широко применяются в computer-aided design (CAD) и computer graphics, где они задают curves и surfaces через набор control points, а также в data analysis, например для curve fitting и numerical differentiation экспериментальных данных.

перевод [B-splines широко применяются в computer-aided design (CAD) и…](https://en.wikipedia.org/w/index.php?title=B-spline&oldid=1383141232#mw-content-text).


<a id="reading-example-splines-lmx-1"></a>

### Две управляющие точки

Control array хранит координаты двух двумерных точек подряд: x₀, y₀, x₁, y₁.

```lmx
spline :math.spline\tinyspline\tsBSpline math.spline\ts_bspline_init()
net :math.spline\tinyspline\tsDeBoorNet math.spline\ts_deboornet_init()
control :[4]double [0, 0, 4, 8]
Standard\assert(math.spline\ts_bspline_new(2 2 1 TinySplineNative.clampedSpline() @spline 0) = TinySplineNative.success())
Standard\assert(math.spline\ts_bspline_set_control_points(@spline @control[0] 0) = TinySplineNative.success())
```

Degree 1 и закреплённые концы дают отрезок от (0, 0) до (4, 8). Здесь подготовлена форма; точку на ней вычислит следующий фрагмент.

Полный пример: [more\_science\_linear\_spline\_point.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_spline_point.lm3&lang=ru#line-7).

<a id="reading-figure-4"></a>

![Два control points](images/splines-4.ru.svg)

Degree 1 соединяет (0,0) с (4,8) прямым segment.

## Сплайн на примере прямой

Две control points (0, 0) и (4, 8) при degree 1 задают прямой segment. В этом примере clamped knots — повторённые концевые knots — закрепляют концы кривой на крайних control points. Значение parameter 0.25 выбирает четверть отрезка: (1, 2).

Evaluation, вычисление точки, создаёт результат в объекте net. Pointer, адрес этого результата в памяти, остаётся пригодным только пока соответствующее storage существует. Поэтому значение читают до освобождения net.

<a id="reading-example-splines-lmx-2"></a>

### Точка сплайна при значении параметра 0,25

Используется spline из предыдущего фрагмента; net уже инициализирован для результата вычисления.

```lmx
Standard\assert(math.spline\ts_bspline_eval(@spline 0.25 @net 0) = TinySplineNative.success())
const: point :@double math.spline\ts_deboornet_result_ptr(@net)
Standard\assert(math.fabs(point[0] - 1) < 1e-12 && math.fabs(point[1] - 2) < 1e-12)
math.spline\ts_deboornet_free(@net)
math.spline\ts_bspline_free(@spline)
```

Получается (1, 2). После проверок освобождаются результат и сам spline.

Полный пример: [more\_science\_linear\_spline\_point.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_spline_point.lm3&lang=ru#line-12).

<a id="reading-figure-5"></a>

![Четверть parameter](images/splines-5.ru.svg)

Parameter 0.25 даёт (1,2); result pointer используется до освобождения net.

## Та же дорога может занять другое время

Теперь сохраним путь, но изменим темп. Easing — правило, связывающее прошедшее время с продвижением, — позволяет мягко начать и закончить движение. Smoothstep использует плавную кривую от 0 до 1 с нулевым наклоном на концах.

При четверти времени он даёт только 0.15625 пути. Lerp, linear interpolation, выбирает по этой доле положение между 10 и 30. Это отдельное управление временем; оно не меняет саму геометрию B-spline и не обещает постоянной скорости.

<a id="reading-connection-sprites"></a>

Для [sprite, отдельного изображения объекта в сцене](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-content), easing может менять положение, а длительности кадров — внешний вид. Две временные последовательности согласуют, сохраняя их разные роли.

<a id="reading-example-splines-lmx-3"></a>

### Та же дорога, другое время

elapsed = 1 и duration = 4 задают четверть времени; smoothstep превращает её в долю пути.

```lmx
float:
    elapsed := 1.0
    duration := 4.0
    fraction := math.linear\smoothstep(0.0 1.0 elapsed / duration)
    position := math.linear\lerp(10.0 30.0 fraction)
Standard\assert(fraction = 0.15625)
Standard\assert(position = 13.125)
```

Lerp переносит долю 0.15625 на отрезок от 10 до 30 и получает 13.125.

Полный пример: [cglm-smooth-motion.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-smooth-motion.lm3&lang=ru#line-7).

<a id="reading-figure-6"></a>

![Та же дорога, другое время](images/splines-6.ru.svg)

Четверть времени даёт 0.15625 пути и position 13.125 между 10 и 30.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Числа и вычислительные методы / Функции и геометрия чисел](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-math-functions) · [Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru#reading-connection-splines) · [Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-connection-splines) · [Как numerical integration вычисляет накопленную величину по точкам](../read.html?doc=html/reading/integration.ru.md&lang=ru#reading-connection-splines) · [Как sprites образуют движущуюся сцену и рисуются через batching](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-connection-splines) · [Как optimization подбирает параметры и уменьшает ошибку](../read.html?doc=html/reading/optimization.ru.md&lang=ru#reading-connection-splines)

<details>
<summary>К разделам полной справки (178)</summary>

**base:tinyspline — справка по методам**

- [ts\_arr\_fill](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_aefed93ad97c6831)
- [ts\_bspline\_align](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_7b6db2ab32a288d0)
- [ts\_bspline\_bisect](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_a837e2c0527b211c)
- [ts\_bspline\_chord\_lengths](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_c5e2a8abe1aefce7)
- [ts\_bspline\_compute\_rmf](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_b32bba86cf117101)
- [ts\_bspline\_control\_point\_at\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_e19fa71767afcd8f)
- [ts\_bspline\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_6f87a8888e8bc9cd)
- [ts\_bspline\_control\_points\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_84de9b6415bcccab)
- [ts\_bspline\_copy](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_0eae1124a01e6d90)
- [ts\_bspline\_degree](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_b9568333041150bd)
- [ts\_bspline\_derive](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_cc7b674cff9a5f6d)
- [ts\_bspline\_dimension](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_8404a984ba4244d3)
- [ts\_bspline\_domain](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_72e6f7af0c67fd49)
- [ts\_bspline\_elevate\_degree](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_d523bff22a06794d)
- [ts\_bspline\_equidistant\_knot\_seq](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_3187c083f3c9565d)
- [ts\_bspline\_eval](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_37afc99e7f92c7fc)
- [ts\_bspline\_eval\_all](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_a0ea985dde9d99b2)
- [ts\_bspline\_free](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_8657027055ba7ff5)
- [ts\_bspline\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_f4652f5971a4ed11)
- [ts\_bspline\_insert\_knot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_0e97972d6b897f17)
- [ts\_bspline\_interpolate\_catmull\_rom](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_894237e6d03e2d01)
- [ts\_bspline\_interpolate\_cubic\_natural](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_22bf8697fa005b0a)
- [ts\_bspline\_is\_closed](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_a4d026b7b3872551)
- [ts\_bspline\_knot\_at](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_5170e724aa0e6df2)
- [ts\_bspline\_knots](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_522631c370b9ea3e)
- [ts\_bspline\_knots\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_d4dc7982c5ac9af7)
- [ts\_bspline\_len\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_e52f4f9af1a708ed)
- [ts\_bspline\_load](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_d30a210085c3ff5b)
- [ts\_bspline\_morph](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_1c956098b7f6f2cd)
- [ts\_bspline\_move](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_503dc6452e631239)
- [ts\_bspline\_new](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_9764fc9f72f28155)
- [ts\_bspline\_new\_with\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_24c2519de7526684)
- [ts\_bspline\_num\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_7b197ea5261c1951)
- [ts\_bspline\_num\_knots](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_0e7bd610b395c7f5)
- [ts\_bspline\_order](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_69578d70d1f9f4d1)
- [ts\_bspline\_parse\_json](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_c87a34de1164300d)
- [ts\_bspline\_sample](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_fac91a60d66a3c93)
- [ts\_bspline\_save](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_204054b3e0e0b02f)
- [ts\_bspline\_set\_control\_point\_at](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_82a94117953eb0b9)
- [ts\_bspline\_set\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_6940683127885d1b)
- [ts\_bspline\_set\_knot\_at](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_af9820033ee8c061)
- [ts\_bspline\_set\_knots](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_8c03d25cc10c2567)
- [ts\_bspline\_set\_knots\_varargs](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_d76819be90614b1f)
- [ts\_bspline\_sof\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_7a6f044689f7e607)
- [ts\_bspline\_sof\_knots](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_0c096a11049bf1f0)
- [ts\_bspline\_split](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_01f096ef287d5061)
- [ts\_bspline\_sub\_spline](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_cba29c1ba89ed05a)
- [ts\_bspline\_tension](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_7f3c3fef0d0b83dd)
- [ts\_bspline\_to\_beziers](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_916c92613fb4dca3)
- [ts\_bspline\_to\_json](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_b989097404b3469d)
- [ts\_bspline\_uniform\_knot\_seq](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_7da49a458f204949)
- [ts\_chord\_lengths\_equidistant\_knot\_seq](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_ff2f536d6bf71f54)
- [ts\_chord\_lengths\_length\_to\_knot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_41cfd8d301e8c6d3)
- [ts\_chord\_lengths\_t\_to\_knot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_afc6e9ad862f41c0)
- [ts\_deboornet\_copy](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_0226c6eb97a130a3)
- [ts\_deboornet\_dimension](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_4c3418ee73e68b5b)
- [ts\_deboornet\_free](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_c122e749cb3877d8)
- [ts\_deboornet\_index](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_89c6be87f7acbfb0)
- [ts\_deboornet\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_b573617556259361)
- [ts\_deboornet\_knot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_c8ff36c353804dc7)
- [ts\_deboornet\_len\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_bd316808e8f29b56)
- [ts\_deboornet\_len\_result](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_82f91564951781e9)
- [ts\_deboornet\_move](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_b9943cd4b522823b)
- [ts\_deboornet\_multiplicity](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_327a15fa40419f0a)
- [ts\_deboornet\_num\_insertions](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_9dea3e64d3857fc3)
- [ts\_deboornet\_num\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_af70ee10e6bb6d9a)
- [ts\_deboornet\_num\_result](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_ae9eb1c9b5d8f34f)
- [ts\_deboornet\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_21321713ff2d87ff)
- [ts\_deboornet\_points\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_4ca3b621019c8fb2)
- [ts\_deboornet\_result](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_12a3d0efd1a73671)
- [ts\_deboornet\_result\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_ee9a252266b30df6)
- [ts\_deboornet\_sof\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_1fd79a9387494c7a)
- [ts\_deboornet\_sof\_result](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_5b523ea906c4d164)
- [ts\_distance](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_11cf973f7a63348a)
- [ts\_knots\_equal](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_469ec2746db6e862)
- [ts\_vec2\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_923e11b4323d2be7)
- [ts\_vec2\_set](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_71da2152710458bf)
- [ts\_vec3\_cross](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_8519118d6296158d)
- [ts\_vec3\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_f378123879926c64)
- [ts\_vec3\_set](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_8a20ae5ad8133ebe)
- [ts\_vec4\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_dbe6ab8567f68cdb)
- [ts\_vec4\_set](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_5b2487291c05da22)
- [ts\_vec\_add](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_b3777778aa982c37)
- [ts\_vec\_angle](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_2cf94013f85c7b9c)
- [ts\_vec\_dot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_ad6807bb3254aaed)
- [ts\_vec\_mag](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_f9d257dbf8abb87c)
- [ts\_vec\_mul](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_4cf8935b54fa8dfb)
- [ts\_vec\_norm](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_36c6b931971c960a)
- [ts\_vec\_sub](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.ru.md&lang=ru#method-capi_17a52aac4cc7c273)

**Сплайны**

- [ts\_bspline\_bisect](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_a837e2c0527b211c)
- [ts\_bspline\_eval](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_37afc99e7f92c7fc)
- [ts\_bspline\_eval\_all](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_a0ea985dde9d99b2)
- [ts\_bspline\_knot\_at](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_5170e724aa0e6df2)
- [ts\_bspline\_sample](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_fac91a60d66a3c93)
- [ts\_bspline\_derive](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_cc7b674cff9a5f6d)
- [ts\_bspline\_set\_knot\_at](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_af9820033ee8c061)
- [ts\_bspline\_set\_control\_point\_at](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_82a94117953eb0b9)
- [ts\_bspline\_control\_point\_at\_ptr](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_e19fa71767afcd8f)
- [ts\_bspline\_control\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_6f87a8888e8bc9cd)
- [ts\_bspline\_control\_points\_ptr](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_84de9b6415bcccab)
- [ts\_bspline\_equidistant\_knot\_seq](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_3187c083f3c9565d)
- [ts\_bspline\_insert\_knot](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_0e97972d6b897f17)
- [ts\_bspline\_knots](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_522631c370b9ea3e)
- [ts\_bspline\_knots\_ptr](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_d4dc7982c5ac9af7)
- [ts\_bspline\_len\_control\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_e52f4f9af1a708ed)
- [ts\_bspline\_new\_with\_control\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_24c2519de7526684)
- [ts\_bspline\_num\_control\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_7b197ea5261c1951)
- [ts\_bspline\_num\_knots](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_0e7bd610b395c7f5)
- [ts\_bspline\_set\_control\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_6940683127885d1b)
- [ts\_bspline\_set\_knots](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_8c03d25cc10c2567)
- [ts\_bspline\_set\_knots\_varargs](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_d76819be90614b1f)
- [ts\_bspline\_sof\_control\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_7a6f044689f7e607)
- [ts\_bspline\_sof\_knots](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_0c096a11049bf1f0)
- [ts\_bspline\_split](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_01f096ef287d5061)
- [ts\_bspline\_to\_beziers](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_916c92613fb4dca3)
- [ts\_bspline\_uniform\_knot\_seq](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_7da49a458f204949)
- [ts\_chord\_lengths\_equidistant\_knot\_seq](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_ff2f536d6bf71f54)
- [ts\_chord\_lengths\_length\_to\_knot](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_41cfd8d301e8c6d3)
- [ts\_chord\_lengths\_t\_to\_knot](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_afc6e9ad862f41c0)
- [ts\_knots\_equal](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_469ec2746db6e862)
- [ts\_deboornet\_knot](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_c8ff36c353804dc7)
- [ts\_deboornet\_len\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_bd316808e8f29b56)
- [ts\_deboornet\_num\_insertions](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_9dea3e64d3857fc3)
- [ts\_deboornet\_num\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_af70ee10e6bb6d9a)
- [ts\_deboornet\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_21321713ff2d87ff)
- [ts\_deboornet\_points\_ptr](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_4ca3b621019c8fb2)
- [ts\_deboornet\_sof\_points](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_1fd79a9387494c7a)
- [ts\_bspline\_interpolate\_cubic\_natural](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_22bf8697fa005b0a)
- [ts\_bspline\_interpolate\_catmull\_rom](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_894237e6d03e2d01)
- [ts\_bspline\_elevate\_degree](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_d523bff22a06794d)
- [ts\_bspline\_align](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_7b6db2ab32a288d0)
- [ts\_bspline\_chord\_lengths](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_c5e2a8abe1aefce7)
- [ts\_bspline\_compute\_rmf](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_b32bba86cf117101)
- [ts\_bspline\_copy](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_0eae1124a01e6d90)
- [ts\_bspline\_degree](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_b9568333041150bd)
- [ts\_bspline\_dimension](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_8404a984ba4244d3)
- [ts\_bspline\_domain](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_72e6f7af0c67fd49)
- [ts\_bspline\_free](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_8657027055ba7ff5)
- [ts\_bspline\_init](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_f4652f5971a4ed11)
- [ts\_bspline\_is\_closed](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_a4d026b7b3872551)
- [ts\_bspline\_load](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_d30a210085c3ff5b)
- [ts\_bspline\_morph](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_1c956098b7f6f2cd)
- [ts\_bspline\_move](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_503dc6452e631239)
- [ts\_bspline\_new](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_9764fc9f72f28155)
- [ts\_bspline\_order](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_69578d70d1f9f4d1)
- [ts\_bspline\_parse\_json](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_c87a34de1164300d)
- [ts\_bspline\_save](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_204054b3e0e0b02f)
- [ts\_bspline\_sub\_spline](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_cba29c1ba89ed05a)
- [ts\_bspline\_tension](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_7f3c3fef0d0b83dd)
- [ts\_bspline\_to\_json](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_b989097404b3469d)
- [ts\_arr\_fill](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_aefed93ad97c6831)
- [ts\_distance](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_11cf973f7a63348a)
- [ts\_vec2\_init](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_923e11b4323d2be7)
- [ts\_vec2\_set](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_71da2152710458bf)
- [ts\_vec3\_cross](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_8519118d6296158d)
- [ts\_vec3\_init](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_f378123879926c64)
- [ts\_vec3\_set](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_8a20ae5ad8133ebe)
- [ts\_vec4\_init](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_dbe6ab8567f68cdb)
- [ts\_vec4\_set](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_5b2487291c05da22)
- [ts\_vec\_add](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_b3777778aa982c37)
- [ts\_vec\_angle](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_2cf94013f85c7b9c)
- [ts\_vec\_dot](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_ad6807bb3254aaed)
- [ts\_vec\_mag](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_f9d257dbf8abb87c)
- [ts\_vec\_mul](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_4cf8935b54fa8dfb)
- [ts\_vec\_norm](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_36c6b931971c960a)
- [ts\_vec\_sub](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_17a52aac4cc7c273)
- [ts\_deboornet\_copy](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_0226c6eb97a130a3)
- [ts\_deboornet\_dimension](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_4c3418ee73e68b5b)
- [ts\_deboornet\_free](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_c122e749cb3877d8)
- [ts\_deboornet\_index](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_89c6be87f7acbfb0)
- [ts\_deboornet\_init](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_b573617556259361)
- [ts\_deboornet\_len\_result](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_82f91564951781e9)
- [ts\_deboornet\_move](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_b9943cd4b522823b)
- [ts\_deboornet\_multiplicity](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_327a15fa40419f0a)
- [ts\_deboornet\_num\_result](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_ae9eb1c9b5d8f34f)
- [ts\_deboornet\_result](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_12a3d0efd1a73671)
- [ts\_deboornet\_result\_ptr](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_ee9a252266b30df6)
- [ts\_deboornet\_sof\_result](../read.html?doc=html/operators/math-spline.ru.md&lang=ru#reading-method-capi_5b523ea906c4d164)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. B-spline — перевод [Она строится из частей, соединяющихся в knots; непрерывность…](https://en.wikipedia.org/w/index.php?title=B-spline&oldid=1383141232#mw-content-text).

<a id="reading-source-2"></a>

2. B-spline — перевод [B-splines широко применяются в computer-aided design (CAD) и…](https://en.wikipedia.org/w/index.php?title=B-spline&oldid=1383141232#mw-content-text).

<a id="reading-source-3"></a>

3. TinySpline: features — перевод [B-Splines любых degree и dimensionality…](https://github.com/msteinbeck/tinyspline#features).

<a id="reading-source-4"></a>

4. SciPy: CubicSpline — перевод [Кусочная cubic…](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline).

<details>
<summary>Связанные материалы (5)</summary>

- [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)
- [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD)

</details>


Wikipedia contributors: [B-spline — авторы и история изменений](https://en.wikipedia.org/wiki/B-spline?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Marcel Steinbeck / TinySpline contributors: [TinySpline: features](https://github.com/msteinbeck/tinyspline). [Условия источника](https://github.com/msteinbeck/tinyspline#features).

SciPy community: [SciPy: CubicSpline](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.CubicSpline.html).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
