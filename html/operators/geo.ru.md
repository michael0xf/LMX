# Геометрия и координаты

Геометрия и координаты — библиотеки GeographicLib C, H3, minmea, rtree.c и Shapelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo`.

Выберите представление задачи: географические координаты, ячейки пространственной сетки, прямоугольники индекса или геометрию файла. H3 принимает углы в радианах; геодезические операции на эллипсоиде — в градусах, а расстояния задают в метрах.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| GeographicLib C | [Справка](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L2042) | Прямая и обратная геодезические задачи на инициализированном эллипсоиде. |
| H3 | [Справка](../../docs/core_catalog/bindings/geospatial_h3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L2664) | H3 индексирует положения на иерархической шестиугольной сетке. |
| minmea | [Справка](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L3746) | Разбор навигационных сообщений NMEA и преобразование полученных значений с фиксированной точкой в числа с плавающей точкой. |
| rtree.c | [Справка](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4182) | Индексирование прямоугольников вдоль координатных осей и поиск их пересечений. |
| Shapelib | [Справка](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4471) | Чтение и запись shapefile и их таблиц атрибутов DBF через явные дескрипторы. |

## Связанные группы

- [Пересечения и столкновения](geo-collision.ru.md) — `geo\collision`.
- [Разбиение геометрических фигур](geo-tessellation.ru.md) — `geo\tessellation`.

## Содержание

- [Координаты и картографические преобразования](#purpose-projection)
- [Пересечения и столкновения](#purpose-intersection)
- [Фигуры и границы](#purpose-shapes)
- [Вершины ячеек сетки](#purpose-mesh)
- [Расстояния, площади и ориентация](#purpose-measures)
- [Файлы, пространственный индекс и данные сетки](#purpose-support)

<a id="purpose-projection"></a>
## Координаты и картографические преобразования

Преобразование координат, чтение навигационного сообщения и выбор ячейки сетки имеют разные входы. Для повторных геодезических расчётов сначала задайте эллипсоид, затем решайте прямую или обратную задачу.

| Аргументы | Назначение и использование |
| --- | --- |
| `g`, `l`, `p` | Описание эллипсоида, подготовленной геодезической линии или накапливаемого многоугольника. |
| `lat1`, `lon1`, `lat2`, `lon2`, `azi1` | В geodesic широты, долготы и азимуты задаются в градусах. H3 `LatLng` хранит радианы. |
| `s12`, `s12_a12`, `flags`, `caps` | Расстояние в метрах; `s12_a12` может задавать дугу в градусах при соответствующем флаге. `caps` выбирает вычисляемые характеристики линии. |
| `plat2`, `plon2`, `pazi2`, `ps12`, `pm12`, `pM12`, `pM21`, `pS12` | Выходные координаты/азимут, расстояние и приведённая длина в метрах, масштабы и площадь в m². |
| `pA`, `pP` | Выходные площадь в m² и периметр в метрах. |

- [`geo\radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2814)

  **Фрагмент исходного примера:**

  ```c

      CellBoundary boundary;
      directedEdgeToBoundary(edge, &boundary);
      for (int v = 0; v < boundary.numVerts; v++) {
          printf("Edge vertex #%d: %lf, %lf\n", v,
                 radsToDegs(boundary.verts[v].lat),
                 radsToDegs(boundary.verts[v].lng));
      }
      // Output:
      // The edge is 16a2a1072b59ffff
      // Edge vertex #0: 40.690059, -74.044152
      // Edge vertex #1: 40.689908, -74.045062
  }
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2814):**

  ```lm2
  geo\h3\radsToDegs(input_radians)
  ```

  <a id="worked-capi_18a4a69943cea89d"></a>
  **Пример на LMX · `radsToDegs`**

  Широта точки на карте задана в радианах. Переведём её в градусы для подписи.

  ```lm2
  double: latitude := 0.785398163397
  double: degrees := geo\h3\radsToDegs(latitude)
  ```

  Получим примерно 45° северной широты.

  **Реализация C:** [latLng.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-109)

  Источник: [h3api.h.in:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-364) · [Адаптер LMX: geo.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2809) · [edge.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_18a4a69943cea89d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:364 (h3: radsToDegs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-364) · [Адаптер LMX: geo.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2809)

- [`geo\degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2805)

  **Фрагмент исходного примера:**

  ```c
  #include <stdio.h>

  int main(int argc, char *argv[]) {
      // Get the H3 index of some location and print it.
      LatLng location;
      location.lat = degsToRads(40.689167);
      location.lng = degsToRads(-74.044444);
      int resolution = 10;
      H3Index indexed;
      if (latLngToCell(&location, resolution, &indexed) != E_SUCCESS) {
          printf("Failed\n");
          return 1;
      }
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2805):**

  ```lm2
  geo\h3\degsToRads(input_degrees)
  ```

  **Реализация C:** [latLng.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-101)

  Источник: [h3api.h.in:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-356) · [Адаптер LMX: geo.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2800) · [index.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_3932e2695b69a859).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:356 (h3: degsToRads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-356) · [Адаптер LMX: geo.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2800)

- [`geo\cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3165)

  **Фрагмент исходного примера:**

  ```c
                 radsToDegs(boundary.verts[v].lng));
      }

      // Get the center coordinates.
      LatLng center;
      if (cellToLatLng(indexed, &center) != E_SUCCESS) {
          printf("Failed\n");
          return 1;
      }
      printf("Center coordinates: %lf, %lf\n", radsToDegs(center.lat),
             radsToDegs(center.lng));
  }
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3165):**

  ```lm2
  geo\h3\cellToLatLng(input_h3 input_g)
  ```

  **Реализация C:** [h3Index.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1195)

  Источник: [h3api.h.in:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-243) · [Адаптер LMX: geo.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3158) · [index.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_a55975fb79c71cfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:243 (h3: cellToLatLng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-243) · [Адаптер LMX: geo.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3158)

- [`geo\geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2096)

  Решите прямую геодезическую задачу.

  **Пример из документации:**

  ```c
     struct geod_geodesic g;
     double lat, lon;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_direct(&g, 40.64, -73.78, 45.0, 10e6, &lat, &lon, 0);
     printf("%.5f %.5f\n", lat, lon);
  ```

  **Форма вызова [`geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2096):**

  ```lm2
  geo\geodesic\geod_direct(input_g input_lat1 input_lon1 input_azi1 input_s12 input_plat2 input_plon2 input_pazi2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g должен быть инициализирован вызовом geod_init().  `lat1`
   и должен находиться в диапазоне [-90°, 90°].  Возвращаемые значения `lon2` и `azi2` находятся в диапазоне [-180°, 180°].  Любой из argument "return" `plat2` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.

  Если какая-либо точка находится на полюсе, азимут определяется путем сохранения фиксированной долготы, записи `lat` = ±(90° − ε) и принятия предела ε → 0+.  Длина дуги, превышающая 180°, означает геодезическую, которая не является кратчайшим путем.  (Для вытянутого эллипсоида необходимо дополнительное условие кратчайшего пути: продольная протяженность не должна превышать 180°.)

  Пример определения точки 10000 км NE из JFK:
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-692)

  Источник: [geodesic.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-147) · [Адаптер LMX: geo.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2076) · [geodesic.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-183) · [Адаптер LMX: geo.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2076)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_0c21c2a7b33f129b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:183 (geodesic: geod_direct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-183) · [Адаптер LMX: geo.lm2:2076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2076)

- [`geo\geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2438)

  Инициализируйте object geod_geodesicline с точки зрения прямой геодезической задачи.

  **Форма вызова [`geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2438):**

  ```lm2
  geo\geodesic\geod_directline(input_l input_g input_lat1 input_lon1 input_azi1 input_s12 input_caps)
  ```

  **Реализация C:** [geodesic.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-438)

  Источник: [geodesic.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-354) · [Адаптер LMX: geo.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2416) · [geodesic.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-375) · [Адаптер LMX: geo.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2416)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_56093e955659ac4e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:375 (geodesic: geod_directline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-375) · [Адаптер LMX: geo.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2416)

- [`geo\geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2194)

  Общая прямая геодезическая задача.

  **Результат:** `a12` Длина дуги от точки 1 до точки 2 (градусы).

  **Форма вызова [`geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2194):**

  ```lm2
  geo\geodesic\geod_gendirect(input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g должен быть инициализирован вызовом geod_init().  `lat1`
   и должен находиться в диапазоне [-90°, 90°].  Значение function \e a12 равно `s12_a12`, если `flags` &::GEOD_ARCMODE.  Любой из argument "return", `plat2` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.

  При установленных bit `flags` и ::GEOD_LONG_UNROLL долгота равна "unrolled", так что величина `lon2` − `lon1` указывает, сколько раз и в каком смысле геодезическая окружает эллипсоид.
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-668)

  Источник: [geodesic.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-187) · [Адаптер LMX: geo.lm2:2159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2159) · [geodesic.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-225) · [Адаптер LMX: geo.lm2:2159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2159)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_ff5d23aa23cd4fa2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:225 (geodesic: geod_gendirect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-225) · [Адаптер LMX: geo.lm2:2159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2159)

- [`geo\geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2495)

  Инициализируйте object geod_geodesicline с точки зрения прямой геодезической задачи, заданной либо расстоянием, либо длиной дуги.

  **Форма вызова [`geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2495):**

  ```lm2
  geo\geodesic\geod_gendirectline(input_l input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_caps)
  ```

  **Реализация C:** [geodesic.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-429)

  Источник: [geodesic.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-381) · [Адаптер LMX: geo.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2469) · [geodesic.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-406) · [Адаптер LMX: geo.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2469)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_a095513452939bb2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:406 (geodesic: geod_gendirectline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-406) · [Адаптер LMX: geo.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2469)

- [`geo\geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2154)

  Общий обратный геодезический расчет.

  **Результат:** `a12` Длина дуги от точки 1 до точки 2 (градусы).

  **Форма вызова [`geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2154):**

  ```lm2
  geo\geodesic\geod_geninverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g должен быть инициализирован вызовом geod_init().  `lat1` , а lat2 должен находиться в диапазоне [-90°, 90°].  Любой из argument "return" `ps12` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1054)

  Источник: [geodesic.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-276) · [Адаптер LMX: geo.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2125) · [geodesic.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_526003efb9fc7595).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:303 (geodesic: geod_geninverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2125)

- [`geo\geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2381)

  function общего положения.

  **Результат:** `a12` Длина дуги от точки 1 до точки 2 (градусы).

  **Пример из документации:**

  ```c
     struct geod_geodesic g;
     struct geod_geodesicline l;
     double lat[101], lon[101];
     int i;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_inverseline(&l, &g, 40.64, -73.78, 1.36, 103.99,
                      GEOD_LATITUDE | GEOD_LONGITUDE);
     for (i = 0; i <= 100; ++i) {
       geod_genposition(&l, GEOD_ARCMODE, i * l.a13 * 0.01,
                        lat + i, lon + i, 0, 0, 0, 0, 0, 0);
       printf("%.5f %.5f\n", lat[i], lon[i]);
     }
  ```

  **Форма вызова [`geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2381):**

  ```lm2
  geo\geodesic\geod_genposition(input_l input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  l должен быть инициализирован вызовом geod_lineinit() с \e caps |= ::GEOD_DISTANCE_IN.  Возвращаемое значение `azi2` находится в диапазоне [-180°, 180°].  Любой из argument "return" `plat2` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.  Запрос значения, которое `l` не может вычислить, не является ошибкой; соответствующий argument не будет изменен.

  При установленных bit `flags` и ::GEOD_LONG_UNROLL долгота равна "unrolled", так что величина `lon2` − `lon1` указывает, сколько раз и в каком смысле геодезическая окружает эллипсоид.

  Пример: вычислите точки пути между JFK и сингапурским аэропортом Чанги с помощью geod_genposition().  В этом примере точки равномерно расположены по длине дуги (и, следовательно, только примерно одинаково по расстоянию).  Это быстрее, чем использование geod_position(), и будет уместно при рисовании пути на карте.
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-445)

  Источник: [geodesic.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-486) · [Адаптер LMX: geo.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2344) · [geodesic.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-550) · [Адаптер LMX: geo.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2344)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_d523970b980f6516).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:550 (geodesic: geod_genposition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-550) · [Адаптер LMX: geo.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2344)

- [`geo\geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2537)

  Укажите положение точки 3 либо по расстоянию, либо по длине дуги.

  **Форма вызова [`geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2537):**

  ```lm2
  geo\geodesic\geod_gensetdistance(input_l input_flags input_s13_a13)
  ```

  **Реализация C:** [geodesic.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-655)

  Источник: [geodesic.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-569) · [Адаптер LMX: geo.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2523) · [geodesic.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-584) · [Адаптер LMX: geo.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2523)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_6d51b443b7581cfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:584 (geodesic: geod_gensetdistance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-584) · [Адаптер LMX: geo.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2523)

- [`geo\geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2396)

  Инициализируйте object geod_geodesic.

  **Фрагмент исходного примера:**

  ```c
  int main(void) {
    double a = 6378137, f = 1/298.257223563; /* WGS84 */
    double lat1, lon1, azi1, lat2, lon2, azi2, s12;
    struct geod_geodesic g;

    geod_init(&g, a, f);
    while (scanf("%lf %lf %lf %lf", &lat1, &lon1, &azi1, &s12) == 4) {
      geod_direct(&g, lat1, lon1, azi1, s12, &lat2, &lon2, &azi2);
      printf("%.15f %.15f %.15f\n", lat2, lon2, azi2);
    }
    return 0;
  }
  ```

  Передайте строки чисел через стандартный ввод. Форматы приведены в комментарии к программе. Лицензия примера — MIT.

  **Форма вызова [`geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2396):**

  ```lm2
  geo\geodesic\geod_init(input_g input_a input_f)
  ```

  **Реализация C:** [geodesic.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-302)

  Источник: [geodesic.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-138) · [Адаптер LMX: geo.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2386) · [geodesic.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-145) · [Адаптер LMX: geo.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2386)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_aa25a8704ef3bb24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:145 (geodesic: geod_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-145) · [Адаптер LMX: geo.lm2:2386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2386)

- [`geo\geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2120)

  Решите обратную геодезическую задачу.

  **Пример из документации:**

  ```c
     struct geod_geodesic g;
     double s12;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, 0, 0);
     printf("%.3f\n", s12);
  ```

  **Форма вызова [`geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2120):**

  ```lm2
  geo\geodesic\geod_inverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g должен быть инициализирован вызовом geod_init().  `lat1` , а lat2 должен находиться в диапазоне [-90°, 90°].  Возвращаемые значения azi1 и `azi2` находятся в диапазоне [-180°, 180°].
  Любой из argument "return", `ps12` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.

  Если какая-либо точка находится на полюсе, азимут определяется путем сохранения фиксированной долготы, записи `lat` = ±(90° − ε) и принятия предела ε → 0+.

  Решение обратной задачи находится method Ньютона.  Если сходиться не удается (это маловероятно в геодезических приложениях, но случается для очень эксцентричных эллипсоидов), то для уточнения решения используется method деления пополам.

  Пример, определим расстояние между JFK и сингапурским аэропортом Чанги:
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1085)

  Источник: [geodesic.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-233) · [Адаптер LMX: geo.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2100) · [geodesic.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-271) · [Адаптер LMX: geo.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2100)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_1ddf2392ac9cac68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:271 (geodesic: geod_inverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-271) · [Адаптер LMX: geo.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2100)

  <a id="scenario-geodesic-equator-roundtrip"></a>
  **Расстояние по экватору и обратная задача**

  На эллипсоиде WGS84 возьмём две точки экватора с долготами 0° и 1°. Обратная геодезическая задача по двум точкам находит расстояние и начальное направление. Передадим их прямой задаче, чтобы восстановить вторую точку.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/geo.lm2"
  include: "../bindings/math.lm2"

  GeodesicEquatorRoundtrip:
      return: int
      run:
          geo\geodesic\struct_geod_geodesic: earth
          double: distance := 0.0
          double: bearing := 0.0
          double: endBearing := 0.0
          double: latitude := 0.0
          double: longitude := 0.0
          geo\geod_init(@earth 6378137.0 1.0 / 298.257223563)
          geo\geod_inverse(@earth 0.0 0.0 0.0 1.0 @distance @bearing @endBearing)
          Standard\assert(math\fabs(distance - 111319.49079327357) < 1e-6)
          Standard\assert(math\fabs(bearing - 90.0) < 1e-12)
          geo\geod_direct(@earth 0.0 0.0 bearing distance @latitude @longitude @endBearing)
          Standard\assert(math\fabs(latitude) < 1e-12)
          Standard\assert(math\fabs(longitude - 1.0) < 1e-12)
          Standard\puts("equatorial distance = 111319.491 m; endpoint = (0, 1)")
          return: 0
  ```

  Расстояние равно приблизительно 111 319,491 м, направление — 90°, то есть на восток. Прямой расчёт возвращает широту 0° и долготу 1°.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-equator-roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-equator-roundtrip.lm3&lang=ru&ref=main#line-1)

- [`geo\geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2464)

  Инициализируйте object geod_geodesicline с точки зрения обратной геодезической задачи.

  **Форма вызова [`geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2464):**

  ```lm2
  geo\geodesic\geod_inverseline(input_l input_g input_lat1 input_lon1 input_lat2 input_lon2 input_caps)
  ```

  **Реализация C:** [geodesic.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1068)

  Источник: [geodesic.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-412) · [Адаптер LMX: geo.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2442) · [geodesic.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-432) · [Адаптер LMX: geo.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2442)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_ca37107106eb5591).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:432 (geodesic: geod_inverseline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-432) · [Адаптер LMX: geo.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2442)

- [`geo\geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2518)

  Инициализируйте object geod_geodesicline.

  **Форма вызова [`geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2518):**

  ```lm2
  geo\geodesic\geod_lineinit(input_l input_g input_lat1 input_lon1 input_azi1 input_caps)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g должен быть инициализирован вызовом geod_init().  `lat1`
   и должен находиться в диапазоне [-90°, 90°].

  Значения ::geod_mask:
  - `caps` |= ::GEOD_LATITUDE  для широты `lat2`; это добавляется автоматически,
  - `caps` |= ::GEOD_LONGITUDE  для широты `lon2`,
  - `caps` |= ::GEOD_AZIMUTH  для широты `azi2`; это добавляется автоматически,
  - `caps` |= ::GEOD_DISTANCE  для расстояния `s12`,
  - `caps` |= ::GEOD_REDUCEDLENGTH  для уменьшенной длины `m12`,
  - `caps` |= ::GEOD_GEODESICSCALE  для геодезических масштабов `M12` и `M21`,
  - `caps` |= ::GEOD_AREA  для площади `S12`,
  - `caps` |= ::GEOD_DISTANCE_IN  позволяет задавать длину геодезической в единицах `s12`; без этой возможности длину можно указать только в единицах длины дуги.
  .
  Значение `caps` = 0  рассматривается как ::GEOD_LATITUDE | ::GEOD_LONGITUDE |
  ::GEOD_AZIMUTH | ::GEOD_DISTANCE_IN ( для поддержки решения прямой задачи "standard").

  При инициализации этой function точка 3 не определена (l->s13 = l->a13 = NaN).
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-419)

  Источник: [geodesic.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-310) · [Адаптер LMX: geo.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2500) · [geodesic.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-349) · [Адаптер LMX: geo.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2500)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_7596259e58406e18).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:349 (geodesic: geod_lineinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-349) · [Адаптер LMX: geo.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2500)

- [`geo\geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2302)

  Добавьте ребро к многоугольнику или полилинии.

  **Форма вызова [`geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2302):**

  ```lm2
  geo\geodesic\geod_polygon_addedge(input_g input_p input_azi input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g и `p` должны быть инициализированы вызовами geod_init() и geod_polygon_init() соответственно.  Один и тот же `g` должен использоваться для всех точек и ребер многоугольника.  Это ничего не дает, если еще не добавлено ни одного балла.  field `lat` и `lon` в `p` указывают местоположение новой vertex.
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1847)

  Источник: [geodesic.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-637) · [Адаптер LMX: geo.lm2:2290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2290) · [geodesic.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-653) · [Адаптер LMX: geo.lm2:2290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2290)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_27244952222eeab7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:653 (geodesic: geod_polygon_addedge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-653) · [Адаптер LMX: geo.lm2:2290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2290)

- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2318)

  Добавьте точку к многоугольнику или полилинии.

  **Фрагмент исходного примера:**

  ```c
    struct geod_polygon p;
    geod_init(&g, a, f);
    geod_polygon_init(&p, 0);

    while (scanf("%lf %lf", &lat, &lon) == 2)
      geod_polygon_addpoint(&g, &p, lat, lon);
    n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
    printf("%d %.8f %.3f\n", n, P, A);
    return 0;
  }
  ```

  Передайте строки чисел через стандартный ввод. Форматы приведены в комментарии к программе. Лицензия примера — MIT.

  **Форма вызова [`geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2318):**

  ```lm2
  geo\geodesic\geod_polygon_addpoint(input_g input_p input_lat input_lon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g и `p` должны быть инициализированы вызовами geod_init() и geod_polygon_init() соответственно.  Один и тот же `g` должен использоваться для всех точек и ребер многоугольника.  `lat` должен находиться в диапазоне [-90°, 90°].

  Пример использования этой function приведен в документации к geod_polygon_compute().
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1826)

  Источник: [geodesic.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-615) · [Адаптер LMX: geo.lm2:2306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2306) · [geodesic.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-633) · [Адаптер LMX: geo.lm2:2306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2306)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_80429e3911b491b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:633 (geodesic: geod_polygon_addpoint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-633) · [Адаптер LMX: geo.lm2:2306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2306)

- [`geo\geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2569)

  Очистите многоугольник, позволяя начать новый многоугольник.

  **Форма вызова [`geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2569):**

  ```lm2
  geo\geodesic\geod_polygon_clear(input_p)
  ```

  **Реализация C:** [geodesic.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1819)

  Источник: [geodesic.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-608) · [Адаптер LMX: geo.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2562) · [geodesic.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-613) · [Адаптер LMX: geo.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2562)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_d7459d3e8916986e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:613 (geodesic: geod_polygon_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-613) · [Адаптер LMX: geo.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2562)

- [`geo\geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2285)

  Возвращает результаты для многоугольника.

  **Результат:** количество очков.

  Площадь и периметр суммируются с точностью, в два раза превышающей стандартную точность с плавающей запятой, чтобы предотвратить потерю точности при работе с многосторонними многоугольниками.  Допускаются полигоны произвольной сложности.  В случае самопересекающихся полигонов площадь накапливается "algebraically", например, площади петель 2 в полигоне-фигуре 8 частично сокращаются.
  Нет необходимости "close" многоугольника, повторяя первую vertex.  Установить

  **Пример из документации:**

  ```c
     double A, P;
     int n;
     struct geod_geodesic g;
     struct geod_polygon p;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_polygon_init(&p, 0);

     geod_polygon_addpoint(&g, &p,  0,  0);
     geod_polygon_addpoint(&g, &p,  0, 90);
     geod_polygon_addpoint(&g, &p, 90,  0);
     n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
     printf("%d %.8f %.3f\n", n, P, A);
  ```

  **Форма вызова [`geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2285):**

  ```lm2
  geo\geodesic\geod_polygon_compute(input_g input_p input_reverse input_sign input_pA input_pP)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pA или `pP` на ноль, если вы не хотите, чтобы возвращалось соответствующее количество.

  После этого вызова к многоугольнику можно добавить больше точек.

  Пример: вычислите периметр и площадь геодезического треугольника с vertex (0°N,0°E), (0°N,90°E), (90°N,0°E).
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1868)

  Источник: [geodesic.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-657) · [Адаптер LMX: geo.lm2:2261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2261) · [geodesic.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-702) · [Адаптер LMX: geo.lm2:2261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2261)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_3b3aaeb3065dffda).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:702 (geodesic: geod_polygon_compute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-702) · [Адаптер LMX: geo.lm2:2261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2261)

  <a id="scenario-geodesic-spherical-triangle"></a>
  **Площадь треугольника на сфере**

  Сферу радиуса 6 371 км ограничим треугольником: две точки экватора на долготах 0° и 90° и Северный полюс. Добавим вершины в контур; geod_polygon_compute замкнёт его и найдёт периметр и площадь по поверхности.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/geo.lm2"
  include: "../bindings/math.lm2"

  GeodesicSphericalTriangle:
      return: int
      run:
          double: radius := 6371000.0
          double: pi := 3.14159265358979323846
          geo\geodesic\struct_geod_geodesic: sphere
          geo\geodesic\struct_geod_polygon: triangle
          double: area := 0.0
          double: perimeter := 0.0
          geo\geod_init(@sphere radius 0.0)
          geo\geod_polygon_init(@triangle 0)
          geo\geod_polygon_addpoint(@sphere @triangle 0.0 0.0)
          geo\geod_polygon_addpoint(@sphere @triangle 0.0 90.0)
          geo\geod_polygon_addpoint(@sphere @triangle 90.0 0.0)
          geo\geodesic\unsigned_GEOD_DLL: vertices := geo\geod_polygon_compute(@sphere @triangle 0 1 @area @perimeter)
          Standard\assert(vertices = 3)
          Standard\assert(math\fabs(area / (0.5 * pi * radius * radius) - 1.0) < 1e-12)
          Standard\assert(math\fabs(perimeter / (1.5 * pi * radius) - 1.0) < 1e-12)
          Standard\puts("vertices = 3; area = pi*R^2/2; perimeter = 3*pi*R/2")
          return: 0
  ```

  Контур содержит три вершины, охватывает одну восьмую поверхности сферы и имеет площадь πR²/2. Его три стороны — четверти больших окружностей, поэтому периметр равен 3πR/2.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-spherical-triangle.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-spherical-triangle.lm3&lang=ru&ref=main#line-1)

- [`geo\geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2557)

  Инициализируйте object geod_polygon.

  **Фрагмент исходного примера:**

  ```c
    double lat, lon, A, P;
    int n;
    struct geod_geodesic g;
    struct geod_polygon p;
    geod_init(&g, a, f);
    geod_polygon_init(&p, 0);

    while (scanf("%lf %lf", &lat, &lon) == 2)
      geod_polygon_addpoint(&g, &p, lat, lon);
    n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
    printf("%d %.8f %.3f\n", n, P, A);
    return 0;
  }
  ```

  Передайте строки чисел через стандартный ввод. Форматы приведены в комментарии к программе. Лицензия примера — MIT.

  **Форма вызова [`geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2557):**

  ```lm2
  geo\geodesic\geod_polygon_init(input_p input_polylinep)
  ```

  **Реализация C:** [geodesic.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1814)

  Источник: [geodesic.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-587) · [Адаптер LMX: geo.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2542) · [geodesic.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-606) · [Адаптер LMX: geo.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2542)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_8080e962e56ab2a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:606 (geodesic: geod_polygon_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-606) · [Адаптер LMX: geo.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2542)

- [`geo\geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2225)

  Возвращает результаты, предполагая, что предварительная конечная контрольная точка добавлена через азимут и расстояние; однако данные для контрольной точки не сохраняются. Это позволяет вам сообщать о текущих результатах по периметру и площади при перемещении пользователем курсора мыши. Для накопления данных для контрольной точки используется обычная арифметика с плавающей запятой; таким образом, возвращаемые площадь и периметр менее точны, чем при использовании geod_polygon_addedge() и geod_polygon_compute().

  **Результат:** количество очков.
  ********************************************************************

  **Форма вызова [`geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2225):**

  ```lm2
  geo\geodesic\geod_polygon_testedge(input_g input_p input_azi input_s input_reverse input_sign input_pA input_pP)
  ```

  **Реализация C:** [geodesic.c:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1932)

  Источник: [geodesic.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-739) · [Адаптер LMX: geo.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2199) · [geodesic.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-764) · [Адаптер LMX: geo.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2199)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_9f42006a5ac78ac8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:764 (geodesic: geod_polygon_testedge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-764) · [Адаптер LMX: geo.lm2:2199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2199)

- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2256)

  Возвращает результаты, предполагая, что добавлена предварительная финальная контрольная точка; однако данные для контрольной точки не сохраняются. Это позволяет вам сообщать о текущих результатах по периметру и площади при перемещении пользователем курсора мыши. Для накопления данных для контрольной точки используется обычная арифметика с плавающей запятой; таким образом, возвращаемые площадь и периметр менее точны, чем при использовании geod_polygon_addpoint() и geod_polygon_compute().

  **Результат:** количество очков.

  **Форма вызова [`geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2256):**

  ```lm2
  geo\geodesic\geod_polygon_testpoint(input_g input_p input_lat input_lon input_reverse input_sign input_pA input_pP)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  широта должна находиться в диапазоне [−90°, 90°].
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1893)

  Источник: [geodesic.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-707) · [Адаптер LMX: geo.lm2:2229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2229) · [geodesic.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-733) · [Адаптер LMX: geo.lm2:2229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2229)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_b1ad9400e99ac427).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:733 (geodesic: geod_polygon_testpoint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-733) · [Адаптер LMX: geo.lm2:2229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2229)

- [`geo\geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2071)

  Простой интерфейс для вычисления площади геодезического многоугольника.

  **Пример из документации:**

  ```c
     double
       lats[] = {-72.9, -71.9, -74.9, -74.3, -77.5, -77.4, -71.7, -65.9, -65.7,
                 -66.6, -66.9, -69.8, -70.0, -71.0, -77.3, -77.9, -74.7},
       lons[] = {-74, -102, -102, -131, -163, 163, 172, 140, 113,
                  88, 59, 25, -4, -14, -33, -46, -61};
     struct geod_geodesic g;
     double A, P;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_polygonarea(&g, lats, lons, (sizeof lats) / (sizeof lats[0]), &A, &P);
     printf("%.0f %.2f\n", A, P);
  ```

  **Форма вызова [`geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2071):**

  ```lm2
  geo\geodesic\geod_polygonarea(input_g input_lats input_lons input_n input_pA input_pP)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  лат должен находиться в диапазоне [−90°, 90°].

  Допускаются полигоны произвольной сложности.  В случае самопересечения полигонов площадь суммируется "algebraically", например, площади петель 2 в полигоне «фигура-8» частично сокращаются.  Нет необходимости "close" многоугольника, повторяя первую vertex.  Возвращенная область подписывается, при этом обход против часовой стрелки считается положительным.

  Пример, вычислите площадь Антарктиды:
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1974)

  Источник: [geodesic.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-770) · [Адаптер LMX: geo.lm2:2055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2055) · [geodesic.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-803) · [Адаптер LMX: geo.lm2:2055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2055)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_5d48fa951877e053).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:803 (geodesic: geod_polygonarea)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-803) · [Адаптер LMX: geo.lm2:2055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2055)

- [`geo\geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2339)

  Вычислите положение по geod_geodesicline.

  **Пример из документации:**

  ```c
     struct geod_geodesic g;
     double s12, azi1, lat[101], lon[101];
     int i;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, &azi1, 0);
     for (i = 0; i < 101; ++i) {
       geod_direct(&g, 40.64, -73.78, azi1, i * s12 * 0.01, lat + i, lon + i, 0);
       printf("%.5f %.5f\n", lat[i], lon[i]);
     }
  ```

  **Форма вызова [`geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2339):**

  ```lm2
  geo\geodesic\geod_position(input_l input_s12 input_plat2 input_plon2 input_pazi2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  l должен быть инициализирован вызовом, например, geod_lineinit(), `caps` |= ::GEOD_DISTANCE_IN ( или `caps` = 0).  . Возвращаемые значения \e lon2 и `azi2` находятся в диапазоне [-180°, 180°].
  Любой из argument "return" `plat2` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.

  Пример: вычислите точки пути между JFK и сингапурским аэропортом Чанги по пути "obvious" с помощью geod_direct():
  Более быстрый способ использования geod_position():
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-662)

  Источник: [geodesic.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-438) · [Адаптер LMX: geo.lm2:2323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2323) · [geodesic.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-483) · [Адаптер LMX: geo.lm2:2323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2323)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_d166686d72f355ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:483 (geodesic: geod_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-483) · [Адаптер LMX: geo.lm2:2323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2323)

- [`geo\geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2411)

  Укажите положение точки 3 с точки зрения расстояния.

  **Форма вызова [`geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2411):**

  ```lm2
  geo\geodesic\geod_setdistance(input_l input_s13)
  ```

  **Реализация C:** [geodesic.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-643)

  Источник: [geodesic.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-557) · [Адаптер LMX: geo.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2401) · [geodesic.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-567) · [Адаптер LMX: geo.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_9ede2e257a1b2a28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Исходник C: geodesic.h:567 (geodesic: geod_setdistance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.h&lang=ru#line-567) · [Адаптер LMX: geo.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2401)

- [`geo\latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L3549)

  **Фрагмент исходного примера:**

  ```c
  LatLng location;
  location.lat = degsToRads(40.689167);
  location.lng = degsToRads(-74.044444);
  int resolution = 10;
  H3Index indexed;
  if (latLngToCell(&location, resolution, &indexed) != E_SUCCESS) {
      printf("Failed\n");
      return 1;
  }
  printf("The index is: %" PRIx64 "\n", indexed);

  // Get the vertices of the H3 index.
  CellBoundary boundary;
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L3549):**

  ```lm2
  geo\h3\latLngToCell(input_g input_res input_out)
  ```

  **Реализация C:** [h3Index.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1042)

  Источник: [h3api.h.in:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-234) · [Адаптер LMX: geo.lm2:3540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3540) · [index.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_d81ed50642d3e02d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:234 (h3: latLngToCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-234) · [Адаптер LMX: geo.lm2:3540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3540)

- [`geo\minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4014)

  Преобразуйте необработанную координату в значение DD.DDD...  с плавающей запятой. Возвращает NaN для значений "unknown".

  **Фрагмент исходного примера:**

  ```c
          printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
                  minmea_rescale(&frame.latitude, 1000),
                  minmea_rescale(&frame.longitude, 1000),
                  minmea_rescale(&frame.speed, 1000));
          printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
                  minmea_tocoord(&frame.latitude),
                  minmea_tocoord(&frame.longitude),
                  minmea_tofloat(&frame.speed));
      }
      else {
          printf(INDENT_SPACES "$xxRMC sentence is not parsed\n");
      }
  } break;
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4014):**

  ```lm2
  geo\minmea\minmea_tocoord(input_f)
  ```

  **Реализация в заголовке:** [minmea.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4007)

  Источник: [minmea.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-289) · [Адаптер LMX: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4007) · [minmea.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4007)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_d7ad54cddeb8a504).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:293 (minmea: minmea_tocoord)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4007)

- [`geo\vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3176)

  **Форма вызова [`vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3176):**

  ```lm2
  geo\h3\vertexToLatLng(input_vertex input_point)
  ```

  **Реализация C:** [vertex.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-364)

  Источник: [h3api.h.in:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-815) · [Адаптер LMX: geo.lm2:3169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3169)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_5f918e1cda055832).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:815 (h3: vertexToLatLng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-815) · [Адаптер LMX: geo.lm2:3169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3169)

<a id="example-capi_3932e2695b69a859"></a>
### Пример на LMX · `degsToRads`

Координаты записаны в градусах, а H3 принимает их в радианах. Переведём широту точки на экваторе.

```lm2
EquatorLatitude:
    return: double
    run:
        double: degrees := 0.0
        return: geo\h3\degsToRads(degrees)
```

Нулевая широта останется равной 0. При подготовке пары координат так же переводят долготу.

[`degsToRads`](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_3932e2695b69a859) · [Исходные данные](../../docs/core_catalog/bindings/geospatial_h3.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/geospatial_h3.help.lm2#L60)

**Практические примеры**

- [Укрупнение ячейки H3](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#scenario-more_science_cell_parent_aggregation)

<a id="example-capi_526003efb9fc7595"></a>
### Пример на LMX · `geod_geninverse`

На модели Земли WGS84 обе точки имеют широту и долготу 0°. Передадим место под расстояние, для остальных выходных величин — пустые указатели C.

```lm2
SamePlace:
    const: @geo\geodesic\struct_geod_geodesic: earth
    @double: distance
    @double: azimuthA
    @double: azimuthB
    @double: reducedLength
    @double: scaleA
    @double: scaleB
    @double: area
    return: geo\geodesic\double_GEOD_DLL
    run:
        double: latA := 0.0
        double: lonA := 0.0
        double: latB := 0.0
        double: lonB := 0.0
        return: geo\geodesic\geod_geninverse(earth latA lonA latB lonB distance azimuthA azimuthB reducedLength scaleA scaleB area)
```

Возвращённая угловая длина дуги равна 0°. В `distance` библиотека записывает линейное расстояние в метрах, здесь тоже 0.

[`geod_geninverse`](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_526003efb9fc7595) · [Исходные данные](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2#L99) · [Проверка вызова](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2#L129)

**Практические примеры**

- [Расстояние по экватору и обратная задача](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#scenario-geodesic-equator-roundtrip)
- [Площадь треугольника на сфере](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#scenario-geodesic-spherical-triangle)

<a id="purpose-intersection"></a>
## Пересечения и столкновения

R-tree отбирает объекты по пересечению их прямоугольных границ. Данные приложения остаются связаны с вставленными объектами; дерево хранит пространственный индекс.

| Аргументы | Назначение и использование |
| --- | --- |
| `hTree`, `hDiskTree`, `hSBN`, `tr` | Пространственное дерево поиска в памяти или файле. |
| `padfBoundsMin`, `padfBoundsMax`, `min`, `max` | Минимальные и максимальные координаты прямоугольника запроса по каждой оси. |
| `pnShapeCount` | Место для числа найденных геометрических объектов. |
| `iter`, `udata` | Callback обработки найденных элементов R-tree и пользовательские данные. |

- [`geo\SHPTreeFindLikelyShapes`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_d3c56df7173035f8)

  **Форма вызова `SHPTreeFindLikelyShapes`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shptree.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-570)

  Источник: [shapefil.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-372) · [Описание LMX: geospatial_shapelib.lmx:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-130) · [shptree.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-570)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_d3c56df7173035f8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:372 (shapelib: SHPTreeFindLikelyShapes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-372) · [Описание LMX: geospatial_shapelib.lmx:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-130)

- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1e152f7c09b5ebbe)

  **Форма вызова `SHPSearchDiskTreeEx`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shptree.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-911)

  Источник: [shapefil.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-389) · [Описание LMX: geospatial_shapelib.lmx:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_1e152f7c09b5ebbe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:389 (shapelib: SHPSearchDiskTreeEx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-389) · [Описание LMX: geospatial_shapelib.lmx:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-127)

- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f0a5bf44ffab8850)

  **Форма вызова `SHPSearchDiskTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shptree.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-889)

  Источник: [shapefil.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-378) · [Описание LMX: geospatial_shapelib.lmx:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-126)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f0a5bf44ffab8850).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:378 (shapelib: SHPSearchDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-378) · [Описание LMX: geospatial_shapelib.lmx:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-126)

- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_791a9652eb0b7669)

  **Форма вызова `SBNSearchDiskTreeInteger`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [sbnsearch.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-957)

  Источник: [shapefil.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-413) · [Описание LMX: geospatial_shapelib.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_791a9652eb0b7669).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:413 (shapelib: SBNSearchDiskTreeInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-413) · [Описание LMX: geospatial_shapelib.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-101)

- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f530265a350a0308)

  **Форма вызова `SBNSearchDiskTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [sbnsearch.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-858)

  Источник: [shapefil.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-408) · [Описание LMX: geospatial_shapelib.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f530265a350a0308).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:408 (shapelib: SBNSearchDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-408) · [Описание LMX: geospatial_shapelib.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-100)

- [`geo\rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4213)

  rtree_search выполняет поиск в дереве и перебирает каждый элемент, пересекающий предоставленный прямоугольник.

  **Форма вызова [`rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4213):**

  ```lm2
  geo\rtree\rtree_search(input_tr input_min input_max input_iter input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возврат false из iter остановит поиск.

  </details>

  **Реализация C:** [rtree.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-578)

  Источник: [rtree.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-62) · [Адаптер LMX: geo.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4198) · [rtree.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-66) · [Адаптер LMX: geo.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4198)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_56aedb6d5e9b2e25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:66 (rtree: rtree_search)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-66) · [Адаптер LMX: geo.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4198)

  <a id="scenario-more_science_rectangle_search"></a>
  **Поиск объектов в прямоугольнике**

  Вставим в R-дерево два прямоугольника с идентификаторами 7 и 9. Запрос [0.5,0.5]–[1.5,1.5] пересекает только первый; обратный вызов считает совпадения и их идентификаторы.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/geospatial_rtree.lm2"

  RectangleSearch:
      return: int
      run:
          @geo\rtree\struct_rtree: tree := geo\rtree_new()
          Standard\assert(tree != 0)
          [2]double: amin := [0, 0]
          [2]double: amax := [1, 1]
          [2]double: bmin := [3, 3]
          [2]double: bmax := [4, 4]
          [2]double: qmin := [0.5, 0.5]
          [2]double: qmax := [1.5, 1.5]
          int: first := 7
          int: second := 9
          [2]int: result := [0, 0]
          Standard\assert(geo\rtree_insert(tree @amin[0] @amax[0] @first))
          Standard\assert(geo\rtree_insert(tree @bmin[0] @bmax[0] @second))
          Standard\assert(geo\rtree_count(tree) = 2)
          geo\rtree_search(tree @qmin[0] @qmax[0] RtreeNative\collectMatchedIds() @result[0])
          Standard\assert(result[0] = 1 && result[1] = 7)
          geo\rtree_free(tree)
          Standard\puts("R-tree: 2 objects; query matched ID 7")
          return: 0
  ```

  В дереве два объекта, запрос возвращает один объект с идентификатором 7. Дерево хранит указатели на данные, поэтому локальные идентификаторы живут до его освобождения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_rectangle_search.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_rectangle_search.lm3&lang=ru&ref=main#line-1)

- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5216)

  **Форма вызова [`SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5216):**

  ```lm2
  geo\shapelib\SHPCheckBoundsOverlap(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <a id="worked-capi_37a064636768b6f6"></a>
  **Пример на LMX · `SHPCheckBoundsOverlap`**

  Сверим ответ `SHPCheckBoundsOverlap` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := geo\shapelib\SHPCheckBoundsOverlap(inputDoublePtr1 inputDoublePtr2 inputDoublePtr3 inputDoublePtr4 inputInt5)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [shptree.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-240)

  Источник: [shapefil.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-374) · [Адаптер LMX: geo.lm2:5203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5203) · [shptree.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-240)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_37a064636768b6f6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:374 (shapelib: SHPCheckBoundsOverlap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-374) · [Адаптер LMX: geo.lm2:5203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5203)

<a id="purpose-shapes"></a>
## Фигуры и границы

Операции сетки работают с индексами ячеек и их границами; операции shapefile — с объектами геометрии и открытыми файлами. Созданный объект и открытый файл имеют отдельные операции освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `h3`, `origin`, `destination`, `edge` | Индексы H3-ячеек либо направленного ребра между ними. |
| `polygon`, `geoPolygon`, `gp`, `res` | Многоугольник с координатами в радианах и разрешение H3 от 0 до 15. |
| `out`, `gb`, `originDestination`, `edges`, `size` | Места для результата: границы, пары ячеек, рёбра или число необходимых элементов. |
| `h3Set`, `numHexes` | Массив ячеек и число элементов при восстановлении границы набора. |

- [`geo\cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3081)

  **Фрагмент исходного примера:**

  ```c
  }
  printf("The index is: %" PRIx64 "\n", indexed);

  // Get the vertices of the H3 index.
  CellBoundary boundary;
  if (cellToBoundary(indexed, &boundary) != E_SUCCESS) {
      printf("Failed\n");
      return 1;
  }
  // Indexes can have different number of vertices under some cases,
  // which is why boundary.numVerts is needed.
  for (int v = 0; v < boundary.numVerts; v++) {
      printf("Boundary vertex #%d: %lf, %lf\n", v,
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3081):**

  ```lm2
  geo\h3\cellToBoundary(input_h3 input_gp)
  ```

  **Реализация C:** [h3Index.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1211)

  Источник: [h3api.h.in:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-251) · [Адаптер LMX: geo.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3074) · [index.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=ru#line-40)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_8a2a8688257b6f2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:251 (h3: cellToBoundary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-251) · [Адаптер LMX: geo.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3074)

- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2828)

  **Фрагмент исходного примера:**

  ```c
  int main(int argc, char *argv[]) {
      H3Index origin = 0x8a2a1072b59ffffL;
      H3Index destination = 0x8a2a1072b597fffL;  // north of the origin

      H3Index edge;
      cellsToDirectedEdge(origin, destination, &edge);
      printf("The edge is %" PRIx64 "\n", edge);

      CellBoundary boundary;
      directedEdgeToBoundary(edge, &boundary);
      for (int v = 0; v < boundary.numVerts; v++) {
          printf("Edge vertex #%d: %lf, %lf\n", v,
                 radsToDegs(boundary.verts[v].lat),
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2828):**

  ```lm2
  geo\h3\cellsToDirectedEdge(input_origin input_destination input_out)
  ```

  **Реализация C:** [directedEdge.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-132)

  Источник: [h3api.h.in:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-709) · [Адаптер LMX: geo.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2819) · [edge.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_bba38623cb312db4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:709 (h3: cellsToDirectedEdge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-709) · [Адаптер LMX: geo.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2819)

- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3521)

  **Форма вызова [`cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3521):**

  ```lm2
  geo\h3\cellsToLinkedMultiPolygon(input_h3Set input_numHexes input_out)
  ```

  **Реализация C:** [algos.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-1193)

  Источник: [h3api.h.in:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-343) · [Адаптер LMX: geo.lm2:3512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3512)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_753a9c285912854e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:343 (h3: cellsToLinkedMultiPolygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-343) · [Адаптер LMX: geo.lm2:3512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3512)

- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3583)

  **Форма вызова [`destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3583):**

  ```lm2
  geo\h3\destroyLinkedMultiPolygon(input_polygon)
  ```

  **Реализация C:** [linkedGeo.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlinkedGeo.c&lang=ru#line-112)

  Источник: [h3api.h.in:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-348) · [Адаптер LMX: geo.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3578)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_9ee9eb243831f7d9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:348 (h3: destroyLinkedMultiPolygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-348) · [Адаптер LMX: geo.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3578)

- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3070)

  **Фрагмент исходного примера:**

  ```c
  H3Index edge;
  cellsToDirectedEdge(origin, destination, &edge);
  printf("The edge is %" PRIx64 "\n", edge);

  CellBoundary boundary;
  directedEdgeToBoundary(edge, &boundary);
  for (int v = 0; v < boundary.numVerts; v++) {
      printf("Edge vertex #%d: %lf, %lf\n", v,
             radsToDegs(boundary.verts[v].lat),
             radsToDegs(boundary.verts[v].lng));
  }
  // Output:
  // The edge is 16a2a1072b59ffff
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3070):**

  ```lm2
  geo\h3\directedEdgeToBoundary(input_edge input_gb)
  ```

  **Реализация C:** [directedEdge.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-258)

  Источник: [h3api.h.in:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-770) · [Адаптер LMX: geo.lm2:3063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3063) · [edge.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=ru#line-34)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_39b7c8592f8646ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:770 (h3: directedEdgeToBoundary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-770) · [Адаптер LMX: geo.lm2:3063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3063)

- [`geo\directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3094)

  **Форма вызова [`directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3094):**

  ```lm2
  geo\h3\directedEdgeToCells(input_edge input_originDestination)
  ```

  **Реализация C:** [directedEdge.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-214)

  Источник: [h3api.h.in:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-750) · [Адаптер LMX: geo.lm2:3086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3086)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_221d20f1c61f282c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:750 (h3: directedEdgeToCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-750) · [Адаптер LMX: geo.lm2:3086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3086)

- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3105)

  **Форма вызова [`getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3105):**

  ```lm2
  geo\h3\getDirectedEdgeDestination(input_edge input_out)
  ```

  **Реализация C:** [directedEdge.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-172)

  Источник: [h3api.h.in:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-739) · [Адаптер LMX: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3098)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_50729cf5a7c770b4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:739 (h3: getDirectedEdgeDestination)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-739) · [Адаптер LMX: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3098)

- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3111)

  **Форма вызова [`getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3111):**

  ```lm2
  geo\h3\getDirectedEdgeOrigin(input_edge input_out)
  ```

  **Реализация C:** [directedEdge.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-156)

  Источник: [h3api.h.in:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-729) · [Адаптер LMX: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3098)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_b0cec00ece02e716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:729 (h3: getDirectedEdgeOrigin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-729) · [Адаптер LMX: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3098)

- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3595)

  **Форма вызова [`greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3595):**

  ```lm2
  geo\h3\greatCircleDistanceKm(input_a input_b)
  ```

  **Реализация C:** [latLng.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-199)

  Источник: [h3api.h.in:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-377) · [Адаптер LMX: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3588)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_76877a60f679d8ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:377 (h3: greatCircleDistanceKm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-377) · [Адаптер LMX: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3588)

- [`geo\greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3601)

  **Форма вызова [`greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3601):**

  ```lm2
  geo\h3\greatCircleDistanceM(input_a input_b)
  ```

  **Реализация C:** [latLng.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-211)

  Источник: [h3api.h.in:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-381) · [Адаптер LMX: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3588)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_23d24954330c976f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:381 (h3: greatCircleDistanceM)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-381) · [Адаптер LMX: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3588)

- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3607)

  **Форма вызова [`greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3607):**

  ```lm2
  geo\h3\greatCircleDistanceRads(input_a input_b)
  ```

  **Реализация C:** [latLng.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-171)

  Источник: [h3api.h.in:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-372) · [Адаптер LMX: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3588)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_bee0d31ea285f2ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:372 (h3: greatCircleDistanceRads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-372) · [Адаптер LMX: geo.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3588)

- [`geo\isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2732)

  **Форма вызова [`isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2732):**

  ```lm2
  geo\h3\isValidDirectedEdge(input_edge)
  ```

  **Реализация C:** [directedEdge.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-189)

  Источник: [h3api.h.in:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-719) · [Адаптер LMX: geo.lm2:2727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2727)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_ca90ebd573a554e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:719 (h3: isValidDirectedEdge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-719) · [Адаптер LMX: geo.lm2:2727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2727)

- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3455)

  **Форма вызова [`maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3455):**

  ```lm2
  geo\h3\maxPolygonToCellsSize(input_geoPolygon input_res input_flags input_out)
  ```

  <a id="worked-capi_184917989a2e6a8e"></a>
  **Пример на LMX · `maxPolygonToCellsSize`**

  Соберём входные данные для `maxPolygonToCellsSize` в одном описании метода.

  ```lm2
  ReadMaxPolygonToCellsSize:
      const: @geo\h3\GeoPolygon: geoPolygon
      int: res
      uint32_t: flags
      @int64_t: givenOut
      return: geo\h3\H3Error
      run:
          return: geo\h3\maxPolygonToCellsSize(geoPolygon res flags givenOut)
  ```

  При вызове `run` получим значение типа `H3Error`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [algos.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-880)

  Источник: [h3api.h.in:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-313) · [Адаптер LMX: geo.lm2:3443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3443)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_184917989a2e6a8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:313 (h3: maxPolygonToCellsSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-313) · [Адаптер LMX: geo.lm2:3443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3443)

- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3471)

  **Форма вызова [`maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3471):**

  ```lm2
  geo\h3\maxPolygonToCellsSizeExperimental(input_polygon input_res input_flags input_out)
  ```

  **Реализация C:** [polyfill.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=ru#line-732)

  Источник: [h3api.h.in:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-329) · [Адаптер LMX: geo.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3459)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_c219833ef68684a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:329 (h3: maxPolygonToCellsSizeExperimental)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-329) · [Адаптер LMX: geo.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3459)

- [`geo\originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3128)

  **Форма вызова [`originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3128):**

  ```lm2
  geo\h3\originToDirectedEdges(input_origin input_edges)
  ```

  **Реализация C:** [directedEdge.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-234)

  Источник: [h3api.h.in:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-761) · [Адаптер LMX: geo.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3121)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_e0a76693bbd8bf53).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:761 (h3: originToDirectedEdges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-761) · [Адаптер LMX: geo.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3121)

- [`geo\polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L3438)

  **Форма вызова [`polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L3438):**

  ```lm2
  geo\h3\polygonToCells(input_geoPolygon input_res input_flags input_out)
  ```

  **Реализация C:** [algos.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-1004)

  Источник: [h3api.h.in:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-318) · [Адаптер LMX: geo.lm2:3426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3426)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_e050cc2764f77753).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:318 (h3: polygonToCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-318) · [Адаптер LMX: geo.lm2:3426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3426)

- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3421)

  **Форма вызова [`polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3421):**

  ```lm2
  geo\h3\polygonToCellsExperimental(input_polygon input_res input_flags input_size input_out)
  ```

  **Реализация C:** [polyfill.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=ru#line-700)

  Источник: [h3api.h.in:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-333) · [Адаптер LMX: geo.lm2:3407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3407)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_1db77bd830cba99e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:333 (h3: polygonToCellsExperimental)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-333) · [Адаптер LMX: geo.lm2:3407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3407)

- [`geo\reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3117)

  **Форма вызова [`reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3117):**

  ```lm2
  geo\h3\reverseDirectedEdge(input_edge input_out)
  ```

  **Реализация C:** [directedEdge.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-301)

  Источник: [h3api.h.in:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-780) · [Адаптер LMX: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3098)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_fc3faceedced63bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:780 (h3: reverseDirectedEdge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-780) · [Адаптер LMX: geo.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3098)

- [`geo\rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4307)

  rtree_rect возвращает MBR.

  **Форма вызова [`rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4307):**

  ```lm2
  geo\rtree\rtree_rect(input_tr input_min input_max)
  ```

  **Реализация C:** [rtree.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-801)

  Источник: [rtree.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-101) · [Адаптер LMX: geo.lm2:4298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4298) · [rtree.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-102) · [Адаптер LMX: geo.lm2:4298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4298)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_2c0a805aa5987e82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:102 (rtree: rtree_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-102) · [Адаптер LMX: geo.lm2:4298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4298)

<a id="purpose-mesh"></a>
## Вершины ячеек сетки

| Аргументы | Назначение и использование |
| --- | --- |
| `origin`, `vertexNum` | Индекс ячейки H3 и локальный номер её вершины. |
| `vertex`, `edge`, `v1`, `v2` | Индекс вершины/ребра или номера вершин при переходе между представлениями. |
| `out`, `vertexes` | Место для индекса вершины или массива вершин ячейки. |

- [`geo\cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L2985)

  **Форма вызова [`cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L2985):**

  ```lm2
  geo\h3\cellToVertex(input_origin input_vertexNum input_out)
  ```

  **Реализация C:** [vertex.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-213)

  Источник: [h3api.h.in:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-788) · [Адаптер LMX: geo.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2976)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_3afc2e979db3e655).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:788 (h3: cellToVertex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-788) · [Адаптер LMX: geo.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2976)

- [`geo\cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3139)

  **Форма вызова [`cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3139):**

  ```lm2
  geo\h3\cellToVertexes(input_origin input_vertexes)
  ```

  **Реализация C:** [vertex.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-301)

  Источник: [h3api.h.in:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-797) · [Адаптер LMX: geo.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3132)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_64e6a615579121e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:797 (h3: cellToVertexes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-797) · [Адаптер LMX: geo.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3132)

- [`geo\edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3153)

  **Форма вызова [`edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3153):**

  ```lm2
  geo\h3\edgeToVertexes(input_edge input_v1 input_v2)
  ```

  **Реализация C:** [vertex.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-327)

  Источник: [h3api.h.in:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-806) · [Адаптер LMX: geo.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3144)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_72b0185b62bb82c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:806 (h3: edgeToVertexes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-806) · [Адаптер LMX: geo.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3144)

- [`geo\isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L2775)

  **Форма вызова [`isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L2775):**

  ```lm2
  geo\h3\isValidVertex(input_vertex)
  ```

  <a id="worked-capi_503af3039c6f7c7a"></a>
  **Пример на LMX · `isValidVertex`**

  Сверим ответ `isValidVertex` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := geo\h3\isValidVertex(vertex)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [vertex.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-396)

  Источник: [h3api.h.in:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-823) · [Адаптер LMX: geo.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2770)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_503af3039c6f7c7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:823 (h3: isValidVertex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-823) · [Адаптер LMX: geo.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2770)

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Площадь, длина и расстояние вычисляются в системе единиц выбранного представления. Для геодезических линий форма Земли задаётся параметрами эллипсоида.

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `h3`, `edge`, `origin` | Ячейка, ребро или начальная ячейка H3, для которых вычисляется характеристика. |
| `res` | Разрешение H3 0–15 для средней площади/длины. |
| `k` | Радиус окрестности в числе шагов по сетке, а не физических единицах. |
| `out`, `length`, `distance`, `distances` | Места для результата; суффикс Km/M/Rads определяет единицы, площади используют их квадрат, grid-distance — число шагов. |

- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L3357)

  **Форма вызова [`getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L3357):**

  ```lm2
  geo\h3\getHexagonEdgeLengthAvgM(input_res input_out)
  ```

  <a id="worked-capi_aea13d36c02cf902"></a>
  **Пример на LMX · `getHexagonEdgeLengthAvgM`**

  Соберём входные данные для `getHexagonEdgeLengthAvgM` в одном описании метода.

  ```lm2
  ReadGetHexagonEdgeLengthAvgM:
      int: res
      @double: givenOut
      return: geo\h3\H3Error
      run:
          return: geo\h3\getHexagonEdgeLengthAvgM(res givenOut)
  ```

  При вызове `run` получим значение типа `H3Error`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [latLng.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-266)

  Источник: [h3api.h.in:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-419) · [Адаптер LMX: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3332)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_aea13d36c02cf902).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:419 (h3: getHexagonEdgeLengthAvgM)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-419) · [Адаптер LMX: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3332)

- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L3351)

  **Форма вызова [`getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L3351):**

  ```lm2
  geo\h3\getHexagonEdgeLengthAvgKm(input_res input_out)
  ```

  **Реализация C:** [latLng.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-253)

  Источник: [h3api.h.in:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-416) · [Адаптер LMX: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3332)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_0ef3b135ec9247be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:416 (h3: getHexagonEdgeLengthAvgKm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-416) · [Адаптер LMX: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3332)

- [`geo\edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3230)

  **Форма вызова [`edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3230):**

  ```lm2
  geo\h3\edgeLengthRads(input_edge input_length)
  ```

  **Реализация C:** [latLng.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-294)

  Источник: [h3api.h.in:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-427) · [Адаптер LMX: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3211)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_7a345aaa22f0f387).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:427 (h3: edgeLengthRads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-427) · [Адаптер LMX: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3211)

- [`geo\edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3224)

  **Форма вызова [`edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3224):**

  ```lm2
  geo\h3\edgeLengthM(input_edge input_length)
  ```

  **Реализация C:** [latLng.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-331)

  Источник: [h3api.h.in:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-433) · [Адаптер LMX: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3211)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_54ac056232976556).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:433 (h3: edgeLengthM)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-433) · [Адаптер LMX: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3211)

- [`geo\edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3218)

  **Форма вызова [`edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3218):**

  ```lm2
  geo\h3\edgeLengthKm(input_edge input_length)
  ```

  **Реализация C:** [latLng.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-318)

  Источник: [h3api.h.in:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-430) · [Адаптер LMX: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3211)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_125de1f9af5be43f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:430 (h3: edgeLengthKm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-430) · [Адаптер LMX: geo.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3211)

- [`geo\cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3241)

  **Форма вызова [`cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3241):**

  ```lm2
  geo\h3\cellAreaKm2(input_h input_out)
  ```

  **Реализация C:** [area.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-210)

  Источник: [h3api.h.in:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-405) · [Адаптер LMX: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3234)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_3e51d32ced145ca7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:405 (h3: cellAreaKm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-405) · [Адаптер LMX: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3234)

- [`geo\cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3247)

  **Форма вызова [`cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3247):**

  ```lm2
  geo\h3\cellAreaM2(input_h input_out)
  ```

  **Реализация C:** [area.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-225)

  Источник: [h3api.h.in:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-408) · [Адаптер LMX: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3234)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_333076c0a581afb8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:408 (h3: cellAreaM2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-408) · [Адаптер LMX: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3234)

- [`geo\cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3253)

  **Форма вызова [`cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3253):**

  ```lm2
  geo\h3\cellAreaRads2(input_h input_out)
  ```

  **Реализация C:** [area.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-120)

  Источник: [h3api.h.in:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-401) · [Адаптер LMX: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3234)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2103ceac69c8bbee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:401 (h3: cellAreaRads2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-401) · [Адаптер LMX: geo.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3234)

- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L3339)

  **Форма вызова [`getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L3339):**

  ```lm2
  geo\h3\getHexagonAreaAvgKm2(input_res input_out)
  ```

  **Реализация C:** [latLng.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-223)

  Источник: [h3api.h.in:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-390) · [Адаптер LMX: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3332)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_8ab747714572200e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:390 (h3: getHexagonAreaAvgKm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-390) · [Адаптер LMX: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3332)

- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L3345)

  **Форма вызова [`getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L3345):**

  ```lm2
  geo\h3\getHexagonAreaAvgM2(input_res input_out)
  ```

  **Реализация C:** [latLng.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-238)

  Источник: [h3api.h.in:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-393) · [Адаптер LMX: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3332)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_89ee8c7c1488fff2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:393 (h3: getHexagonAreaAvgM2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-393) · [Адаптер LMX: geo.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3332)

- [`geo\gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3001)

  **Форма вызова [`gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3001):**

  ```lm2
  geo\h3\gridDiskDistances(input_origin input_k input_out input_distances)
  ```

  **Реализация C:** [algos.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-222)

  Источник: [h3api.h.in:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-290) · [Адаптер LMX: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2990)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_df231f6cd707e666).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:290 (h3: gridDiskDistances)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-290) · [Адаптер LMX: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2990)

- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3009)

  **Форма вызова [`gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3009):**

  ```lm2
  geo\h3\gridDiskDistancesSafe(input_origin input_k input_out input_distances)
  ```

  **Реализация C:** [algos.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-328)

  Источник: [h3api.h.in:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-273) · [Адаптер LMX: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2990)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_b1ac80c3058d483a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:273 (h3: gridDiskDistancesSafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-273) · [Адаптер LMX: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2990)

- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3017)

  **Форма вызова [`gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3017):**

  ```lm2
  geo\h3\gridDiskDistancesUnsafe(input_origin input_k input_out input_distances)
  ```

  **Реализация C:** [algos.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-671)

  Источник: [h3api.h.in:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-267) · [Адаптер LMX: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2990)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2f19d7530c33aa03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:267 (h3: gridDiskDistancesUnsafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-267) · [Адаптер LMX: geo.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2990)

- [`geo\gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L2869)

  **Фрагмент исходного примера:**

  ```c
  LatLng geoHQ2 = {0};
  cellToLatLng(h3HQ1, &geoHQ1);
  cellToLatLng(h3HQ2, &geoHQ2);

  int64_t distance = 0;
  assert(gridDistance(h3HQ1, h3HQ2, &distance) == E_SUCCESS);

  printf(
      "origin: (%lf, %lf)\n"
      "destination: (%lf, %lf)\n"
      "grid distance: %" PRId64
      "\n"
      "distance in km: %lfkm\n",
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L2869):**

  ```lm2
  geo\h3\gridDistance(input_origin input_h3 input_distance)
  ```

  **Реализация C:** [localij.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-597)

  Источник: [h3api.h.in:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-831) · [Адаптер LMX: geo.lm2:2860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2860) · [distance.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fdistance.c&lang=ru#line-65)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_5baf05c450c4bb59).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:831 (h3: gridDistance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-831) · [Адаптер LMX: geo.lm2:2860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2860)

<a id="purpose-support"></a>
## Файлы, пространственный индекс и данные сетки


<a id="family-index"></a>
### Пространственный индекс

| Аргументы | Назначение и использование |
| --- | --- |
| `tr` | Изменяемое R-tree. |
| `min`, `max` | Границы объекта по осям; число координат соответствует размерности дерева. |
| `data` | Пользовательские данные элемента, связываемые с его границами. |
| `iter`, `compare`, `clone`, `free`, `udata` | Callback обхода, сравнения, копирования и освобождения элементов с пользовательскими данными. |

- [`geo\rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4357)

  rtree_clone мгновенно копирует btree.

  **Форма вызова [`rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4357):**

  ```lm2
  geo\rtree\rtree_clone(input_tr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта операция использует затенение/копирование при записи.

  </details>

  **Реализация C:** [rtree.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-792)

  Источник: [rtree.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-25) · [Адаптер LMX: geo.lm2:4351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4351) · [rtree.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-28) · [Адаптер LMX: geo.lm2:4351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4351)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_e17f29fd21dfb122).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:28 (rtree: rtree_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-28) · [Адаптер LMX: geo.lm2:4351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4351)

- [`geo\rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4346)

  rtree_count возвращает количество элементов в дереве.

  **Форма вызова [`rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4346):**

  ```lm2
  geo\rtree\rtree_count(input_tr)
  ```

  **Реализация C:** [rtree.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-627)

  Источник: [rtree.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-77) · [Адаптер LMX: geo.lm2:4339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4339) · [rtree.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-78) · [Адаптер LMX: geo.lm2:4339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4339)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_d9aef1298360f406).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:78 (rtree: rtree_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-78) · [Адаптер LMX: geo.lm2:4339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4339)

- [`geo\rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4272)

  rtree_delete удаляет элемент из дерева.

  **Форма вызова [`rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4272):**

  ```lm2
  geo\rtree\rtree_delete(input_tr input_min input_max input_data)
  ```

  <a id="worked-capi_7a3095ca44af00de"></a>
  **Пример на LMX · `rtree_delete`**

  Сохраним ответ `rtree_delete` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := geo\rtree\rtree_delete(tr min max data)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом в дереве выполняется поиск элемента, содержащегося в предоставленном прямоугольнике, и выполняется двоичное сравнение его данных с предоставленными данными. Первый найденный элемент удаляется.

  Возвращает false, если системе не хватает memory.

  </details>

  **Реализация C:** [rtree.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-778)

  Источник: [rtree.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-80) · [Адаптер LMX: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4259) · [rtree.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-87) · [Адаптер LMX: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4259)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_7a3095ca44af00de).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:87 (rtree: rtree_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-87) · [Адаптер LMX: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4259)

- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4254)

  rtree_delete_with_comparator удаляет элемент из дерева. При этом в дереве выполняется поиск элемента, содержащегося в предоставленном прямоугольнике, и выполняется сравнение его данных с предоставленными данными с помощью function сравнения. Первый найденный элемент удаляется.

  **Форма вызова [`rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4254):**

  ```lm2
  geo\rtree\rtree_delete_with_comparator(input_tr input_min input_max input_data input_compare input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает false, если системе не хватает memory.

  </details>

  **Реализация C:** [rtree.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-784)

  Источник: [rtree.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-89) · [Адаптер LMX: geo.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4234) · [rtree.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-95) · [Адаптер LMX: geo.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4234)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_884a07bfa7f092bb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:95 (rtree: rtree_delete_with_comparator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-95) · [Адаптер LMX: geo.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4234)

- [`geo\rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4366)

  rtree_free освобождает rtree

  **Форма вызова [`rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4366):**

  ```lm2
  geo\rtree\rtree_free(input_tr)
  ```

  **Реализация C:** [rtree.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-544)

  Источник: [rtree.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-22) · [Адаптер LMX: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4361) · [rtree.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-23) · [Адаптер LMX: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4361)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_249f3d97d609fe05).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:23 (rtree: rtree_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-23) · [Адаптер LMX: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4361)

- [`geo\rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4281)

  rtree_insert вставляет элемент в дерево.

  **Форма вызова [`rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4281):**

  ```lm2
  geo\rtree\rtree_insert(input_tr input_min input_max input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта операция выполняет копию данных, на которые указывают второй и третий argument. R-дерево ожидает прямоугольник, который представляет собой два array двойных значений. Первые значения N соответствуют минимальному углу прямоугольника, а следующие значения N — максимальному углу прямоугольника, где N — количество измерений.

  При вставке точек максимальные координаты не являются обязательными (устанавливаются на NULL).

  Возвращает false, если системе не хватает memory.

  </details>

  **Реализация C:** [rtree.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-482)

  Источник: [rtree.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-48) · [Адаптер LMX: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4259) · [rtree.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-59) · [Адаптер LMX: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4259)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_4d096ee227d83779).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:59 (rtree: rtree_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-59) · [Адаптер LMX: geo.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4259)

- [`geo\rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4334)

  rtree_new возвращает новое дерево.

  **Форма вызова [`rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4334):**

  ```lm2
  geo\rtree\rtree_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает NULL, если в системе недостаточно memory.

  </details>

  **Реализация C:** [rtree.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-470)

  Источник: [rtree.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-11) · [Адаптер LMX: geo.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4328) · [rtree.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-14) · [Адаптер LMX: geo.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4328)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_ccc9036738a89c4a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:14 (rtree: rtree_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-14) · [Адаптер LMX: geo.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4328)

- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4193)

  rtree_new возвращает новое дерево с использованием специального allocator.

  **Форма вызова [`rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4193):**

  ```lm2
  geo\rtree\rtree_new_with_allocator(input_malloc input_free)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает NULL, если в системе недостаточно memory.

  </details>

  **Реализация C:** [rtree.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-457)

  Источник: [rtree.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-17) · [Адаптер LMX: geo.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4185) · [rtree.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-20) · [Адаптер LMX: geo.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4185)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_5fe0027fb179e342).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:20 (rtree: rtree_new_with_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-20) · [Адаптер LMX: geo.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4185)

- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4372)

  устарел

  **Форма вызова [`rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4372):**

  ```lm2
  geo\rtree\rtree_opt_relaxed_atomics(input_tr)
  ```

  **Реализация C:** [rtree.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-809)

  Источник: [rtree.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-808) · [rtree.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-105) · [Адаптер LMX: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4361)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_2a90151301899328).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:106 (rtree: rtree_opt_relaxed_atomics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4361)

- [`geo\rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4229)

  rtree_scan перебирает каждый элемент в дереве.

  **Форма вызова [`rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4229):**

  ```lm2
  geo\rtree\rtree_scan(input_tr input_iter input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возврат false из iter остановит сканирование.

  </details>

  **Реализация C:** [rtree.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-617)

  Источник: [rtree.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-70) · [Адаптер LMX: geo.lm2:4218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4218) · [rtree.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-73) · [Адаптер LMX: geo.lm2:4218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4218)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_06279c98eef81c4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:73 (rtree: rtree_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-73) · [Адаптер LMX: geo.lm2:4218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4218)

- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4324)

  rtree_set_item_callbacks устанавливает клон элемента и бесплатные callback, которые будут вызываться внутри rtree при вставке и удалении элементов.

  **Форма вызова [`rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4324):**

  ```lm2
  geo\rtree\rtree_set_item_callbacks(input_tr input_clone input_free)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти callback не являются обязательными, но могут потребоваться программам, которым требуется поддержка копирования при записи с помощью function rtree_clone.

  function клонирования должна возвращать true, если клонирование удалось, или false, если в системе недостаточно memory.

  </details>

  **Реализация C:** [rtree.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-474)

  Источник: [rtree.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-30) · [Адаптер LMX: geo.lm2:4312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4312) · [rtree.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-38) · [Адаптер LMX: geo.lm2:4312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4312)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_28d05c0f42570c11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:38 (rtree: rtree_set_item_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-38) · [Адаптер LMX: geo.lm2:4312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4312)

- [`geo\rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4293)

  rtree_set_udata устанавливает пользовательские данные.

  **Форма вызова [`rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4293):**

  ```lm2
  geo\rtree\rtree_set_udata(input_tr input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать один раз после rtree_new() и использовать только для callback элементов, как определено в rtree_set_item_callbacks().

  </details>

  **Реализация C:** [rtree.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-131)

  Источник: [rtree.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-42) · [Адаптер LMX: geo.lm2:4286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4286) · [rtree.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-46) · [Адаптер LMX: geo.lm2:4286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4286)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_12f5649112263d49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Исходник C: rtree.h:46 (rtree: rtree_set_udata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-46) · [Адаптер LMX: geo.lm2:4286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4286)

<a id="example-capi_d9aef1298360f406"></a>
#### Пример на LMX · `rtree_count`

В пространственный индекс внесены два непересекающихся прямоугольника, от (0, 0) до (1, 1) и от (2, 2) до (3, 3). Узнаем размер индекса.

```lm2
IndexedObjects:
    const: @geo\rtree\struct_rtree: tree
    return: size_t
    run:
        return: geo\rtree\rtree_count(tree)
```

Счётчик равен 2. Он учитывает оба объекта независимо от площади каждого.

[`rtree_count`](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_d9aef1298360f406) · [Исходные данные](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2#L61)

**Практические примеры**

- [Поиск объектов в прямоугольнике](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#scenario-more_science_rectangle_search)

<a id="family-attributes"></a>
### Таблицы атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `hDBF`, `psDBF` | Открытая DBF-таблица атрибутов. |
| `iShape`, `hEntity`, `iField` | Индекс записи и индекс поля, начиная с нуля. |
| `pszFieldName`, `eType`, `chType`, `nWidth`, `nDecimals` | Имя и тип поля, ширина записи и число десятичных знаков. |
| `pValue`, `bIsDeleted`, `panMap` | Значение поля, признак удалённой записи и перестановка полей. |
| `pszDBFFile`, `pszFilename`, `pszAccess`, `pszCodePage`, `psHooks` | Файл, режим доступа, кодовая страница и callback файлового ввода-вывода. |

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L4877)

  **Форма вызова [`DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L4877):**

  ```lm2
  geo\shapelib\DBFWriteAttributeDirectly(input_psDBF input_hEntity input_iField input_pValue)
  ```

  **Реализация C:** [dbfopen.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1516)

  Источник: [shapefil.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-556) · [Адаптер LMX: geo.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4866)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5972e37d939055b3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:556 (shapelib: DBFWriteAttributeDirectly)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-556) · [Адаптер LMX: geo.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4866)

- [`geo\DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L4988)

  **Форма вызова [`DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L4988):**

  ```lm2
  geo\shapelib\DBFCloneEmpty(input_psDBF input_pszFilename)
  ```

  **Реализация C:** [dbfopen.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1747)

  Источник: [shapefil.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-566) · [Адаптер LMX: geo.lm2:4981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4981)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_118b2ecd01496d0c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:566 (shapelib: DBFCloneEmpty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-566) · [Адаптер LMX: geo.lm2:4981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4981)

- [`geo\DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L4683)

  **Фрагмент исходного примера:**

  ```c
  if (i < argc - 2 && strcmp(argv[i], "-s") == 0)
  {
      const char *field = argv[i + 1];
      const int width = atoi(argv[i + 2]);
      const int decimals = 0;
      if (DBFAddField(hDBF, field, FTString, width, decimals) == -1)
      {
          printf("DBFAddField(%s,FTString,%d,0) failed.\n", field, width);
          DBFClose(hDBF);
          return 4;
      }
      i += 2;
  }
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L4683):**

  ```lm2
  geo\shapelib\DBFAddField(input_hDBF input_pszFieldName input_eType input_nWidth input_nDecimals)
  ```

  **Реализация C:** [dbfopen.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-786)

  Источник: [shapefil.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-505) · [Адаптер LMX: geo.lm2:4670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4670) · [dbfcreate.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfcreate.c&lang=ru#line-48)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e62ed04d199d72a8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:505 (shapelib: DBFAddField)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-505) · [Адаптер LMX: geo.lm2:4670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4670)

- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4701)

  **Форма вызова [`DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4701):**

  ```lm2
  geo\shapelib\DBFAddNativeFieldType(input_hDBF input_pszFieldName input_chType input_nWidth input_nDecimals)
  ```

  **Реализация C:** [dbfopen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-831)

  Источник: [shapefil.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4688)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_6311a53e49a54560).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:508 (shapelib: DBFAddNativeFieldType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4688)

- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L4755)

  **Форма вызова [`DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L4755):**

  ```lm2
  geo\shapelib\DBFAlterFieldDefn(input_psDBF input_iField input_pszFieldName input_chType input_nWidth input_nDecimals)
  ```

  **Реализация C:** [dbfopen.c:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2191)

  Источник: [shapefil.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:4740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4740)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f2143ce33fd2ba06).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:516 (shapelib: DBFAlterFieldDefn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:4740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4740)

- [`geo\DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L4498)

  **Фрагмент исходного примера:**

  ```c
  // Do we have the correct number of arguments?
  if (DBFGetFieldCount(hDBF) != argc - 2)
  {
      printf("Got %d fields, but require %d\n", argc - 2,
             DBFGetFieldCount(hDBF));
      DBFClose(hDBF);
      return 3;
  }

  const int iRecord = DBFGetRecordCount(hDBF);

  SHPDate date;
  char boolean;
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L4498):**

  ```lm2
  geo\shapelib\DBFClose(input_hDBF)
  ```

  **Реализация C:** [dbfopen.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-594)

  Источник: [shapefil.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-569) · [Адаптер LMX: geo.lm2:4494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4494) · [dbfadd.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-41)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_69b74a21db160888).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:569 (shapelib: DBFClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-569) · [Адаптер LMX: geo.lm2:4494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4494)

- [`geo\DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L4653)

  **Фрагмент исходного примера:**

  ```c
             "[-l field_name]]...\n");
      return 1;
  }

  // Create the database.
  DBFHandle hDBF = DBFCreate(argv[1]);
  if (hDBF == NULL)
  {
      printf("DBFCreate(%s) failed.\n", argv[1]);
      return 2;
  }

  // Loop over the field definitions adding new fields.
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L4653):**

  ```lm2
  geo\shapelib\DBFCreate(input_pszDBFFile)
  ```

  **Реализация C:** [dbfopen.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-643)

  Источник: [shapefil.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4648) · [dbfcreate.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfcreate.c&lang=ru#line-33)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_43432f4ea6b843f3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:496 (shapelib: DBFCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4648)

- [`geo\DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L4644)

  **Форма вызова [`DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L4644):**

  ```lm2
  geo\shapelib\DBFCreateEx(input_pszDBFFile input_pszCodePage)
  ```

  **Реализация C:** [dbfopen.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-654)

  Источник: [shapefil.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4637)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_1f800c34a0e6a274).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:497 (shapelib: DBFCreateEx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4637)

- [`geo\DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5101)

  **Форма вызова [`DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5101):**

  ```lm2
  geo\shapelib\DBFCreateLL(input_pszDBFFile input_pszCodePage input_psHooks)
  ```

  **Реализация C:** [dbfopen.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-670)

  Источник: [shapefil.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-499) · [Адаптер LMX: geo.lm2:5091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5091)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_bbbc9d39eeb277e8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:499 (shapelib: DBFCreateLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-499) · [Адаптер LMX: geo.lm2:5091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5091)

- [`geo\DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4725)

  **Форма вызова [`DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4725):**

  ```lm2
  geo\shapelib\DBFDeleteField(input_hDBF input_iField)
  ```

  **Реализация C:** [dbfopen.c:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1917)

  Источник: [shapefil.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-512) · [Адаптер LMX: geo.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4718)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e112e7e5653669c7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:512 (shapelib: DBFDeleteField)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-512) · [Адаптер LMX: geo.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4718)

- [`geo\DBFGetCodePage`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9ad92e988e9cfd97)

  **Форма вызова `DBFGetCodePage`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [dbfopen.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1904)

  Источник: [shapefil.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-573) · [Описание LMX: geospatial_shapelib.lmx:58](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_9ad92e988e9cfd97).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:573 (shapelib: DBFGetCodePage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-573) · [Описание LMX: geospatial_shapelib.lmx:58](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-58)

- [`geo\DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L4615)

  **Фрагмент исходного примера:**

  ```c
      printf("DBFOpen(%s,\"rb+\") failed.\n", argv[1]);
      return 2;
  }

  // Do we have the correct number of arguments?
  if (DBFGetFieldCount(hDBF) != argc - 2)
  {
      printf("Got %d fields, but require %d\n", argc - 2,
             DBFGetFieldCount(hDBF));
      DBFClose(hDBF);
      return 3;
  }

  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L4615):**

  ```lm2
  geo\shapelib\DBFGetFieldCount(input_psDBF)
  ```

  **Реализация C:** [dbfopen.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1304)

  Источник: [shapefil.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4610) · [dbfadd.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_cf7b23ed3f7790a9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:503 (shapelib: DBFGetFieldCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4610)

- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L4977)

  **Форма вызова [`DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L4977):**

  ```lm2
  geo\shapelib\DBFGetFieldIndex(input_psDBF input_pszFieldName)
  ```

  **Реализация C:** [dbfopen.c:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1824)

  Источник: [shapefil.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-524) · [Адаптер LMX: geo.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4970)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_d524bfcb5be7ea8c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:524 (shapelib: DBFGetFieldIndex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-524) · [Адаптер LMX: geo.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4970)

- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5043)

  **Фрагмент исходного примера:**

  ```c
  // Loop assigning the new field values.
  for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
  {
      if (strcmp(argv[i + 2], "") == 0)
          DBFWriteNULLAttribute(hDBF, iRecord, i);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
          DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
      {
          if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                          &date.day))
          {
              DBFWriteDateAttribute(hDBF, iRecord, i, &date);
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5043):**

  ```lm2
  geo\shapelib\DBFGetFieldInfo(input_psDBF input_iField input_pszFieldName input_pnWidth input_pnDecimals)
  ```

  **Реализация C:** [dbfopen.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1328)

  Источник: [shapefil.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-520) · [Адаптер LMX: geo.lm2:5030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5030) · [dbfadd.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_dd4e9e59dd08320b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:520 (shapelib: DBFGetFieldInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-520) · [Адаптер LMX: geo.lm2:5030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5030)

- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5000)

  **Фрагмент исходного примера:**

  ```c

  if (bHeader)
  {
      for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
      {
          const char chNativeType = DBFGetNativeFieldType(hDBF, i);
          const DBFFieldType eType =
              DBFGetFieldInfo(hDBF, i, szTitle, &nWidth, &nDecimals);

          const char *pszTypeName = NULL;
          if (eType == FTString)
              pszTypeName = "String";
          else if (eType == FTInteger)
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5000):**

  ```lm2
  geo\shapelib\DBFGetNativeFieldType(input_hDBF input_iField)
  ```

  **Реализация C:** [dbfopen.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1808)

  Источник: [shapefil.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-571) · [Адаптер LMX: geo.lm2:4993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4993) · [dbfdump.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-87)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_7dd94e292b6d6e8d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:571 (shapelib: DBFGetNativeFieldType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-571) · [Адаптер LMX: geo.lm2:4993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4993)

- [`geo\DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L4620)

  **Фрагмент исходного примера:**

  ```c
             DBFGetFieldCount(hDBF));
      DBFClose(hDBF);
      return 3;
  }

  const int iRecord = DBFGetRecordCount(hDBF);

  SHPDate date;
  char boolean;

  // Loop assigning the new field values.
  for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
  {
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L4620):**

  ```lm2
  geo\shapelib\DBFGetRecordCount(input_psDBF)
  ```

  <a id="worked-capi_f8c7fffdff3fb2f1"></a>
  **Пример на LMX · `DBFGetRecordCount`**

  Сравним результат `DBFGetRecordCount` с порогом 16, включая саму границу.

  ```lm2
  int: measured := geo\shapelib\DBFGetRecordCount(psDBF)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [dbfopen.c:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1315)

  Источник: [shapefil.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-504) · [Адаптер LMX: geo.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4610) · [dbfadd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f8c7fffdff3fb2f1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:504 (shapelib: DBFGetRecordCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-504) · [Адаптер LMX: geo.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4610)

- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L5025)

  **Фрагмент исходного примера:**

  ```c
  /*      Print the record according to the type and formatting           */
  /*      information implicit in the DBF field description.              */
  /* -------------------------------------------------------------------- */
  if (!bRaw)
  {
      if (DBFIsAttributeNULL(hDBF, iRecord, i))
      {
          if (eType == FTString)
              sprintf(szFormat, "%%-%ds", nWidth);
          else
              sprintf(szFormat, "%%%ds", nWidth);

          printf(szFormat, "(NULL)");
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L5025):**

  ```lm2
  geo\shapelib\DBFIsAttributeNULL(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1286)

  Источник: [shapefil.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-537) · [Адаптер LMX: geo.lm2:5016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5016) · [dbfdump.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_1cd9ebcaca83029b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:537 (shapelib: DBFIsAttributeNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-537) · [Адаптер LMX: geo.lm2:5016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5016)

- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L5011)

  **Фрагмент исходного примера:**

  ```c
          }

          fflush(stdout);
      }

      if (DBFIsRecordDeleted(hDBF, iRecord))
          printf("(DELETED)");

      printf("\n");
  }

  DBFClose(hDBF);
  free(panWidth);
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L5011):**

  ```lm2
  geo\shapelib\DBFIsRecordDeleted(input_psDBF input_iShape)
  ```

  **Реализация C:** [dbfopen.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1845)

  Источник: [shapefil.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-562) · [Адаптер LMX: geo.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5004) · [dbfdump.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_19f0b0ac9cd76dc8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:562 (shapelib: DBFIsRecordDeleted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-562) · [Адаптер LMX: geo.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5004)

- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4829)

  **Форма вызова [`DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4829):**

  ```lm2
  geo\shapelib\DBFMarkRecordDeleted(input_psDBF input_iShape input_bIsDeleted)
  ```

  **Реализация C:** [dbfopen.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1869)

  Источник: [shapefil.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-563) · [Адаптер LMX: geo.lm2:4820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4820)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_2ed6d5cb1774045e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:563 (shapelib: DBFMarkRecordDeleted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-563) · [Адаптер LMX: geo.lm2:4820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4820)

- [`geo\DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L4633)

  Обычно следует использовать только символы 254. Мы терпим 255 исторически.

  **Фрагмент исходного примера:**

  ```c
  {
      printf("dbfadd xbase_file field_values\n");
      return EXIT_FAILURE;
  }

  DBFHandle hDBF = DBFOpen(argv[1], "r+b");
  if (hDBF == NULL)
  {
      printf("DBFOpen(%s,\"rb+\") failed.\n", argv[1]);
      return 2;
  }

  // Do we have the correct number of arguments?
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L4633):**

  ```lm2
  geo\shapelib\DBFOpen(input_pszDBFFile input_pszAccess)
  ```

  **Реализация C:** [dbfopen.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-304)

  Источник: [shapefil.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-488) · [Адаптер LMX: geo.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4625) · [shapefil.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4625)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5bac70c4629dca64).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:491 (shapelib: DBFOpen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4625)

- [`geo\DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5087)

  **Форма вызова [`DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5087):**

  ```lm2
  geo\shapelib\DBFOpenLL(input_pszDBFFile input_pszAccess input_psHooks)
  ```

  **Реализация C:** [dbfopen.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-337)

  Источник: [shapefil.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5077)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_ed7a8a5e03b1f371).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:493 (shapelib: DBFOpenLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5077)

- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4783)

  **Форма вызова [`DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4783):**

  ```lm2
  geo\shapelib\DBFReadDateAttribute(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1195)

  Источник: [shapefil.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-535) · [Адаптер LMX: geo.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4774)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_bfa5338d8e437c00).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:535 (shapelib: DBFReadDateAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-535) · [Адаптер LMX: geo.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4774)

- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4796)

  **Фрагмент исходного примера:**

  ```c
      break;

  case FTDouble:
      sprintf(szFormat, "%%%d.%dlf", nWidth, nDecimals);
      printf(szFormat,
             DBFReadDoubleAttribute(hDBF, iRecord, i));
      break;

  case FTLogical:
      sprintf(szFormat, "%%-%ds", nWidth);
      printf(szFormat,
             DBFReadLogicalAttribute(hDBF, iRecord, i));
      break;
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4796):**

  ```lm2
  geo\shapelib\DBFReadDoubleAttribute(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1151)

  Источник: [shapefil.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-529) · [Адаптер LMX: geo.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4787) · [dbfdump.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-189)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_3510e59544563123).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:529 (shapelib: DBFReadDoubleAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-529) · [Адаптер LMX: geo.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4787)

- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4809)

  **Фрагмент исходного примера:**

  ```c
      break;

  case FTInteger:
      sprintf(szFormat, "%%%dd", nWidth);
      printf(szFormat,
             DBFReadIntegerAttribute(hDBF, iRecord, i));
      break;

  case FTDouble:
      sprintf(szFormat, "%%%d.%dlf", nWidth, nDecimals);
      printf(szFormat,
             DBFReadDoubleAttribute(hDBF, iRecord, i));
      break;
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4809):**

  ```lm2
  geo\shapelib\DBFReadIntegerAttribute(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1133)

  Источник: [shapefil.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-527) · [Адаптер LMX: geo.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4800) · [dbfdump.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_716cc2a20e8c852a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:527 (shapelib: DBFReadIntegerAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-527) · [Адаптер LMX: geo.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4800)

- [`geo\DBFReadLogicalAttribute`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_e6eb346035c2fa30)

  **Форма вызова `DBFReadLogicalAttribute`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Фрагмент исходного примера:**

  ```c
                  break;

              case FTLogical:
                  sprintf(szFormat, "%%-%ds", nWidth);
                  printf(szFormat,
                         DBFReadLogicalAttribute(hDBF, iRecord, i));
                  break;

              default:
                  break;
          }
      }
  }
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Реализация C:** [dbfopen.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1183)

  Источник: [shapefil.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-534) · [Описание LMX: geospatial_shapelib.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-72) · [dbfdump.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-195)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e6eb346035c2fa30).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:534 (shapelib: DBFReadLogicalAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-534) · [Описание LMX: geospatial_shapelib.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-72)

- [`geo\DBFReadStringAttribute`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_bbb4707e8936138d)

  **Форма вызова `DBFReadStringAttribute`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Фрагмент исходного примера:**

  ```c
  {
      case FTString:
      case FTDate:
          sprintf(szFormat, "%%-%ds", nWidth);
          printf(szFormat,
                 DBFReadStringAttribute(hDBF, iRecord, i));
          break;

      case FTInteger:
          sprintf(szFormat, "%%%dd", nWidth);
          printf(szFormat,
                 DBFReadIntegerAttribute(hDBF, iRecord, i));
          break;
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Реализация C:** [dbfopen.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1170)

  Источник: [shapefil.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-532) · [Описание LMX: geospatial_shapelib.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-73) · [dbfdump.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfdump.c&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_bbb4707e8936138d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:532 (shapelib: DBFReadStringAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-532) · [Описание LMX: geospatial_shapelib.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-73)

- [`geo\DBFReadTuple`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a6f5a02774453f3e)

  **Форма вызова `DBFReadTuple`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [dbfopen.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1729)

  Источник: [shapefil.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-558) · [Описание LMX: geospatial_shapelib.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_a6f5a02774453f3e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:558 (shapelib: DBFReadTuple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-558) · [Описание LMX: geospatial_shapelib.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-74)

- [`geo\DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L4713)

  **Форма вызова [`DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L4713):**

  ```lm2
  geo\shapelib\DBFReorderFields(input_psDBF input_panMap)
  ```

  **Реализация C:** [dbfopen.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2045)

  Источник: [shapefil.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:4706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4706)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_0abc0284029bac60).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:514 (shapelib: DBFReorderFields)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:4706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4706)

- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L4923)

  **Форма вызова [`DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L4923):**

  ```lm2
  geo\shapelib\DBFSetLastModifiedDate(input_psDBF input_nYYSince1900 input_nMM input_nDD)
  ```

  **Реализация C:** [dbfopen.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-290)

  Источник: [shapefil.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-575) · [Адаптер LMX: geo.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4913)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_1f93d707183c4eb5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:575 (shapelib: DBFSetLastModifiedDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-575) · [Адаптер LMX: geo.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4913)

- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4735)

  **Форма вызова [`DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4735):**

  ```lm2
  geo\shapelib\DBFSetWriteEndOfFileChar(input_psDBF input_bWriteFlag)
  ```

  **Реализация C:** [dbfopen.c:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2464)

  Источник: [shapefil.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-578) · [Адаптер LMX: geo.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4729)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_623f678b414e0653).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:578 (shapelib: DBFSetWriteEndOfFileChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-578) · [Адаптер LMX: geo.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4729)

- [`geo\DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L4503)

  **Форма вызова [`DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L4503):**

  ```lm2
  geo\shapelib\DBFUpdateHeader(input_hDBF)
  ```

  **Реализация C:** [dbfopen.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-256)

  Источник: [shapefil.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-570) · [Адаптер LMX: geo.lm2:4494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4494)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_3c5a2d8e9b7ed53a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:570 (shapelib: DBFUpdateHeader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-570) · [Адаптер LMX: geo.lm2:4494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4494)

- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4939)

  **Фрагмент исходного примера:**

  ```c
  else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
  {
      if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                      &date.day))
      {
          DBFWriteDateAttribute(hDBF, iRecord, i, &date);
      }
  }
  else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTLogical)
  {
      if (1 == sscanf(argv[i + 2], "%c", &boolean))
      {
          DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4939):**

  ```lm2
  geo\shapelib\DBFWriteDateAttribute(input_hDBF input_iShape input_iField input_dateFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1653)

  Источник: [shapefil.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-553) · [Адаптер LMX: geo.lm2:4928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4928) · [dbfadd.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_b580c8c6eb4a9194).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:553 (shapelib: DBFWriteDateAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-553) · [Адаптер LMX: geo.lm2:4928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4928)

- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4893)

  **Фрагмент исходного примера:**

  ```c
                  DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
              }
          }
          else

              DBFWriteDoubleAttribute(hDBF, iRecord, i, atof(argv[i + 2]));
      }

      DBFClose(hDBF);

      return 0;
  }
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4893):**

  ```lm2
  geo\shapelib\DBFWriteDoubleAttribute(input_hDBF input_iShape input_iField input_dFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1586)

  Источник: [shapefil.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-542) · [Адаптер LMX: geo.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4882) · [dbfadd.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e5c0acacfee7701e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:542 (shapelib: DBFWriteDoubleAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-542) · [Адаптер LMX: geo.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4882)

  <a id="scenario-more_science_attribute_table_roundtrip"></a>
  **Запись таблицы атрибутов Shapefile**

  Создадим DBF-таблицу атрибутов с числовым полем HEIGHT и запишем значение 31.25. Закроем таблицу и заново откроем её для чтения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/geospatial_shapelib.lm2"

  AttributeTableRoundtrip:
      return: int
      run:
          geo\shapelib\DBFHandle: table := geo\DBFCreate("attributes.dbf")
          Standard\assert(table != 0)
          Standard\assert(geo\DBFAddField(table "HEIGHT" ShapelibNative\doubleField() 10 2) = 0)
          Standard\assert(geo\DBFWriteDoubleAttribute(table 0 0 31.25))
          geo\DBFClose(table)
          table := geo\DBFOpen("attributes.dbf" "rb")
          Standard\assert(table != 0)
          Standard\assert(geo\DBFGetRecordCount(table) = 1 && geo\DBFGetFieldCount(table) = 1)
          Standard\assert(geo\DBFReadDoubleAttribute(table 0 0) = 31.25)
          geo\DBFClose(table)
          Standard\assert(Standard\remove("attributes.dbf") = 0)
          Standard\puts("DBF: one record; HEIGHT = 31.25")
          return: 0
  ```

  В таблице одна запись и одно поле, считанное значение равно 31.25. После закрытия удалим временный файл .dbf.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_attribute_table_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_attribute_table_roundtrip.lm3&lang=ru&ref=main#line-1)

- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4909)

  **Форма вызова [`DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4909):**

  ```lm2
  geo\shapelib\DBFWriteIntegerAttribute(input_hDBF input_iShape input_iField input_nFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1599)

  Источник: [shapefil.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-540) · [Адаптер LMX: geo.lm2:4898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4898)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_9293fdbbd018212a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:540 (shapelib: DBFWriteIntegerAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-540) · [Адаптер LMX: geo.lm2:4898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4898)

- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4845)

  **Фрагмент исходного примера:**

  ```c
      }
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTLogical)
      {
          if (1 == sscanf(argv[i + 2], "%c", &boolean))
          {
              DBFWriteLogicalAttribute(hDBF, iRecord, i, boolean);
          }
      }
      else

          DBFWriteDoubleAttribute(hDBF, iRecord, i, atof(argv[i + 2]));
  }

  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4845):**

  ```lm2
  geo\shapelib\DBFWriteLogicalAttribute(input_hDBF input_iShape input_iField input_lFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1639)

  Источник: [shapefil.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-550) · [Адаптер LMX: geo.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4834) · [dbfadd.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_a1fb3a21a8baaaf0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:550 (shapelib: DBFWriteLogicalAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-550) · [Адаптер LMX: geo.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4834)

- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4816)

  **Фрагмент исходного примера:**

  ```c

  // Loop assigning the new field values.
  for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
  {
      if (strcmp(argv[i + 2], "") == 0)
          DBFWriteNULLAttribute(hDBF, iRecord, i);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
          DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
      {
          if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                          &date.day))
          {
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4816):**

  ```lm2
  geo\shapelib\DBFWriteNULLAttribute(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1628)

  Источник: [shapefil.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-547) · [Адаптер LMX: geo.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4800) · [dbfadd.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e04316de78b858f3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:547 (shapelib: DBFWriteNULLAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-547) · [Адаптер LMX: geo.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4800)

- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4861)

  **Фрагмент исходного примера:**

  ```c
  for (int i = 0; i < DBFGetFieldCount(hDBF); i++)
  {
      if (strcmp(argv[i + 2], "") == 0)
          DBFWriteNULLAttribute(hDBF, iRecord, i);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTString)
          DBFWriteStringAttribute(hDBF, iRecord, i, argv[i + 2]);
      else if (DBFGetFieldInfo(hDBF, i, NULL, NULL, NULL) == FTDate)
      {
          if (3 == sscanf(argv[i + 2], "%4d%2d%2d", &date.year, &date.month,
                          &date.day))
          {
              DBFWriteDateAttribute(hDBF, iRecord, i, &date);
          }
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4861):**

  ```lm2
  geo\shapelib\DBFWriteStringAttribute(input_hDBF input_iShape input_iField input_pszFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1614)

  Источник: [shapefil.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-544) · [Адаптер LMX: geo.lm2:4850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4850) · [dbfadd.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fdbfadd.c&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_3a6e4069fc0c46fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:544 (shapelib: DBFWriteStringAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-544) · [Адаптер LMX: geo.lm2:4850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4850)

- [`geo\DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L4769)

  **Форма вызова [`DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L4769):**

  ```lm2
  geo\shapelib\DBFWriteTuple(input_psDBF input_hEntity input_pRawTuple)
  ```

  **Реализация C:** [dbfopen.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1677)

  Источник: [shapefil.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-559) · [Адаптер LMX: geo.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4760)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5b96a251d6b58187).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:559 (shapelib: DBFWriteTuple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-559) · [Адаптер LMX: geo.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4760)

<a id="example-capi_cf7b23ed3f7790a9"></a>
#### Пример на LMX · `DBFGetFieldCount`

В открытой таблице атрибутов DBF есть текстовое поле `NAME` и числовое поле `VALUE`. Узнаем число столбцов до чтения строк.

```lm2
ColumnCount:
    const: geo\shapelib\DBFHandle: dbf
    return: int
    run:
        return: geo\shapelib\DBFGetFieldCount(dbf)
```

Функция возвращает 2. Добавление записей в таблицу не меняет число полей.

[`DBFGetFieldCount`](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_cf7b23ed3f7790a9) · [Исходные данные](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2#L60)

**Практические примеры**

- [Запись таблицы атрибутов Shapefile](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#scenario-more_science_attribute_table_roundtrip)

<a id="family-geometry-files"></a>
### Файлы геометрии и пространственные деревья

| Аргументы | Назначение и использование |
| --- | --- |
| `hSHP`, `psObject`, `hTree`, `hSBN`, `hDiskTree` | Открытый SHP, геометрический объект и пространственный индекс. |
| `nVertices`, `padfX`, `padfY`, `padfZ` | Число вершин и массивы координат той же длины. |
| `nParts`, `panPartStart`, `panPartType` | Число частей геометрии, начальные индексы частей и их типы. |
| `nShapeType`, `nSHPType`, `iShape`, `nShapeId`, `panShapeId` | Тип геометрии и индексы читаемых/записываемых объектов. |
| `pszShapeFile`, `pszFilename`, `pszSBNFilename`, `pszAccess`, `psHooks` | Путь, режим доступа и callback файлового ввода-вывода. |

- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5264)

  **Форма вызова [`SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5264):**

  ```lm2
  geo\shapelib\SASetupDefaultHooks(input_psHooks)
  ```

  **Реализация C:** [safileio.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=ru#line-91)

  Источник: [shapefil.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5260)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_47bba231084448d8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:154 (shapelib: SASetupDefaultHooks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5260)

- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5269)

  **Форма вызова [`SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5269):**

  ```lm2
  geo\shapelib\SASetupUtf8Hooks(input_psHooks)
  ```

  **Реализация C:** [safileio.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=ru#line-172)

  Источник: [shapefil.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-156) · [Адаптер LMX: geo.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5260)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f8a996e87e68f258).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:156 (shapelib: SASetupUtf8Hooks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-156) · [Адаптер LMX: geo.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5260)

- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4532)

  **Форма вызова [`SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4532):**

  ```lm2
  geo\shapelib\SBNCloseDiskTree(input_hSBN)
  ```

  **Реализация C:** [sbnsearch.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-498)

  Источник: [shapefil.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-405) · [Адаптер LMX: geo.lm2:4528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4528)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_4c3a95578d51f3cf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:405 (shapelib: SBNCloseDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-405) · [Адаптер LMX: geo.lm2:4528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4528)

- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5198)

  **Форма вызова [`SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5198):**

  ```lm2
  geo\shapelib\SBNOpenDiskTree(input_pszSBNFilename input_psHooks)
  ```

  **Реализация C:** [sbnsearch.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-123)

  Источник: [shapefil.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-402) · [Адаптер LMX: geo.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5190)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_04ea363aa761df7f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:402 (shapelib: SBNOpenDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-402) · [Адаптер LMX: geo.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5190)

- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5306)

  **Форма вызова [`SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5306):**

  ```lm2
  geo\shapelib\SBNSearchFreeIds(input_panShapeId)
  ```

  **Реализация C:** [sbnsearch.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-1015)

  Источник: [shapefil.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-417) · [Адаптер LMX: geo.lm2:5302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5302)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_fbd910666f5636af).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:417 (shapelib: SBNSearchFreeIds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-417) · [Адаптер LMX: geo.lm2:5302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5302)

- [`geo\SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L4561)

  **Фрагмент исходного примера:**

  ```c
  /* -------------------------------------------------------------------- */
  SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

  if (hSHPOut == NULL)
  {
      SHPClose(hSHP);
      printf("Unable to create:%s\n", argv[2]);
      exit(1);
  }

  /* -------------------------------------------------------------------- */
  /*  Skim over the list of shapes, printing all the vertices.            */
  /* -------------------------------------------------------------------- */
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L4561):**

  ```lm2
  geo\shapelib\SHPClose(input_hSHP)
  ```

  **Реализация C:** [shpopen.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-896)

  Источник: [shapefil.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-316) · [Адаптер LMX: geo.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4557) · [shprewind.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_68ee366bec06b40a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:316 (shapelib: SHPClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-316) · [Адаптер LMX: geo.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4557)

- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4605)

  **Форма вызова [`SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4605):**

  ```lm2
  geo\shapelib\SHPCloseDiskTree(input_hDiskTree)
  ```

  **Реализация C:** [shptree.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-704)

  Источник: [shapefil.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-386) · [Адаптер LMX: geo.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4601)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_8f4de9ef3c1ecd4a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:386 (shapelib: SHPCloseDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-386) · [Адаптер LMX: geo.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4601)

- [`geo\SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5278)

  **Форма вызова [`SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5278):**

  ```lm2
  geo\shapelib\SHPComputeExtents(input_psObject)
  ```

  **Реализация C:** [shpopen.c:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1203)

  Источник: [shapefil.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-304) · [Адаптер LMX: geo.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5274)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_b2ed158928c6df30).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:304 (shapelib: SHPComputeExtents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-304) · [Адаптер LMX: geo.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5274)

- [`geo\SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5158)

  **Фрагмент исходного примера:**

  ```c
  SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

  /* -------------------------------------------------------------------- */
  /*      Create output shapefile.                                        */
  /* -------------------------------------------------------------------- */
  SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

  if (hSHPOut == NULL)
  {
      SHPClose(hSHP);
      printf("Unable to create:%s\n", argv[2]);
      exit(1);
  }
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5158):**

  ```lm2
  geo\shapelib\SHPCreate(input_pszShapeFile input_nShapeType)
  ```

  **Реализация C:** [shpopen.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-992)

  Источник: [shapefil.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:5151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5151) · [shprewind.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_11a4e0339e3e6710).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:292 (shapelib: SHPCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:5151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5151)

- [`geo\SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5173)

  **Форма вызова [`SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5173):**

  ```lm2
  geo\shapelib\SHPCreateLL(input_pszShapeFile input_nShapeType input_psHooks)
  ```

  **Реализация C:** [shpopen.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1008)

  Источник: [shapefil.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:5163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5163)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_7eeca180b22e557a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:293 (shapelib: SHPCreateLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:5163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5163)

- [`geo\SHPCreateObject`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_b3659026b8636f48)

  **Форма вызова `SHPCreateObject`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Фрагмент исходного примера:**

  ```c

  /* -------------------------------------------------------------------- */
  /*      Write the new entity to the shape file.                         */
  /* -------------------------------------------------------------------- */
  SHPObject *psObject =
      SHPCreateObject(nShapeType, -1, nParts, panParts, NULL, nVertices,
                      padfX, padfY, padfZ, padfM);
  SHPWriteObject(hSHP, -1, psObject);
  SHPDestroyObject(psObject);

  SHPClose(hSHP);

  free(panParts);
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Реализация C:** [shpopen.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1238)

  Источник: [shapefil.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-306) · [Описание LMX: geospatial_shapelib.lmx:112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-112) · [shpadd.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpadd.c&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_b3659026b8636f48).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:306 (shapelib: SHPCreateObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-306) · [Описание LMX: geospatial_shapelib.lmx:112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-112)

- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_0566945f89c56218)

  **Форма вызова `SHPCreateSimpleObject`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shpopen.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1376)

  Источник: [shapefil.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-311) · [Описание LMX: geospatial_shapelib.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_0566945f89c56218).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:311 (shapelib: SHPCreateSimpleObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-311) · [Описание LMX: geospatial_shapelib.lmx:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-113)

- [`geo\SHPCreateTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_31ecc794d54302bf)

  **Форма вызова `SHPCreateTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shptree.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-80)

  Источник: [shapefil.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-361) · [Описание LMX: geospatial_shapelib.lmx:114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_31ecc794d54302bf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:361 (shapelib: SHPCreateTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-361) · [Описание LMX: geospatial_shapelib.lmx:114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-114)

- [`geo\SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5283)

  **Фрагмент исходного примера:**

  ```c
  {
      SHPObject *psShape = SHPReadObject(hSHP, i);
      if (SHPRewindObject(hSHP, psShape))
          nInvalidCount++;
      SHPWriteObject(hSHPOut, -1, psShape);
      SHPDestroyObject(psShape);
  }

  SHPClose(hSHP);
  SHPClose(hSHPOut);

  printf("%d objects rewound.\n", nInvalidCount);

  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5283):**

  ```lm2
  geo\shapelib\SHPDestroyObject(input_psObject)
  ```

  **Реализация C:** [shpopen.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2859)

  Источник: [shapefil.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5274) · [shprewind.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_7a08f69b99bbac8d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:303 (shapelib: SHPDestroyObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5274)

- [`geo\SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5292)

  **Форма вызова [`SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5292):**

  ```lm2
  geo\shapelib\SHPDestroyTree(input_hTree)
  ```

  **Реализация C:** [shptree.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-227)

  Источник: [shapefil.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-363) · [Адаптер LMX: geo.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5288)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5b182e810949179a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:363 (shapelib: SHPDestroyTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-363) · [Адаптер LMX: geo.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5288)

- [`geo\SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5072)

  **Фрагмент исходного примера:**

  ```c

  int nShapeType;
  int nEntities;
  double adfMinBound[4];
  double adfMaxBound[4];
  SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

  /* -------------------------------------------------------------------- */
  /*      Create output shapefile.                                        */
  /* -------------------------------------------------------------------- */
  SHPHandle hSHPOut = SHPCreate(argv[2], nShapeType);

  if (hSHPOut == NULL)
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5072):**

  ```lm2
  geo\shapelib\SHPGetInfo(input_hSHP input_pnEntities input_pnShapeType input_padfMinBound input_padfMaxBound)
  ```

  **Реализация C:** [shpopen.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-963)

  Источник: [shapefil.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-295) · [Адаптер LMX: geo.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5060) · [shprewind.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_9b7c26a8f172ed1b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:295 (shapelib: SHPGetInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-295) · [Адаптер LMX: geo.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5060)

- [`geo\SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L4665)

  будет NULL, так как нет необходимости держать файл SHX открытым.

  **Фрагмент исходного примера:**

  ```c
  }

  /* -------------------------------------------------------------------- */
  /*      Open the passed shapefile.                                      */
  /* -------------------------------------------------------------------- */
  SHPHandle hSHP = SHPOpen(argv[1], "rb");

  if (hSHP == NULL)
  {
      printf("Unable to open:%s\n", argv[1]);
      exit(1);
  }

  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L4665):**

  ```lm2
  geo\shapelib\SHPOpen(input_pszShapeFile input_pszAccess)
  ```

  <a id="worked-capi_b18d30bf83dba872"></a>
  **Пример на LMX · `SHPOpen`**

  Соберём входные данные для `SHPOpen` в одном описании метода.

  ```lm2
  ReadSHPOpen:
      const: @char: pszShapeFile
      const: @char: pszAccess
      return: geo\shapelib\SHPHandle
      run:
          return: geo\shapelib\SHPOpen(pszShapeFile pszAccess)
  ```

  При вызове `run` получим значение типа `SHPHandle`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [shpopen.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-225)

  Источник: [shapefil.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-272) · [Адаптер LMX: geo.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4657) · [shapefil.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-273) · [Адаптер LMX: geo.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4657)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_b18d30bf83dba872).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:273 (shapelib: SHPOpen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-273) · [Адаптер LMX: geo.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4657)

- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5186)

  **Форма вызова [`SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5186):**

  ```lm2
  geo\shapelib\SHPOpenDiskTree(input_pszQIXFilename input_psHooks)
  ```

  **Реализация C:** [shptree.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-674)

  Источник: [shapefil.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-383) · [Адаптер LMX: geo.lm2:5178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5178)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_8a06921562df298b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:383 (shapelib: SHPOpenDiskTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-383) · [Адаптер LMX: geo.lm2:5178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5178)

- [`geo\SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5115)

  **Форма вызова [`SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5115):**

  ```lm2
  geo\shapelib\SHPOpenLL(input_pszShapeFile input_pszAccess input_psHooks)
  ```

  **Реализация C:** [shpopen.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-259)

  Источник: [shapefil.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-275) · [Адаптер LMX: geo.lm2:5105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5105)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_8937de5c81c6209b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:275 (shapelib: SHPOpenLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-275) · [Адаптер LMX: geo.lm2:5105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5105)

- [`geo\SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5146)

  **Форма вызова [`SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5146):**

  ```lm2
  geo\shapelib\SHPOpenLLEx(input_pszShapeFile input_pszAccess input_psHooks input_bRestoreSHX)
  ```

  **Реализация C:** [shpopen.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-630)

  Источник: [shapefil.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-278) · [Адаптер LMX: geo.lm2:5134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5134)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_8c58646909f7a763).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:278 (shapelib: SHPOpenLLEx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-278) · [Адаптер LMX: geo.lm2:5134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5134)

- [`geo\SHPPartTypeName`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_991d29616347106a)

  **Форма вызова `SHPPartTypeName`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Фрагмент исходного примера:**

  ```c
  for (int j = 0, iPart = 1; j < psShape->nVertices; j++)
  {
      const char *pszPartType = "";

      if (j == 0 && psShape->nParts > 0)
          pszPartType = SHPPartTypeName(psShape->panPartType[0]);

      const char *pszPlus;
      if (iPart < psShape->nParts && psShape->panPartStart[iPart] == j)
      {
          pszPartType = SHPPartTypeName(psShape->panPartType[iPart]);
          iPart++;
          pszPlus = "+";
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Реализация C:** [shpopen.c:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2828)

  Источник: [shapefil.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-320) · [Описание LMX: geospatial_shapelib.lmx:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-122) · [shpdump.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpdump.c&lang=ru#line-134)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_991d29616347106a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:320 (shapelib: SHPPartTypeName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-320) · [Описание LMX: geospatial_shapelib.lmx:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-122)

- [`geo\SHPReadObject`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_2fe98898c5771bee)

  **Форма вызова `SHPReadObject`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Фрагмент исходного примера:**

  ```c
  /* -------------------------------------------------------------------- */
  int nInvalidCount = 0;

  for (int i = 0; i < nEntities; i++)
  {
      SHPObject *psShape = SHPReadObject(hSHP, i);
      if (SHPRewindObject(hSHP, psShape))
          nInvalidCount++;
      SHPWriteObject(hSHPOut, -1, psShape);
      SHPDestroyObject(psShape);
  }

  SHPClose(hSHP);
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Реализация C:** [shpopen.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1963)

  Источник: [shapefil.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-299) · [Описание LMX: geospatial_shapelib.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-123) · [shprewind.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-68)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_2fe98898c5771bee).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:299 (shapelib: SHPReadObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-299) · [Описание LMX: geospatial_shapelib.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-123)

- [`geo\SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5129)

  **Форма вызова [`SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5129):**

  ```lm2
  geo\shapelib\SHPRestoreSHX(input_pszShapeFile input_pszAccess input_psHooks)
  ```

  **Реализация C:** [shpopen.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-653)

  Источник: [shapefil.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-282) · [Адаптер LMX: geo.lm2:5119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5119)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_55725f896c611139).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:282 (shapelib: SHPRestoreSHX)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-282) · [Адаптер LMX: geo.lm2:5119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5119)

- [`geo\SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5055)

  **Фрагмент исходного примера:**

  ```c
  int nInvalidCount = 0;

  for (int i = 0; i < nEntities; i++)
  {
      SHPObject *psShape = SHPReadObject(hSHP, i);
      if (SHPRewindObject(hSHP, psShape))
          nInvalidCount++;
      SHPWriteObject(hSHPOut, -1, psShape);
      SHPDestroyObject(psShape);
  }

  SHPClose(hSHP);
  SHPClose(hSHPOut);
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5055):**

  ```lm2
  geo\shapelib\SHPRewindObject(input_hSHP input_psObject)
  ```

  **Реализация C:** [shpopen.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2999)

  Источник: [shapefil.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-314) · [Адаптер LMX: geo.lm2:5048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5048) · [shprewind.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_25914c3275f012fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:314 (shapelib: SHPRewindObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-314) · [Адаптер LMX: geo.lm2:5048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5048)

- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L4951)

  type. Запрещено освобождать под рукой любой из member-pointer structure SHPObject.

  **Форма вызова [`SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L4951):**

  ```lm2
  geo\shapelib\SHPSetFastModeReadObject(input_hSHP input_bFastMode)
  ```

  **Реализация C:** [shpopen.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-942)

  Источник: [shpopen.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-941) · [shapefil.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-289) · [Адаптер LMX: geo.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4944)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_a0282fee59cb9890).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:290 (shapelib: SHPSetFastModeReadObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-290) · [Адаптер LMX: geo.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4944)

- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5255)

  **Форма вызова [`SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5255):**

  ```lm2
  geo\shapelib\SHPTreeAddShapeId(input_hTree input_psObject)
  ```

  **Реализация C:** [shptree.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-488)

  Источник: [shapefil.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-367) · [Адаптер LMX: geo.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5248)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5f7510919ab37825).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:367 (shapelib: SHPTreeAddShapeId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-367) · [Адаптер LMX: geo.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5248)

- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5297)

  **Форма вызова [`SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5297):**

  ```lm2
  geo\shapelib\SHPTreeTrimExtraNodes(input_hTree)
  ```

  **Реализация C:** [shptree.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-659)

  Источник: [shapefil.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-369) · [Адаптер LMX: geo.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5288)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_85395151d9e10ae6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:369 (shapelib: SHPTreeTrimExtraNodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-369) · [Адаптер LMX: geo.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5288)

- [`geo\SHPTypeName`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_613f2e10d654faa4)

  **Форма вызова `SHPTypeName`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Фрагмент исходного примера:**

  ```c
  int nShapeType;
  double adfMinBound[4];
  double adfMaxBound[4];
  SHPGetInfo(hSHP, &nEntities, &nShapeType, adfMinBound, adfMaxBound);

  printf("Shapefile Type: %s   # of Shapes: %d\n\n", SHPTypeName(nShapeType),
         nEntities);

  printf("File Bounds: (%.*g,%.*g,%.*g,%.*g)\n"
         "         to  (%.*g,%.*g,%.*g,%.*g)\n",
         nPrecision, adfMinBound[0], nPrecision, adfMinBound[1], nPrecision,
         adfMinBound[2], nPrecision, adfMinBound[3], nPrecision,
         adfMaxBound[0], nPrecision, adfMaxBound[1], nPrecision,
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Реализация C:** [shpopen.c:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2773)

  Источник: [shapefil.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-319) · [Описание LMX: geospatial_shapelib.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-132) · [shpdump.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshpdump.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_613f2e10d654faa4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:319 (shapelib: SHPTypeName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-319) · [Описание LMX: geospatial_shapelib.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_shapelib.lmx&lang=ru#line-132)

- [`geo\SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L4566)

  **Форма вызова [`SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L4566):**

  ```lm2
  geo\shapelib\SHPWriteHeader(input_hSHP)
  ```

  **Реализация C:** [shpopen.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-62)

  Источник: [shapefil.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-317) · [Адаптер LMX: geo.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4557)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_6f7d8482a9651d68).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:317 (shapelib: SHPWriteHeader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-317) · [Адаптер LMX: geo.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4557)

- [`geo\SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L4965)

  **Фрагмент исходного примера:**

  ```c
  for (int i = 0; i < nEntities; i++)
  {
      SHPObject *psShape = SHPReadObject(hSHP, i);
      if (SHPRewindObject(hSHP, psShape))
          nInvalidCount++;
      SHPWriteObject(hSHPOut, -1, psShape);
      SHPDestroyObject(psShape);
  }

  SHPClose(hSHP);
  SHPClose(hSHPOut);

  printf("%d objects rewound.\n", nInvalidCount);
  ```

  Подготовьте файлы SHP и DBF. В аргументах укажите имена, поля и координаты. Лицензия примера — MIT.

  **Форма вызова [`SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L4965):**

  ```lm2
  geo\shapelib\SHPWriteObject(input_hSHP input_iShape input_psObject)
  ```

  **Реализация C:** [shpopen.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1390)

  Источник: [shapefil.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-300) · [Адаптер LMX: geo.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4956) · [shprewind.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fshapelib%2Fshprewind.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_230f57fb958e9660).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:300 (shapelib: SHPWriteObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-300) · [Адаптер LMX: geo.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4956)

- [`geo\SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5228)

  **Форма вызова [`SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5228):**

  ```lm2
  geo\shapelib\SHPWriteTree(input_hTree input_pszFilename)
  ```

  **Реализация C:** [shptree.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-1042)

  Источник: [shapefil.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-365) · [Адаптер LMX: geo.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5221)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_4f9b22497cf685ed).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:365 (shapelib: SHPWriteTree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-365) · [Адаптер LMX: geo.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5221)

- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5243)

  **Форма вызова [`SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5243):**

  ```lm2
  geo\shapelib\SHPWriteTreeLL(input_hTree input_pszFilename input_psHooks)
  ```

  **Реализация C:** [shptree.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-1055)

  Источник: [shapefil.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-393) · [Адаптер LMX: geo.lm2:5233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5233)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_82676b43bf6f6f65).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Исходник C: shapefil.h:393 (shapelib: SHPWriteTreeLL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshapefil.h&lang=ru#line-393) · [Адаптер LMX: geo.lm2:5233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5233)

<a id="family-grid"></a>
### Ячейки географической сетки

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `h3`, `origin`, `start`, `end`, `destination`, `parent`, `child` | Индексы H3-ячеек для обращения к соседям, маршрутам и иерархии. |
| `res`, `parentRes`, `childRes` | Разрешение H3 0–15: у родителя меньше, у потомка больше. |
| `k` | Радиус поиска в шагах по сетке. |
| `h3Set`, `numHexes`, `compactedSet`, `numCompacted`, `children`, `out` | Входные/выходные наборы ячеек и их размеры; размер массива результата сначала получают соответствующим size-запросом. |
| `str`, `childPos` | Текстовый H3-индекс или порядковая позиция потомка в иерархии. |

- [`geo\areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L2855)

  **Форма вызова [`areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L2855):**

  ```lm2
  geo\h3\areNeighborCells(input_origin input_destination input_out)
  ```

  **Реализация C:** [directedEdge.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-38)

  Источник: [h3api.h.in:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-699) · [Адаптер LMX: geo.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2846)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_f066040a58337ee6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:699 (h3: areNeighborCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-699) · [Адаптер LMX: geo.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2846)

- [`geo\cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2912)

  **Форма вызова [`cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2912):**

  ```lm2
  geo\h3\cellToCenterChild(input_h input_childRes input_child)
  ```

  **Реализация C:** [h3Index.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-536)

  Источник: [h3api.h.in:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-616) · [Адаптер LMX: geo.lm2:2903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2903)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_24d3ff62be974c3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:616 (h3: cellToCenterChild)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-616) · [Адаптер LMX: geo.lm2:2903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2903)

- [`geo\cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L3045)

  **Форма вызова [`cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L3045):**

  ```lm2
  geo\h3\cellToChildPos(input_child input_parentRes input_out)
  ```

  **Реализация C:** [h3Index.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1387)

  Источник: [h3api.h.in:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-626) · [Адаптер LMX: geo.lm2:3036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3036)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_af917a3d95a1071f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:626 (h3: cellToChildPos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-626) · [Адаптер LMX: geo.lm2:3036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3036)

- [`geo\cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2925)

  **Форма вызова [`cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2925):**

  ```lm2
  geo\h3\cellToChildren(input_h input_childRes input_children)
  ```

  **Реализация C:** [h3Index.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-499)

  Источник: [h3api.h.in:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-606) · [Адаптер LMX: geo.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2916)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_ce305b84260d8c92).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:606 (h3: cellToChildren)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-606) · [Адаптер LMX: geo.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2916)

- [`geo\cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L3058)

  **Форма вызова [`cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L3058):**

  ```lm2
  geo\h3\cellToChildrenSize(input_h input_childRes input_out)
  ```

  **Реализация C:** [h3Index.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-460)

  Источник: [h3api.h.in:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-602) · [Адаптер LMX: geo.lm2:3049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3049)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_35d29cbc456ab3eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:602 (h3: cellToChildrenSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-602) · [Адаптер LMX: geo.lm2:3049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3049)

- [`geo\cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L2898)

  **Форма вызова [`cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L2898):**

  ```lm2
  geo\h3\cellToLocalIj(input_origin input_h3 input_mode input_out)
  ```

  **Реализация C:** [localij.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-536)

  Источник: [h3api.h.in:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-853) · [Адаптер LMX: geo.lm2:2887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2887)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_44dcf5cef7bc75fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:853 (h3: cellToLocalIj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-853) · [Адаптер LMX: geo.lm2:2887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2887)

- [`geo\cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2938)

  **Форма вызова [`cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2938):**

  ```lm2
  geo\h3\cellToParent(input_h input_parentRes input_parent)
  ```

  **Реализация C:** [h3Index.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-416)

  Источник: [h3api.h.in:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-592) · [Адаптер LMX: geo.lm2:2929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2929)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_bd4a8e78ad46336b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:592 (h3: cellToParent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-592) · [Адаптер LMX: geo.lm2:2929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2929)

  <a id="scenario-more_science_cell_parent_aggregation"></a>
  **Укрупнение ячейки H3**

  Идентификатор 8928308280fffff обозначает ячейку H3 разрешения 9. Найдём её родительскую ячейку разрешения 7 для группировки данных по более крупным районам.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/geospatial_h3.lm2"

  CellParentAggregation:
      return: int
      run:
          geo\h3\H3Index: cell
          geo\h3\H3Index: parent
          [17]char: text
          Standard\assert(geo\stringToH3("8928308280fffff" @cell) = H3Native\success())
          Standard\assert(geo\isValidCell(cell) && geo\getResolution(cell) = 9)
          Standard\assert(geo\cellToParent(cell 7 @parent) = H3Native\success())
          Standard\assert(geo\isValidCell(parent) && geo\getResolution(parent) = 7)
          Standard\assert(geo\h3ToString(parent @text[0] 17) = H3Native\success())
          Standard\assert(Standard\strcmp(@text[0] "872830828ffffff") = 0)
          Standard\puts("H3 resolution 9 -> 7: 8928308280fffff -> 872830828ffffff")
          return: 0
  ```

  Родитель имеет идентификатор 872830828ffffff. Проверим допустимость обеих ячеек, их разрешения и строковое представление результата.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_cell_parent_aggregation.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_cell_parent_aggregation.lm3&lang=ru&ref=main#line-1)

- [`geo\childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L3299)

  **Форма вызова [`childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L3299):**

  ```lm2
  geo\h3\childPosToCell(input_childPos input_parent input_childRes input_child)
  ```

  **Реализация C:** [h3Index.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1467)

  Источник: [h3api.h.in:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-636) · [Адаптер LMX: geo.lm2:3288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3288)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_dfe68878f3b85f2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:636 (h3: childPosToCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-636) · [Адаптер LMX: geo.lm2:3288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3288)

- [`geo\compactCells`](../../docs/core_catalog/bindings/geo.lm2#L3535)

  **Фрагмент исходного примера:**

  ```c
      0x8a2a1070c96ffffL, 0x8a2a1072b4b7fffL, 0x8a2a1072b4a7fffL};
  int inputSize = sizeof(input) / sizeof(H3Index);
  printf("Starting with %d indexes.\n", inputSize);

  H3Index *compacted = calloc(inputSize, sizeof(H3Index));
  H3Error err = compactCells(input, compacted, inputSize);
  // An error case can occur on e.g. duplicate input.
  assert(err == E_SUCCESS);

  int compactedCount = 0;
  printf("Compacted:\n");
  for (int i = 0; i < inputSize; i++) {
      if (compacted[i] != 0) {
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`compactCells`](../../docs/core_catalog/bindings/geo.lm2#L3535):**

  ```lm2
  geo\h3\compactCells(input_h3Set input_compactedSet input_numHexes)
  ```

  **Реализация C:** [h3Index.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-556)

  Источник: [h3api.h.in:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-645) · [Адаптер LMX: geo.lm2:3526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3526) · [compactCells.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_f6eeb618b6eec915).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:645 (h3: compactCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-645) · [Адаптер LMX: geo.lm2:3526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3526)

- [`geo\constructCell`](../../docs/core_catalog/bindings/geo.lm2#L3315)

  **Форма вызова [`constructCell`](../../docs/core_catalog/bindings/geo.lm2#L3315):**

  ```lm2
  geo\h3\constructCell(input_res input_baseCellNumber input_digits input_out)
  ```

  **Реализация C:** [h3Index.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-135)

  Источник: [h3api.h.in:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-545) · [Адаптер LMX: geo.lm2:3304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3304)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_266e7c3c6efa36af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:545 (h3: constructCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-545) · [Адаптер LMX: geo.lm2:3304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3304)

- [`geo\describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L2712)

  **Форма вызова [`describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L2712):**

  ```lm2
  geo\h3\describeH3Error(input_err)
  ```

  **Реализация C:** [h3Index.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-74)

  Источник: [h3api.h.in:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-121) · [Адаптер LMX: geo.lm2:2707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2707)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_0a6b17b8e1d27366).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:121 (h3: describeH3Error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-121) · [Адаптер LMX: geo.lm2:2707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2707)

- [`geo\getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L2741)

  **Форма вызова [`getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L2741):**

  ```lm2
  geo\h3\getBaseCellNumber(input_h)
  ```

  <a id="worked-capi_31873a8f9b583c71"></a>
  **Пример на LMX · `getBaseCellNumber`**

  Сравним результат `getBaseCellNumber` с порогом 16, включая саму границу.

  ```lm2
  int: measured := geo\h3\getBaseCellNumber(h)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [h3Index.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-98)

  Источник: [h3api.h.in:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-524) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_31873a8f9b583c71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:524 (h3: getBaseCellNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-524) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

- [`geo\getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3265)

  **Форма вызова [`getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3265):**

  ```lm2
  geo\h3\getIcosahedronFaces(input_h3 input_out)
  ```

  **Реализация C:** [h3Index.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1249)

  Источник: [h3api.h.in:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-691) · [Адаптер LMX: geo.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3258)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_60cd446ca5aea357).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:691 (h3: getIcosahedronFaces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-691) · [Адаптер LMX: geo.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3258)

- [`geo\getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L3031)

  **Форма вызова [`getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L3031):**

  ```lm2
  geo\h3\getIndexDigit(input_h input_res input_out)
  ```

  **Реализация C:** [h3Index.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-116)

  Источник: [h3api.h.in:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-535) · [Адаптер LMX: geo.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3022)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_51284a83e2fcf941).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:535 (h3: getIndexDigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-535) · [Адаптер LMX: geo.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3022)

- [`geo\getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L3386)

  **Форма вызова [`getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L3386):**

  ```lm2
  geo\h3\getNumCells(input_res input_out)
  ```

  **Реализация C:** [latLng.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-279)

  Источник: [h3api.h.in:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-482) · [Адаптер LMX: geo.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3379)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_956c9057ed34f8f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:482 (h3: getNumCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-482) · [Адаптер LMX: geo.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3379)

- [`geo\getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L3327)

  **Форма вызова [`getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L3327):**

  ```lm2
  geo\h3\getPentagons(input_res input_out)
  ```

  **Реализация C:** [h3Index.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1337)

  Источник: [h3api.h.in:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-504) · [Адаптер LMX: geo.lm2:3320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3320)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_4c8b23956a5abace).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:504 (h3: getPentagons)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-504) · [Адаптер LMX: geo.lm2:3320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3320)

- [`geo\getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3573)

  **Форма вызова [`getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3573):**

  ```lm2
  geo\h3\getRes0Cells(input_out)
  ```

  **Реализация C:** [baseCells.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=ru#line-931)

  Источник: [h3api.h.in:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-493) · [Адаптер LMX: geo.lm2:3568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3568)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_4f07fc1f9ab79720).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:493 (h3: getRes0Cells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-493) · [Адаптер LMX: geo.lm2:3568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3568)

- [`geo\getResolution`](../../docs/core_catalog/bindings/geo.lm2#L2746)

  **Форма вызова [`getResolution`](../../docs/core_catalog/bindings/geo.lm2#L2746):**

  ```lm2
  geo\h3\getResolution(input_h)
  ```

  **Реализация C:** [h3Index.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-87)

  Источник: [h3api.h.in:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-513) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_8e6b9f63e55b313d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:513 (h3: getResolution)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-513) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

- [`geo\gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L2951)

  **Фрагмент исходного примера:**

  ```c
  int k = 2;

  int64_t maxNeighboring;
  maxGridDiskSize(k, &maxNeighboring);
  H3Index *neighboring = calloc(maxNeighboring, sizeof(H3Index));
  gridDisk(indexed, k, neighboring);

  printf("Neighbors:\n");
  for (int i = 0; i < maxNeighboring; i++) {
      // Some indexes may be 0 to indicate fewer than the maximum
      // number of indexes.
      if (neighboring[i] != 0) {
          printf("%" PRIx64 "\n", neighboring[i]);
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L2951):**

  ```lm2
  geo\h3\gridDisk(input_origin input_k input_out)
  ```

  **Реализация C:** [algos.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-201)

  Источник: [h3api.h.in:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-281) · [Адаптер LMX: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2942) · [neighbors.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fneighbors.c&lang=ru#line-33)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_fc3c954075692378).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:281 (h3: gridDisk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-281) · [Адаптер LMX: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2942)

- [`geo\gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2958)

  **Форма вызова [`gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2958):**

  ```lm2
  geo\h3\gridDiskUnsafe(input_origin input_k input_out)
  ```

  **Реализация C:** [algos.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-649)

  Источник: [h3api.h.in:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-262) · [Адаптер LMX: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2942)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_f739fc4c8ebe7ee0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:262 (h3: gridDiskUnsafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-262) · [Адаптер LMX: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2942)

- [`geo\gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3402)

  **Форма вызова [`gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3402):**

  ```lm2
  geo\h3\gridDisksUnsafe(input_h3Set input_length input_k input_out)
  ```

  **Реализация C:** [algos.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-767)

  Источник: [h3api.h.in:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-277) · [Адаптер LMX: geo.lm2:3391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3391)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_575e3033f7fd3a21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:277 (h3: gridDisksUnsafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-277) · [Адаптер LMX: geo.lm2:3391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3391)

- [`geo\gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L2841)

  **Форма вызова [`gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L2841):**

  ```lm2
  geo\h3\gridPathCells(input_start input_end input_out)
  ```

  **Реализация C:** [localij.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-768)

  Источник: [h3api.h.in:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-844) · [Адаптер LMX: geo.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2832)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_dd0aafced9f18e7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:844 (h3: gridPathCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-844) · [Адаптер LMX: geo.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2832)

- [`geo\gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2882)

  **Форма вызова [`gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2882):**

  ```lm2
  geo\h3\gridPathCellsSize(input_start input_end input_size)
  ```

  **Реализация C:** [localij.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-624)

  Источник: [h3api.h.in:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-840) · [Адаптер LMX: geo.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2873)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2c4d276507f722f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:840 (h3: gridPathCellsSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-840) · [Адаптер LMX: geo.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2873)

- [`geo\gridRing`](../../docs/core_catalog/bindings/geo.lm2#L2965)

  **Форма вызова [`gridRing`](../../docs/core_catalog/bindings/geo.lm2#L2965):**

  ```lm2
  geo\h3\gridRing(input_origin input_k input_out)
  ```

  **Реализация C:** [algos.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-369)

  Источник: [h3api.h.in:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-305) · [Адаптер LMX: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2942)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_432ac1b89b76b0b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:305 (h3: gridRing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-305) · [Адаптер LMX: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2942)

- [`geo\gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2972)

  **Форма вызова [`gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2972):**

  ```lm2
  geo\h3\gridRingUnsafe(input_origin input_k input_out)
  ```

  **Реализация C:** [algos.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-797)

  Источник: [h3api.h.in:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-302) · [Адаптер LMX: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2942)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_68e10bdd4d951359).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:302 (h3: gridRingUnsafe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-302) · [Адаптер LMX: geo.lm2:2942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2942)

- [`geo\h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3190)

  **Форма вызова [`h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3190):**

  ```lm2
  geo\h3\h3ToString(input_h input_str input_sz)
  ```

  **Реализация C:** [h3Index.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-196)

  Источник: [h3api.h.in:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-562) · [Адаптер LMX: geo.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3181)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_40e67fe347553716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:562 (h3: h3ToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-562) · [Адаптер LMX: geo.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3181)

- [`geo\isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L2751)

  **Форма вызова [`isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L2751):**

  ```lm2
  geo\h3\isPentagon(input_h)
  ```

  **Реализация C:** [h3Index.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-845)

  Источник: [h3api.h.in:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-680) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_b10655bafa20744c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:680 (h3: isPentagon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-680) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

- [`geo\isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L2756)

  **Форма вызова [`isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L2756):**

  ```lm2
  geo\h3\isResClassIII(input_h)
  ```

  **Реализация C:** [h3Index.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-838)

  Источник: [h3api.h.in:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-672) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_610d238030215e20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:672 (h3: isResClassIII)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-672) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

- [`geo\isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L2761)

  **Форма вызова [`isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L2761):**

  ```lm2
  geo\h3\isValidCell(input_h)
  ```

  **Реализация C:** [h3Index.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-343)

  Источник: [h3api.h.in:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-572) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_0aeaebae5977e899).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:572 (h3: isValidCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-572) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

- [`geo\isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L2766)

  **Форма вызова [`isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L2766):**

  ```lm2
  geo\h3\isValidIndex(input_h)
  ```

  **Реализация C:** [h3Index.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-388)

  Источник: [h3api.h.in:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-583) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_db4208d0f2ad0004).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:583 (h3: isValidIndex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-583) · [Адаптер LMX: geo.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-2736)

- [`geo\localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3206)

  **Форма вызова [`localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3206):**

  ```lm2
  geo\h3\localIjToCell(input_origin input_ij input_mode input_out)
  ```

  **Реализация C:** [localij.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-570)

  Источник: [h3api.h.in:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-862) · [Адаптер LMX: geo.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3195)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_cf491c4731dbb942).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:862 (h3: localIjToCell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-862) · [Адаптер LMX: geo.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3195)

- [`geo\maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3271)

  **Форма вызова [`maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3271):**

  ```lm2
  geo\h3\maxFaceCount(input_h3 input_out)
  ```

  **Реализация C:** [h3Index.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1233)

  Источник: [h3api.h.in:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-688) · [Адаптер LMX: geo.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3258)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_7856ce16ab390a59).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:688 (h3: maxFaceCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-688) · [Адаптер LMX: geo.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3258)

- [`geo\maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L3369)

  **Фрагмент исходного примера:**

  ```c
  H3Index indexed = 0x8a2a1072b59ffffL;
  // Distance away from the origin to find:
  int k = 2;

  int64_t maxNeighboring;
  maxGridDiskSize(k, &maxNeighboring);
  H3Index *neighboring = calloc(maxNeighboring, sizeof(H3Index));
  gridDisk(indexed, k, neighboring);

  printf("Neighbors:\n");
  for (int i = 0; i < maxNeighboring; i++) {
      // Some indexes may be 0 to indicate fewer than the maximum
      // number of indexes.
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L3369):**

  ```lm2
  geo\h3\maxGridDiskSize(input_k input_out)
  ```

  **Реализация C:** [algos.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-169)

  Источник: [h3api.h.in:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-259) · [Адаптер LMX: geo.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3362) · [neighbors.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fneighbors.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_cd976581dc68084a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:259 (h3: maxGridDiskSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-259) · [Адаптер LMX: geo.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3362)

- [`geo\maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L3375)

  **Форма вызова [`maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L3375):**

  ```lm2
  geo\h3\maxGridRingSize(input_k input_out)
  ```

  **Реализация C:** [algos.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-345)

  Источник: [h3api.h.in:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-299) · [Адаптер LMX: geo.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3362)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2e3d0bbfc419643b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:299 (h3: maxGridRingSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-299) · [Адаптер LMX: geo.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3362)

- [`geo\pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3558)

  **Форма вызова [`pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3558):**

  ```lm2
  geo\h3\pentagonCount()
  ```

  **Реализация C:** [h3Index.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1329)

  Источник: [h3api.h.in:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-501) · [Адаптер LMX: geo.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3553)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_b5117897b2caca08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:501 (h3: pentagonCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-501) · [Адаптер LMX: geo.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3553)

- [`geo\res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3563)

  **Форма вызова [`res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3563):**

  ```lm2
  geo\h3\res0CellCount()
  ```

  **Реализация C:** [baseCells.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=ru#line-922)

  Источник: [h3api.h.in:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-490) · [Адаптер LMX: geo.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3553)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_cb5557d3d9934e9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:490 (h3: res0CellCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-490) · [Адаптер LMX: geo.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3553)

- [`geo\stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3283)

  **Фрагмент исходного примера:**

  ```c
  }

  int main(int argc, char *argv[]) {
      // 1455 Market St @ resolution 15
      H3Index h3HQ1 = 0;
      stringToH3("8f2830828052d25", &h3HQ1);
      // 555 Market St @ resolution 15
      H3Index h3HQ2 = 0;
      stringToH3("8f283082a30e623", &h3HQ2);

      LatLng geoHQ1 = {0};
      LatLng geoHQ2 = {0};
      cellToLatLng(h3HQ1, &geoHQ1);
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3283):**

  ```lm2
  geo\h3\stringToH3(input_str input_out)
  ```

  **Реализация C:** [h3Index.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-179)

  Источник: [h3api.h.in:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-554) · [Адаптер LMX: geo.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3276) · [distance.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fdistance.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_1e0c6888c45e6c9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:554 (h3: stringToH3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-554) · [Адаптер LMX: geo.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3276)

- [`geo\uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L3507)

  **Фрагмент исходного примера:**

  ```c
  int64_t uncompactedSize;
  H3Error err2 = uncompactCellsSize(compacted, inputSize, uncompactRes,
                                    &uncompactedSize);
  assert(err2 == E_SUCCESS);
  H3Index *uncompacted = calloc(uncompactedSize, sizeof(H3Index));
  int err3 = uncompactCells(compacted, compactedCount, uncompacted,
                            uncompactedSize, uncompactRes);
  // An error case could happen if the output array is too small, or indexes
  // have a higher resolution than uncompactRes.
  assert(err3 == E_SUCCESS);

  int uncompactedCount = 0;
  printf("Uncompacted:\n");
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L3507):**

  ```lm2
  geo\h3\uncompactCells(input_compactedSet input_numCompacted input_outSet input_numOut input_res)
  ```

  **Реализация C:** [h3Index.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-779)

  Источник: [h3api.h.in:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-661) · [Адаптер LMX: geo.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3493) · [compactCells.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2dc53834cea3e3c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:661 (h3: uncompactCells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-661) · [Адаптер LMX: geo.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3493)

- [`geo\uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3488)

  **Фрагмент исходного примера:**

  ```c
  }
  printf("Compacted to %d indexes.\n", compactedCount);

  int uncompactRes = 10;
  int64_t uncompactedSize;
  H3Error err2 = uncompactCellsSize(compacted, inputSize, uncompactRes,
                                    &uncompactedSize);
  assert(err2 == E_SUCCESS);
  H3Index *uncompacted = calloc(uncompactedSize, sizeof(H3Index));
  int err3 = uncompactCells(compacted, compactedCount, uncompacted,
                            uncompactedSize, uncompactRes);
  // An error case could happen if the output array is too small, or indexes
  // have a higher resolution than uncompactRes.
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3488):**

  ```lm2
  geo\h3\uncompactCellsSize(input_compactedSet input_numCompacted input_res input_out)
  ```

  **Реализация C:** [h3Index.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-806)

  Источник: [h3api.h.in:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-656) · [Адаптер LMX: geo.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3476) · [compactCells.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_24aa6b1d4314f7e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: h3api.h.in:656 (h3: uncompactCellsSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=ru#line-656) · [Адаптер LMX: geo.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3476)

<a id="family-navigation"></a>
### Навигационные сообщения NMEA

| Аргументы | Назначение и использование |
| --- | --- |
| `sentence`, `frame` | Исходное NMEA-предложение и структура для разобранных полей выбранного типа сообщения. |
| `strict` | Включает строгую проверку формата/контрольной суммы. |
| `date`, `time_`, `tm`, `ts` | Разобранные дата/время и место для стандартного календарного времени или timestamp. |
| `f`, `new_scale` | Число minmea в виде value/scale и новый масштаб для пересчёта. |
| `format`, `varargs`, `talker`, `id` | Шаблон разбора с выходными аргументами либо идентификаторы отправителя/вида сообщения. |

- [`geo\minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L3831)

  Проверьте валидность предложения и контрольную сумму. Возвращает true для допустимых предложений.

  **Форма вызова [`minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L3831):**

  ```lm2
  geo\minmea\minmea_check(input_sentence input_strict)
  ```

  <a id="worked-capi_ffe28c23608dfadc"></a>
  **Пример на LMX · `minmea_check`**

  Сохраним ответ `minmea_check` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := geo\minmea\minmea_check(sentence strict)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [minmea.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-44)

  Источник: [minmea.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-204) · [Адаптер LMX: geo.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3821) · [minmea.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-207) · [Адаптер LMX: geo.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3821)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_ffe28c23608dfadc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:207 (minmea: minmea_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-207) · [Адаптер LMX: geo.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3821)

- [`geo\minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L3767)

  Вычислить контрольную сумму необработанного предложения. Не проверяет целостность предложения.

  **Форма вызова [`minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L3767):**

  ```lm2
  geo\minmea\minmea_checksum(input_sentence)
  ```

  **Реализация C:** [minmea.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-29)

  Источник: [minmea.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-199) · [Адаптер LMX: geo.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3760) · [minmea.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-202) · [Адаптер LMX: geo.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3760)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_72612dea011e4473).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:202 (minmea: minmea_checksum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-202) · [Адаптер LMX: geo.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3760)

- [`geo\minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4002)

  Преобразуйте представление даты/времени GPS UTC  в календарное время UNIX.

  **Форма вызова [`minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4002):**

  ```lm2
  geo\minmea\minmea_getdatetime(input_tm input_date input_time_)
  ```

  **Реализация C:** [minmea.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-643)

  Источник: [minmea.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-253) · [Адаптер LMX: geo.lm2:3992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3992) · [minmea.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-256) · [Адаптер LMX: geo.lm2:3992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3992)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_c1d1e5a55f0feeb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:256 (minmea: minmea_getdatetime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-256) · [Адаптер LMX: geo.lm2:3992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3992)

- [`geo\minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L3987)

  Преобразуйте представление даты/времени GPS UTC  в метку времени UNIX.

  **Форма вызова [`minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L3987):**

  ```lm2
  geo\minmea\minmea_gettime(input_ts input_date input_time_)
  ```

  **Реализация C:** [minmea.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-665)

  Источник: [minmea.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-258) · [Адаптер LMX: geo.lm2:3977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3977) · [minmea.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-261) · [Адаптер LMX: geo.lm2:3977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3977)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_d2bd8ac8ffe0feae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:261 (minmea: minmea_gettime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-261) · [Адаптер LMX: geo.lm2:3977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3977)

- [`geo\minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L3755)

  Проверьте, принадлежит ли символ к набору символов, разрешенному в field данных предложения.

  **Форма вызова [`minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L3755):**

  ```lm2
  geo\minmea\minmea_isfield(input_c)
  ```

  **Реализация в заголовке:** [minmea.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-310) · [Адаптер LMX: geo.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3749)

  Источник: [minmea.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-306) · [Адаптер LMX: geo.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3749) · [minmea.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-310) · [Адаптер LMX: geo.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3749)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_a204273c8c74d68f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:310 (minmea: minmea_isfield)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-310) · [Адаптер LMX: geo.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3749)

- [`geo\minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L3860)

  Разберите определенный type предложения. Возвращает true в случае успеха.

  **Форма вызова [`minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L3860):**

  ```lm2
  geo\minmea\minmea_parse_gbs(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-395)

  Источник: [minmea.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-240) · [Адаптер LMX: geo.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3850) · [minmea.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-243) · [Адаптер LMX: geo.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3850)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_b16e16f90adabc8f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:243 (minmea: minmea_parse_gbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-243) · [Адаптер LMX: geo.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3850)

- [`geo\minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L3874)

  **Фрагмент исходного примера:**

  ```c
      }
  } break;

  case MINMEA_SENTENCE_GGA: {
      struct minmea_sentence_gga frame;
      if (minmea_parse_gga(&frame, line)) {
          printf(INDENT_SPACES "$xxGGA: fix quality: %d\n", frame.fix_quality);
      }
      else {
          printf(INDENT_SPACES "$xxGGA sentence is not parsed\n");
      }
  } break;

  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L3874):**

  ```lm2
  geo\minmea\minmea_parse_gga(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-445)

  Источник: [minmea.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-245) · [Адаптер LMX: geo.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3865) · [example.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_c3d5f3b2f957ecaa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:245 (minmea: minmea_parse_gga)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-245) · [Адаптер LMX: geo.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3865)

- [`geo\minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L3888)

  **Форма вызова [`minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L3888):**

  ```lm2
  geo\minmea\minmea_parse_gll(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-502)

  Источник: [minmea.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-247) · [Адаптер LMX: geo.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3879)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_c0a964df13f1aeac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:247 (minmea: minmea_parse_gll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-247) · [Адаптер LMX: geo.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3879)

- [`geo\minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L3902)

  **Форма вызова [`minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L3902):**

  ```lm2
  geo\minmea\minmea_parse_gsa(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-472)

  Источник: [minmea.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-246) · [Адаптер LMX: geo.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3893)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_7bfd3430e1f19f99).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:246 (minmea: minmea_parse_gsa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-246) · [Адаптер LMX: geo.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3893)

- [`geo\minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L3916)

  **Фрагмент исходного примера:**

  ```c
      }
  } break;

  case MINMEA_SENTENCE_GST: {
      struct minmea_sentence_gst frame;
      if (minmea_parse_gst(&frame, line)) {
          printf(INDENT_SPACES "$xxGST: raw latitude,longitude and altitude error deviation: (%d/%d,%d/%d,%d/%d)\n",
                  frame.latitude_error_deviation.value, frame.latitude_error_deviation.scale,
                  frame.longitude_error_deviation.value, frame.longitude_error_deviation.scale,
                  frame.altitude_error_deviation.value, frame.altitude_error_deviation.scale);
          printf(INDENT_SPACES "$xxGST fixed point latitude,longitude and altitude error deviation"
                 " scaled to one decimal place: (%d,%d,%d)\n",
                  minmea_rescale(&frame.latitude_error_deviation, 10),
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L3916):**

  ```lm2
  geo\minmea\minmea_parse_gst(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-525)

  Источник: [minmea.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-248) · [Адаптер LMX: geo.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3907) · [example.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_7adef0d696e6d37a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:248 (minmea: minmea_parse_gst)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-248) · [Адаптер LMX: geo.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3907)

- [`geo\minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L3930)

  **Фрагмент исходного примера:**

  ```c
      }
  } break;

  case MINMEA_SENTENCE_GSV: {
      struct minmea_sentence_gsv frame;
      if (minmea_parse_gsv(&frame, line)) {
          printf(INDENT_SPACES "$xxGSV: message %d of %d\n", frame.msg_nr, frame.total_msgs);
          printf(INDENT_SPACES "$xxGSV: satellites in view: %d\n", frame.total_sats);
          for (int i = 0; i < 4; i++)
              printf(INDENT_SPACES "$xxGSV: sat nr %d, elevation: %d, azimuth: %d, snr: %f dbm\n",
                  frame.sats[i].nr,
                  frame.sats[i].elevation,
                  frame.sats[i].azimuth,
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L3930):**

  ```lm2
  geo\minmea\minmea_parse_gsv(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-545)

  Источник: [minmea.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-249) · [Адаптер LMX: geo.lm2:3921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3921) · [example.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-77)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_57b96ee0349422e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:249 (minmea: minmea_parse_gsv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-249) · [Адаптер LMX: geo.lm2:3921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3921)

- [`geo\minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L3944)

  **Фрагмент исходного примера:**

  ```c
  while (fgets(line, sizeof(line), stdin) != NULL) {
      printf("%s", line);
      switch (minmea_sentence_id(line, false)) {
          case MINMEA_SENTENCE_RMC: {
              struct minmea_sentence_rmc frame;
              if (minmea_parse_rmc(&frame, line)) {
                  printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
                          frame.latitude.value, frame.latitude.scale,
                          frame.longitude.value, frame.longitude.scale,
                          frame.speed.value, frame.speed.scale);
                  printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
                          minmea_rescale(&frame.latitude, 1000),
                          minmea_rescale(&frame.longitude, 1000),
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L3944):**

  ```lm2
  geo\minmea\minmea_parse_rmc(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-416)

  Источник: [minmea.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-244) · [Адаптер LMX: geo.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3935) · [example.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_22ea8328bbc6c294).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:244 (minmea: minmea_parse_rmc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-244) · [Адаптер LMX: geo.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3935)

  <a id="scenario-more_science_gps_position"></a>
  **Координаты из сообщения GPS**

  Разберём сообщение RMC, где координаты записаны в градусах и минутах. Проверим контрольную сумму и признак действительного измерения, затем переведём координаты в десятичные градусы.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/geo.lm2"
  include: "../bindings/math.lm2"

  GpsPosition:
      return: int
      run:
          const: @char: sentence := "$GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A"
          geo\minmea\struct_minmea_sentence_rmc: fix
          Standard\assert(geo\minmea_check(sentence 1))
          Standard\assert(geo\minmea_parse_rmc(@fix sentence) && fix\valid)
          Standard\assert(math\fabs(geo\minmea_tocoord(@fix\latitude) - 48.1173) < 1e-5)
          Standard\assert(math\fabs(geo\minmea_tocoord(@fix\longitude) - 11.5166666667) < 1e-5)
          Standard\assert(fix\time\hours = 12 && fix\time\minutes = 35 && fix\time\seconds = 19)
          Standard\puts("GPS = 48.117300, 11.516667; time = 12:35:19")
          return: 0
  ```

  Получаем широту 48.1173° и долготу 11.5166667° с допуском 0,00001°. Поля времени содержат 12:35:19.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gps_position.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gps_position.lm3&lang=ru&ref=main#line-1)

- [`geo\minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L3958)

  **Фрагмент исходного примера:**

  ```c
      }
  } break;

  case MINMEA_SENTENCE_VTG: {
     struct minmea_sentence_vtg frame;
     if (minmea_parse_vtg(&frame, line)) {
          printf(INDENT_SPACES "$xxVTG: true track degrees = %f\n",
                 minmea_tofloat(&frame.true_track_degrees));
          printf(INDENT_SPACES "        magnetic track degrees = %f\n",
                 minmea_tofloat(&frame.magnetic_track_degrees));
          printf(INDENT_SPACES "        speed knots = %f\n",
                  minmea_tofloat(&frame.speed_knots));
          printf(INDENT_SPACES "        speed kph = %f\n",
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L3958):**

  ```lm2
  geo\minmea\minmea_parse_vtg(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-583)

  Источник: [minmea.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-250) · [Адаптер LMX: geo.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3949) · [example.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-94)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_802f6638a71ed755).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:250 (minmea: minmea_parse_vtg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-250) · [Адаптер LMX: geo.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3949)

- [`geo\minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L3972)

  **Фрагмент исходного примера:**

  ```c
     }
  } break;

  case MINMEA_SENTENCE_ZDA: {
      struct minmea_sentence_zda frame;
      if (minmea_parse_zda(&frame, line)) {
          printf(INDENT_SPACES "$xxZDA: %d:%d:%d %02d.%02d.%d UTC%+03d:%02d\n",
                 frame.time.hours,
                 frame.time.minutes,
                 frame.time.seconds,
                 frame.date.day,
                 frame.date.month,
                 frame.date.year,
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L3972):**

  ```lm2
  geo\minmea\minmea_parse_zda(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-619)

  Источник: [minmea.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-251) · [Адаптер LMX: geo.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3963) · [example.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminmea%2Fexample.c&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_18931d033ad88495).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:251 (minmea: minmea_parse_zda)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-251) · [Адаптер LMX: geo.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3963)

- [`geo\minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L3845)

  Измените масштаб значения с фиксированной точкой на другой масштаб. Округляет в сторону нуля.

  **Фрагмент исходного примера:**

  ```c
      printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
              frame.latitude.value, frame.latitude.scale,
              frame.longitude.value, frame.longitude.scale,
              frame.speed.value, frame.speed.scale);
      printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
              minmea_rescale(&frame.latitude, 1000),
              minmea_rescale(&frame.longitude, 1000),
              minmea_rescale(&frame.speed, 1000));
      printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
              minmea_tocoord(&frame.latitude),
              minmea_tocoord(&frame.longitude),
              minmea_tofloat(&frame.speed));
  }
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L3845):**

  ```lm2
  geo\minmea\minmea_rescale(input_f input_new_scale)
  ```

  **Реализация в заголовке:** [minmea.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-266) · [Адаптер LMX: geo.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3836)

  Источник: [minmea.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-263) · [Адаптер LMX: geo.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3836) · [minmea.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-266) · [Адаптер LMX: geo.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3836)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_2c74ad8341cd0418).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:266 (minmea: minmea_rescale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-266) · [Адаптер LMX: geo.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3836)

- [`geo\minmea_scan`](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_22cb006ea8444816)

  Scanf-подобный процессор для предложений NMEA. Поддерживает следующие format: c — одиночный символ (char *) d — направление, возвращается как 1/-1, default 0 (int *) f — дробный, возвращается как значение + масштаб (struct minmea_float *) i — десятичный, ноль по умолчанию (int *) s — string (char *) t - идентификатор и type говорящего (объединение minmea_type *) D - дата (struct minmea_date *) T - отметка времени (struct minmea_time *) _ - игнорировать это field; - следующие field являются необязательными. В случае успеха возвращается true. Подробности смотрите в исходном коде библиотеки.

  **Форма вызова `minmea_scan`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [minmea.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-88)

  Источник: [minmea.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-224) · [Описание LMX: geospatial_minmea.lmx:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_minmea.lmx&lang=ru#line-56) · [minmea.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-238) · [Описание LMX: geospatial_minmea.lmx:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_minmea.lmx&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_22cb006ea8444816).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:238 (minmea: minmea_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-238) · [Описание LMX: geospatial_minmea.lmx:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgeospatial_minmea.lmx&lang=ru#line-56)

- [`geo\minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L3788)

  Получите идентификатор предложения в виде string.

  **Форма вызова [`minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L3788):**

  ```lm2
  geo\minmea\minmea_sentence(input_id)
  ```

  **Реализация C:** [minmea.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-370)

  Источник: [minmea.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-214) · [Адаптер LMX: geo.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3782) · [minmea.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-217) · [Адаптер LMX: geo.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3782)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_268fe564b358c56c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:217 (minmea: minmea_sentence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-217) · [Адаптер LMX: geo.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3782)

- [`geo\minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L3817)

  Определите идентификатор предложения.

  **Фрагмент исходного примера:**

  ```c
  int main(void)
  {
      char line[MINMEA_MAX_SENTENCE_LENGTH];
      while (fgets(line, sizeof(line), stdin) != NULL) {
          printf("%s", line);
          switch (minmea_sentence_id(line, false)) {
              case MINMEA_SENTENCE_RMC: {
                  struct minmea_sentence_rmc frame;
                  if (minmea_parse_rmc(&frame, line)) {
                      printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
                              frame.latitude.value, frame.latitude.scale,
                              frame.longitude.value, frame.longitude.scale,
                              frame.speed.value, frame.speed.scale);
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L3817):**

  ```lm2
  geo\minmea\minmea_sentence_id(input_sentence input_strict)
  ```

  **Реализация C:** [minmea.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-377)

  Источник: [minmea.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-219) · [Адаптер LMX: geo.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3807) · [minmea.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-222) · [Адаптер LMX: geo.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3807)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_a933f08abb88d77f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:222 (minmea: minmea_sentence_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-222) · [Адаптер LMX: geo.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3807)

- [`geo\minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L3802)

  Определить идентификатор говорящего.

  **Форма вызова [`minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L3802):**

  ```lm2
  geo\minmea\minmea_talker_id(input_talker input_sentence)
  ```

  **Реализация C:** [minmea.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-339)

  Источник: [minmea.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-209) · [Адаптер LMX: geo.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3793) · [minmea.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-212) · [Адаптер LMX: geo.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3793)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_567659d9bef60a12).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:212 (minmea: minmea_talker_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-212) · [Адаптер LMX: geo.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-3793)

- [`geo\minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4020)

  Преобразуйте значение с фиксированной точкой в значение с плавающей запятой. Возвращает NaN для значений "unknown".

  **Фрагмент исходного примера:**

  ```c
                  minmea_rescale(&frame.longitude, 1000),
                  minmea_rescale(&frame.speed, 1000));
          printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
                  minmea_tocoord(&frame.latitude),
                  minmea_tocoord(&frame.longitude),
                  minmea_tofloat(&frame.speed));
      }
      else {
          printf(INDENT_SPACES "$xxRMC sentence is not parsed\n");
      }
  } break;

  case MINMEA_SENTENCE_GGA: {
  ```

  Передайте текст NMEA через стандартный ввод. Приёмник GPS для этого не требуется. Лицензия примера — MIT.

  **Форма вызова [`minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4020):**

  ```lm2
  geo\minmea\minmea_tofloat(input_f)
  ```

  **Реализация в заголовке:** [minmea.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-282) · [Адаптер LMX: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4007)

  Источник: [minmea.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-278) · [Адаптер LMX: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4007) · [minmea.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-282) · [Адаптер LMX: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4007)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_5c12e8e371fabc52).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Исходник C: minmea.h:282 (minmea: minmea_tofloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-282) · [Адаптер LMX: geo.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4007)

<a id="example-capi_5c12e8e371fabc52"></a>
#### Пример на LMX · `minmea_tofloat`

После разбора сообщения приёмника в поле `reading` записано целое 25 и масштаб 10. Восстановим дробное значение.

```lm2
ReadDecimal:
    const: @geo\minmea\struct_minmea_float: reading
    return: float
    run:
        return: geo\minmea\minmea_tofloat(reading)
```

Деление на масштаб даёт 2,5. Единица измерения зависит от поля исходного сообщения.

[`minmea_tofloat`](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_5c12e8e371fabc52) · [Исходные данные](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2#L59)

**Практические примеры**

- [Координаты из сообщения GPS](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#scenario-more_science_gps_position)
