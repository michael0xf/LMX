# Геометрия и координаты

Геометрия и координаты — библиотеки GeographicLib C, H3, minmea, rtree.c и Shapelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo`.

Выберите представление задачи: географические координаты, ячейки пространственной сетки, прямоугольники индекса или геометрию файла. H3 принимает углы в радианах; геодезические операции на эллипсоиде — в градусах, а расстояния задают в метрах.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| GeographicLib C | [Справка](../../docs/core_catalog/bindings/geospatial_geodesic.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L1994) | Прямая и обратная геодезические задачи на инициализированном эллипсоиде. |
| H3 | [Справка](../../docs/core_catalog/bindings/geospatial_h3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L2646) | H3 индексирует положения на иерархической шестиугольной сетке. |
| minmea | [Справка](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L3750) | Разбор навигационных сообщений NMEA и преобразование полученных значений с фиксированной точкой в числа с плавающей точкой. |
| rtree.c | [Справка](../../docs/core_catalog/bindings/geospatial_rtree.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4160) | Индексирование прямоугольников вдоль координатных осей и поиск их пересечений. |
| Shapelib | [Справка](../../docs/core_catalog/bindings/geospatial_shapelib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4449) | Чтение и запись shapefile и их таблиц атрибутов DBF через явные дескрипторы. |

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

- [`geo\radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2826)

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

  **Форма вызова [`radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2826):**

  ```lm2
  geo\h3\radsToDegs(input_radians)
  ```

  <a id="worked-capi_18a4a69943cea89d"></a>
  **Пример на LMX · `radsToDegs`**

  Широта точки на карте задана в радианах. Переведём её в градусы для подписи.

  ```lm2
  double: latitude 0.785398163397
  double: degrees geo\h3\radsToDegs(latitude)
  ```

  Получим примерно 45° северной широты.

  **Реализация C:** [latLng.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-109)

  Источник: [h3api.h.in:364](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L364) · [edge.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_18a4a69943cea89d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: radsToDegs](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L364)

- [`geo\degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2817)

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

  **Форма вызова [`degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2817):**

  ```lm2
  geo\h3\degsToRads(input_degrees)
  ```

  **Реализация C:** [latLng.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-101)

  Источник: [h3api.h.in:356](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L356) · [index.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_3932e2695b69a859).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: degsToRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L356)

- [`geo\cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3176)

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

  **Форма вызова [`cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3176):**

  ```lm2
  geo\h3\cellToLatLng(input_h3 input_g)
  ```

  **Реализация C:** [h3Index.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1195)

  Источник: [h3api.h.in:243](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L243) · [index.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_a55975fb79c71cfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToLatLng](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L243)

- [`geo\geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2078)

  Решите прямую геодезическую задачу.

  **Пример из документации:**

  ```c
     struct geod_geodesic g;
     double lat, lon;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_direct(&g, 40.64, -73.78, 45.0, 10e6, &lat, &lon, 0);
     printf("%.5f %.5f\n", lat, lon);
  ```

  **Форма вызова [`geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2078):**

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

  Источник: [geodesic.h:147](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L147) · [geodesic.h:183](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_0c21c2a7b33f129b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_direct](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L183)

- [`geo\geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2420)

  Инициализируйте object geod_geodesicline с точки зрения прямой геодезической задачи.

  **Форма вызова [`geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2420):**

  ```lm2
  geo\geodesic\geod_directline(input_l input_g input_lat1 input_lon1 input_azi1 input_s12 input_caps)
  ```

  **Реализация C:** [geodesic.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-438)

  Источник: [geodesic.h:354](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L354) · [geodesic.h:375](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_56093e955659ac4e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_directline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L375)

- [`geo\geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2176)

  Общая прямая геодезическая задача.

  **Результат:** `a12` Длина дуги от точки 1 до точки 2 (градусы).

  **Форма вызова [`geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2176):**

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

  Источник: [geodesic.h:187](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L187) · [geodesic.h:225](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_ff5d23aa23cd4fa2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_gendirect](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L225)

- [`geo\geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2477)

  Инициализируйте object geod_geodesicline с точки зрения прямой геодезической задачи, заданной либо расстоянием, либо длиной дуги.

  **Форма вызова [`geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2477):**

  ```lm2
  geo\geodesic\geod_gendirectline(input_l input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_caps)
  ```

  **Реализация C:** [geodesic.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-429)

  Источник: [geodesic.h:381](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L381) · [geodesic.h:406](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_a095513452939bb2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_gendirectline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L406)

- [`geo\geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2136)

  Общий обратный геодезический расчет.

  **Результат:** `a12` Длина дуги от точки 1 до точки 2 (градусы).

  **Форма вызова [`geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2136):**

  ```lm2
  geo\geodesic\geod_geninverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2 input_pm12 input_pM12 input_pM21 input_pS12)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g должен быть инициализирован вызовом geod_init().  `lat1` , а lat2 должен находиться в диапазоне [-90°, 90°].  Любой из argument "return" `ps12` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1054)

  Источник: [geodesic.h:276](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L276) · [geodesic.h:303](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_526003efb9fc7595).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_geninverse](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L303)

- [`geo\geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2363)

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

  **Форма вызова [`geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2363):**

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

  Источник: [geodesic.h:486](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L486) · [geodesic.h:550](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_d523970b980f6516).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_genposition](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L550)

- [`geo\geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2519)

  Укажите положение точки 3 либо по расстоянию, либо по длине дуги.

  **Форма вызова [`geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2519):**

  ```lm2
  geo\geodesic\geod_gensetdistance(input_l input_flags input_s13_a13)
  ```

  **Реализация C:** [geodesic.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-655)

  Источник: [geodesic.h:569](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L569) · [geodesic.h:584](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L584)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_6d51b443b7581cfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_gensetdistance](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L584)

- [`geo\geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2378)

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

  **Форма вызова [`geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2378):**

  ```lm2
  geo\geodesic\geod_init(input_g input_a input_f)
  ```

  **Реализация C:** [geodesic.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-302)

  Источник: [geodesic.h:138](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L138) · [geodesic.h:145](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_aa25a8704ef3bb24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_init](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L145)

- [`geo\geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2102)

  Решите обратную геодезическую задачу.

  **Пример из документации:**

  ```c
     struct geod_geodesic g;
     double s12;
     geod_init(&g, 6378137, 1/298.257223563);
     geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, 0, 0);
     printf("%.3f\n", s12);
  ```

  **Форма вызова [`geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2102):**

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

  Источник: [geodesic.h:233](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L233) · [geodesic.h:271](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_1ddf2392ac9cac68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_inverse](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L271)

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
          double: distance 0.0
          double: bearing 0.0
          double: endBearing 0.0
          double: latitude 0.0
          double: longitude 0.0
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

- [`geo\geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2446)

  Инициализируйте object geod_geodesicline с точки зрения обратной геодезической задачи.

  **Форма вызова [`geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2446):**

  ```lm2
  geo\geodesic\geod_inverseline(input_l input_g input_lat1 input_lon1 input_lat2 input_lon2 input_caps)
  ```

  **Реализация C:** [geodesic.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1068)

  Источник: [geodesic.h:412](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L412) · [geodesic.h:432](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_ca37107106eb5591).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_inverseline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L432)

- [`geo\geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2500)

  Инициализируйте object geod_geodesicline.

  **Форма вызова [`geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2500):**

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

  Источник: [geodesic.h:310](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L310) · [geodesic.h:349](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_7596259e58406e18).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_lineinit](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L349)

- [`geo\geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2284)

  Добавьте ребро к многоугольнику или полилинии.

  **Форма вызова [`geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2284):**

  ```lm2
  geo\geodesic\geod_polygon_addedge(input_g input_p input_azi input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  g и `p` должны быть инициализированы вызовами geod_init() и geod_polygon_init() соответственно.  Один и тот же `g` должен использоваться для всех точек и ребер многоугольника.  Это ничего не дает, если еще не добавлено ни одного балла.  field `lat` и `lon` в `p` указывают местоположение новой vertex.
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1847)

  Источник: [geodesic.h:637](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L637) · [geodesic.h:653](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_27244952222eeab7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_addedge](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L653)

- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2300)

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

  **Форма вызова [`geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2300):**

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

  Источник: [geodesic.h:615](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L615) · [geodesic.h:633](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L633)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_80429e3911b491b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_addpoint](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L633)

- [`geo\geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2551)

  Очистите многоугольник, позволяя начать новый многоугольник.

  **Форма вызова [`geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2551):**

  ```lm2
  geo\geodesic\geod_polygon_clear(input_p)
  ```

  **Реализация C:** [geodesic.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1819)

  Источник: [geodesic.h:608](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L608) · [geodesic.h:613](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_d7459d3e8916986e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_clear](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L613)

- [`geo\geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2267)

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

  **Форма вызова [`geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2267):**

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

  Источник: [geodesic.h:657](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L657) · [geodesic.h:702](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_3b3aaeb3065dffda).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_compute](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L702)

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
          double: radius 6371000.0
          double: pi 3.14159265358979323846
          geo\geodesic\struct_geod_geodesic: sphere
          geo\geodesic\struct_geod_polygon: triangle
          double: area 0.0
          double: perimeter 0.0
          geo\geod_init(@sphere radius 0.0)
          geo\geod_polygon_init(@triangle 0)
          geo\geod_polygon_addpoint(@sphere @triangle 0.0 0.0)
          geo\geod_polygon_addpoint(@sphere @triangle 0.0 90.0)
          geo\geod_polygon_addpoint(@sphere @triangle 90.0 0.0)
          geo\geodesic\unsigned_GEOD_DLL: vertices geo\geod_polygon_compute(@sphere @triangle 0 1 @area @perimeter)
          Standard\assert(vertices = 3)
          Standard\assert(math\fabs(area / (0.5 * pi * radius * radius) - 1.0) < 1e-12)
          Standard\assert(math\fabs(perimeter / (1.5 * pi * radius) - 1.0) < 1e-12)
          Standard\puts("vertices = 3; area = pi*R^2/2; perimeter = 3*pi*R/2")
          return: 0
  ```

  Контур содержит три вершины, охватывает одну восьмую поверхности сферы и имеет площадь πR²/2. Его три стороны — четверти больших окружностей, поэтому периметр равен 3πR/2.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-spherical-triangle.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgeodesic-spherical-triangle.lm3&lang=ru&ref=main#line-1)

- [`geo\geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2539)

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

  **Форма вызова [`geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2539):**

  ```lm2
  geo\geodesic\geod_polygon_init(input_p input_polylinep)
  ```

  **Реализация C:** [geodesic.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1814)

  Источник: [geodesic.h:587](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L587) · [geodesic.h:606](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_8080e962e56ab2a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_init](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L606)

- [`geo\geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2207)

  Возвращает результаты, предполагая, что предварительная конечная контрольная точка добавлена через азимут и расстояние; однако данные для контрольной точки не сохраняются. Это позволяет вам сообщать о текущих результатах по периметру и площади при перемещении пользователем курсора мыши. Для накопления данных для контрольной точки используется обычная арифметика с плавающей запятой; таким образом, возвращаемые площадь и периметр менее точны, чем при использовании geod_polygon_addedge() и geod_polygon_compute().

  **Результат:** количество очков.
  ********************************************************************

  **Форма вызова [`geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2207):**

  ```lm2
  geo\geodesic\geod_polygon_testedge(input_g input_p input_azi input_s input_reverse input_sign input_pA input_pP)
  ```

  **Реализация C:** [geodesic.c:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1932)

  Источник: [geodesic.h:739](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L739) · [geodesic.h:764](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L764)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_9f42006a5ac78ac8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_testedge](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L764)

- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2238)

  Возвращает результаты, предполагая, что добавлена предварительная финальная контрольная точка; однако данные для контрольной точки не сохраняются. Это позволяет вам сообщать о текущих результатах по периметру и площади при перемещении пользователем курсора мыши. Для накопления данных для контрольной точки используется обычная арифметика с плавающей запятой; таким образом, возвращаемые площадь и периметр менее точны, чем при использовании geod_polygon_addpoint() и geod_polygon_compute().

  **Результат:** количество очков.

  **Форма вызова [`geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2238):**

  ```lm2
  geo\geodesic\geod_polygon_testpoint(input_g input_p input_lat input_lon input_reverse input_sign input_pA input_pP)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  широта должна находиться в диапазоне [−90°, 90°].
  ********************************************************************

  </details>

  **Реализация C:** [geodesic.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1893)

  Источник: [geodesic.h:707](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L707) · [geodesic.h:733](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L733)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_b1ad9400e99ac427).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_testpoint](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L733)

- [`geo\geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2053)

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

  **Форма вызова [`geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2053):**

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

  Источник: [geodesic.h:770](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L770) · [geodesic.h:803](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L803)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_5d48fa951877e053).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygonarea](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L803)

- [`geo\geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2321)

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

  **Форма вызова [`geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2321):**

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

  Источник: [geodesic.h:438](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L438) · [geodesic.h:483](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_d166686d72f355ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_position](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L483)

- [`geo\geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2393)

  Укажите положение точки 3 с точки зрения расстояния.

  **Форма вызова [`geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2393):**

  ```lm2
  geo\geodesic\geod_setdistance(input_l input_s13)
  ```

  **Реализация C:** [geodesic.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-643)

  Источник: [geodesic.h:557](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L557) · [geodesic.h:567](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#method-capi_9ede2e257a1b2a28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_setdistance](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L567)

- [`geo\latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L3554)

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

  **Форма вызова [`latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L3554):**

  ```lm2
  geo\h3\latLngToCell(input_g input_res input_out)
  ```

  **Реализация C:** [h3Index.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1042)

  Источник: [h3api.h.in:234](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L234) · [index.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_d81ed50642d3e02d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: latLngToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L234)

- [`geo\minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4022)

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

  **Форма вызова [`minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4022):**

  ```lm2
  geo\minmea\minmea_tocoord(input_f)
  ```

  **Реализация в заголовке:** [minmea.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-293)

  Источник: [minmea.h:289](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L289) · [minmea.h:293](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_d7ad54cddeb8a504).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_tocoord](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293)

- [`geo\vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3187)

  **Форма вызова [`vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3187):**

  ```lm2
  geo\h3\vertexToLatLng(input_vertex input_point)
  ```

  **Реализация C:** [vertex.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-364)

  Источник: [h3api.h.in:815](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_5f918e1cda055832).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: vertexToLatLng](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L815)

<a id="example-capi_3932e2695b69a859"></a>
### Пример на LMX · `degsToRads`

Координаты записаны в градусах, а H3 принимает их в радианах. Переведём широту точки на экваторе.

```lm2
EquatorLatitude:
    return: double
    run:
        double: degrees 0.0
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
    @geo\geodesic\const_struct_geod_geodesic: earth
    @double: distance
    @double: azimuthA
    @double: azimuthB
    @double: reducedLength
    @double: scaleA
    @double: scaleB
    @double: area
    return: geo\geodesic\double_GEOD_DLL
    run:
        double: latA 0.0
        double: lonA 0.0
        double: latB 0.0
        double: lonB 0.0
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

  Источник: [shapefil.h:372](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372) · [shptree.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/shapelib/shptree.c#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_d3c56df7173035f8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPTreeFindLikelyShapes](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372)

- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_1e152f7c09b5ebbe)

  **Форма вызова `SHPSearchDiskTreeEx`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shptree.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-911)

  Источник: [shapefil.h:389](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_1e152f7c09b5ebbe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPSearchDiskTreeEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)

- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f0a5bf44ffab8850)

  **Форма вызова `SHPSearchDiskTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shptree.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-889)

  Источник: [shapefil.h:378](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f0a5bf44ffab8850).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPSearchDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)

- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_791a9652eb0b7669)

  **Форма вызова `SBNSearchDiskTreeInteger`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [sbnsearch.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-957)

  Источник: [shapefil.h:413](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_791a9652eb0b7669).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNSearchDiskTreeInteger](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)

- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_f530265a350a0308)

  **Форма вызова `SBNSearchDiskTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [sbnsearch.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-858)

  Источник: [shapefil.h:408](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f530265a350a0308).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNSearchDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)

- [`geo\rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4199)

  rtree_search выполняет поиск в дереве и перебирает каждый элемент, пересекающий предоставленный прямоугольник.

  **Форма вызова [`rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4199):**

  ```lm2
  geo\rtree\rtree_search(input_tr input_min input_max input_iter input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возврат false из iter остановит поиск.

  </details>

  **Реализация C:** [rtree.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-578)

  Источник: [rtree.h:62](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L62) · [rtree.h:66](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_56aedb6d5e9b2e25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_search](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)

  <a id="scenario-more_science_rectangle_search"></a>
  **Поиск объектов в прямоугольнике**

  Вставим в R-дерево два прямоугольника с идентификаторами 7 и 9. Запрос [0.5,0.5]–[1.5,1.5] пересекает только первый; обратный вызов считает совпадения и их идентификаторы.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/geospatial_rtree.lm2"

  RectangleSearch:
      return: int
      run:
          @geo\rtree\struct_rtree: tree geo\rtree_new()
          Standard\assert(tree != 0)
          [2]double: amin [0, 0]
          [2]double: amax [1, 1]
          [2]double: bmin [3, 3]
          [2]double: bmax [4, 4]
          [2]double: qmin [0.5, 0.5]
          [2]double: qmax [1.5, 1.5]
          int: first 7
          int: second 9
          [2]int: result [0, 0]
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

- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5266)

  **Форма вызова [`SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5266):**

  ```lm2
  geo\shapelib\SHPCheckBoundsOverlap(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <a id="worked-capi_37a064636768b6f6"></a>
  **Пример на LMX · `SHPCheckBoundsOverlap`**

  Сверим ответ `SHPCheckBoundsOverlap` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed geo\shapelib\SHPCheckBoundsOverlap(inputDoublePtr1 inputDoublePtr2 inputDoublePtr3 inputDoublePtr4 inputInt5)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [shptree.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-240)

  Источник: [shapefil.h:374](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374) · [shptree.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/shapelib/shptree.c#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_37a064636768b6f6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCheckBoundsOverlap](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374)

<a id="purpose-shapes"></a>
## Фигуры и границы

Операции сетки работают с индексами ячеек и их границами; операции shapefile — с объектами геометрии и открытыми файлами. Созданный объект и открытый файл имеют отдельные операции освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `h3`, `origin`, `destination`, `edge` | Индексы H3-ячеек либо направленного ребра между ними. |
| `polygon`, `geoPolygon`, `gp`, `res` | Многоугольник с координатами в радианах и разрешение H3 от 0 до 15. |
| `out`, `gb`, `originDestination`, `edges`, `size` | Места для результата: границы, пары ячеек, рёбра или число необходимых элементов. |
| `h3Set`, `numHexes` | Массив ячеек и число элементов при восстановлении границы набора. |

- [`geo\cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3093)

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

  **Форма вызова [`cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3093):**

  ```lm2
  geo\h3\cellToBoundary(input_h3 input_gp)
  ```

  **Реализация C:** [h3Index.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1211)

  Источник: [h3api.h.in:251](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L251) · [index.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_8a2a8688257b6f2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToBoundary](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L251)

- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2840)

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

  **Форма вызова [`cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2840):**

  ```lm2
  geo\h3\cellsToDirectedEdge(input_origin input_destination input_out)
  ```

  **Реализация C:** [directedEdge.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-132)

  Источник: [h3api.h.in:709](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L709) · [edge.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_bba38623cb312db4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellsToDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L709)

- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3526)

  **Форма вызова [`cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3526):**

  ```lm2
  geo\h3\cellsToLinkedMultiPolygon(input_h3Set input_numHexes input_out)
  ```

  **Реализация C:** [algos.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-1193)

  Источник: [h3api.h.in:343](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_753a9c285912854e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellsToLinkedMultiPolygon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L343)

- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3587)

  **Форма вызова [`destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3587):**

  ```lm2
  geo\h3\destroyLinkedMultiPolygon(input_polygon)
  ```

  **Реализация C:** [linkedGeo.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlinkedGeo.c&lang=ru#line-112)

  Источник: [h3api.h.in:348](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_9ee9eb243831f7d9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: destroyLinkedMultiPolygon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L348)

- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3082)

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

  **Форма вызова [`directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3082):**

  ```lm2
  geo\h3\directedEdgeToBoundary(input_edge input_gb)
  ```

  **Реализация C:** [directedEdge.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-258)

  Источник: [h3api.h.in:770](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L770) · [edge.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_39b7c8592f8646ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: directedEdgeToBoundary](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L770)

- [`geo\directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3105)

  **Форма вызова [`directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3105):**

  ```lm2
  geo\h3\directedEdgeToCells(input_edge input_originDestination)
  ```

  **Реализация C:** [directedEdge.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-214)

  Источник: [h3api.h.in:750](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L750)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_221d20f1c61f282c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: directedEdgeToCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L750)

- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3116)

  **Форма вызова [`getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3116):**

  ```lm2
  geo\h3\getDirectedEdgeDestination(input_edge input_out)
  ```

  **Реализация C:** [directedEdge.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-172)

  Источник: [h3api.h.in:739](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_50729cf5a7c770b4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getDirectedEdgeDestination](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L739)

- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3122)

  **Форма вызова [`getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3122):**

  ```lm2
  geo\h3\getDirectedEdgeOrigin(input_edge input_out)
  ```

  **Реализация C:** [directedEdge.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-156)

  Источник: [h3api.h.in:729](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L729)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_b0cec00ece02e716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getDirectedEdgeOrigin](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L729)

- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3599)

  **Форма вызова [`greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3599):**

  ```lm2
  geo\h3\greatCircleDistanceKm(input_a input_b)
  ```

  **Реализация C:** [latLng.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-199)

  Источник: [h3api.h.in:377](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_76877a60f679d8ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: greatCircleDistanceKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L377)

- [`geo\greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3605)

  **Форма вызова [`greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3605):**

  ```lm2
  geo\h3\greatCircleDistanceM(input_a input_b)
  ```

  **Реализация C:** [latLng.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-211)

  Источник: [h3api.h.in:381](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_23d24954330c976f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: greatCircleDistanceM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L381)

- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3611)

  **Форма вызова [`greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3611):**

  ```lm2
  geo\h3\greatCircleDistanceRads(input_a input_b)
  ```

  **Реализация C:** [latLng.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-171)

  Источник: [h3api.h.in:372](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_bee0d31ea285f2ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: greatCircleDistanceRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L372)

- [`geo\isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2704)

  **Форма вызова [`isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L2704):**

  ```lm2
  geo\h3\isValidDirectedEdge(input_edge)
  ```

  **Реализация C:** [directedEdge.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-189)

  Источник: [h3api.h.in:719](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L719)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_ca90ebd573a554e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isValidDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L719)

- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3463)

  **Форма вызова [`maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3463):**

  ```lm2
  geo\h3\maxPolygonToCellsSize(input_geoPolygon input_res input_flags input_out)
  ```

  <a id="worked-capi_184917989a2e6a8e"></a>
  **Пример на LMX · `maxPolygonToCellsSize`**

  Соберём входные данные для `maxPolygonToCellsSize` в одном описании метода.

  ```lm2
  ReadMaxPolygonToCellsSize:
      @geo\h3\const_GeoPolygon: geoPolygon
      int: res
      uint32_t: flags
      @int64_t: givenOut
      return: geo\h3\H3Error
      run:
          return: geo\h3\maxPolygonToCellsSize(geoPolygon res flags givenOut)
  ```

  При вызове `run` получим значение типа `H3Error`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [algos.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-880)

  Источник: [h3api.h.in:313](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_184917989a2e6a8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxPolygonToCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L313)

- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3478)

  **Форма вызова [`maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3478):**

  ```lm2
  geo\h3\maxPolygonToCellsSizeExperimental(input_polygon input_res input_flags input_out)
  ```

  **Реализация C:** [polyfill.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=ru#line-732)

  Источник: [h3api.h.in:329](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_c219833ef68684a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxPolygonToCellsSizeExperimental](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L329)

- [`geo\originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3139)

  **Форма вызова [`originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3139):**

  ```lm2
  geo\h3\originToDirectedEdges(input_origin input_edges)
  ```

  **Реализация C:** [directedEdge.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-234)

  Источник: [h3api.h.in:761](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L761)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_e0a76693bbd8bf53).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: originToDirectedEdges](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L761)

- [`geo\polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L3447)

  **Форма вызова [`polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L3447):**

  ```lm2
  geo\h3\polygonToCells(input_geoPolygon input_res input_flags input_out)
  ```

  **Реализация C:** [algos.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-1004)

  Источник: [h3api.h.in:318](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_e050cc2764f77753).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: polygonToCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L318)

- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3431)

  **Форма вызова [`polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L3431):**

  ```lm2
  geo\h3\polygonToCellsExperimental(input_polygon input_res input_flags input_size input_out)
  ```

  **Реализация C:** [polyfill.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=ru#line-700)

  Источник: [h3api.h.in:333](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_1db77bd830cba99e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: polygonToCellsExperimental](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L333)

- [`geo\reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3128)

  **Форма вызова [`reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3128):**

  ```lm2
  geo\h3\reverseDirectedEdge(input_edge input_out)
  ```

  **Реализация C:** [directedEdge.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-301)

  Источник: [h3api.h.in:780](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L780)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_fc3faceedced63bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: reverseDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L780)

- [`geo\rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4288)

  rtree_rect возвращает MBR.

  **Форма вызова [`rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4288):**

  ```lm2
  geo\rtree\rtree_rect(input_tr input_min input_max)
  ```

  **Реализация C:** [rtree.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-801)

  Источник: [rtree.h:101](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L101) · [rtree.h:102](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_2c0a805aa5987e82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_rect](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)

<a id="purpose-mesh"></a>
## Вершины ячеек сетки

| Аргументы | Назначение и использование |
| --- | --- |
| `origin`, `vertexNum` | Индекс ячейки H3 и локальный номер её вершины. |
| `vertex`, `edge`, `v1`, `v2` | Индекс вершины/ребра или номера вершин при переходе между представлениями. |
| `out`, `vertexes` | Место для индекса вершины или массива вершин ячейки. |

- [`geo\cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L2997)

  **Форма вызова [`cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L2997):**

  ```lm2
  geo\h3\cellToVertex(input_origin input_vertexNum input_out)
  ```

  **Реализация C:** [vertex.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-213)

  Источник: [h3api.h.in:788](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L788)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_3afc2e979db3e655).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToVertex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L788)

- [`geo\cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3150)

  **Форма вызова [`cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3150):**

  ```lm2
  geo\h3\cellToVertexes(input_origin input_vertexes)
  ```

  **Реализация C:** [vertex.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-301)

  Источник: [h3api.h.in:797](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L797)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_64e6a615579121e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToVertexes](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L797)

- [`geo\edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3164)

  **Форма вызова [`edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3164):**

  ```lm2
  geo\h3\edgeToVertexes(input_edge input_v1 input_v2)
  ```

  **Реализация C:** [vertex.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-327)

  Источник: [h3api.h.in:806](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L806)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_72b0185b62bb82c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: edgeToVertexes](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L806)

- [`geo\isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L2747)

  **Форма вызова [`isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L2747):**

  ```lm2
  geo\h3\isValidVertex(input_vertex)
  ```

  <a id="worked-capi_503af3039c6f7c7a"></a>
  **Пример на LMX · `isValidVertex`**

  Сверим ответ `isValidVertex` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed geo\h3\isValidVertex(vertex)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [vertex.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-396)

  Источник: [h3api.h.in:823](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L823)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_503af3039c6f7c7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isValidVertex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L823)

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Площадь, длина и расстояние вычисляются в системе единиц выбранного представления. Для геодезических линий форма Земли задаётся параметрами эллипсоида.

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `h3`, `edge`, `origin` | Ячейка, ребро или начальная ячейка H3, для которых вычисляется характеристика. |
| `res` | Разрешение H3 0–15 для средней площади/длины. |
| `k` | Радиус окрестности в числе шагов по сетке, а не физических единицах. |
| `out`, `length`, `distance`, `distances` | Места для результата; суффикс Km/M/Rads определяет единицы, площади используют их квадрат, grid-distance — число шагов. |

- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L3368)

  **Форма вызова [`getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L3368):**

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

  Источник: [h3api.h.in:419](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_aea13d36c02cf902).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getHexagonEdgeLengthAvgM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L419)

- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L3362)

  **Форма вызова [`getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L3362):**

  ```lm2
  geo\h3\getHexagonEdgeLengthAvgKm(input_res input_out)
  ```

  **Реализация C:** [latLng.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-253)

  Источник: [h3api.h.in:416](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_0ef3b135ec9247be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getHexagonEdgeLengthAvgKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L416)

- [`geo\edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3241)

  **Форма вызова [`edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3241):**

  ```lm2
  geo\h3\edgeLengthRads(input_edge input_length)
  ```

  **Реализация C:** [latLng.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-294)

  Источник: [h3api.h.in:427](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_7a345aaa22f0f387).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: edgeLengthRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L427)

- [`geo\edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3235)

  **Форма вызова [`edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3235):**

  ```lm2
  geo\h3\edgeLengthM(input_edge input_length)
  ```

  **Реализация C:** [latLng.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-331)

  Источник: [h3api.h.in:433](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_54ac056232976556).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: edgeLengthM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L433)

- [`geo\edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3229)

  **Форма вызова [`edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3229):**

  ```lm2
  geo\h3\edgeLengthKm(input_edge input_length)
  ```

  **Реализация C:** [latLng.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-318)

  Источник: [h3api.h.in:430](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_125de1f9af5be43f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: edgeLengthKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L430)

- [`geo\cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3252)

  **Форма вызова [`cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3252):**

  ```lm2
  geo\h3\cellAreaKm2(input_h input_out)
  ```

  **Реализация C:** [area.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-210)

  Источник: [h3api.h.in:405](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_3e51d32ced145ca7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellAreaKm2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L405)

- [`geo\cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3258)

  **Форма вызова [`cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3258):**

  ```lm2
  geo\h3\cellAreaM2(input_h input_out)
  ```

  **Реализация C:** [area.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-225)

  Источник: [h3api.h.in:408](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_333076c0a581afb8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellAreaM2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L408)

- [`geo\cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3264)

  **Форма вызова [`cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3264):**

  ```lm2
  geo\h3\cellAreaRads2(input_h input_out)
  ```

  **Реализация C:** [area.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-120)

  Источник: [h3api.h.in:401](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2103ceac69c8bbee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellAreaRads2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L401)

- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L3350)

  **Форма вызова [`getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L3350):**

  ```lm2
  geo\h3\getHexagonAreaAvgKm2(input_res input_out)
  ```

  **Реализация C:** [latLng.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-223)

  Источник: [h3api.h.in:390](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_8ab747714572200e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getHexagonAreaAvgKm2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L390)

- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L3356)

  **Форма вызова [`getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L3356):**

  ```lm2
  geo\h3\getHexagonAreaAvgM2(input_res input_out)
  ```

  **Реализация C:** [latLng.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-238)

  Источник: [h3api.h.in:393](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_89ee8c7c1488fff2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getHexagonAreaAvgM2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L393)

- [`geo\gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3013)

  **Форма вызова [`gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3013):**

  ```lm2
  geo\h3\gridDiskDistances(input_origin input_k input_out input_distances)
  ```

  **Реализация C:** [algos.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-222)

  Источник: [h3api.h.in:290](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_df231f6cd707e666).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDiskDistances](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L290)

- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3021)

  **Форма вызова [`gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3021):**

  ```lm2
  geo\h3\gridDiskDistancesSafe(input_origin input_k input_out input_distances)
  ```

  **Реализация C:** [algos.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-328)

  Источник: [h3api.h.in:273](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_b1ac80c3058d483a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDiskDistancesSafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L273)

- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3029)

  **Форма вызова [`gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3029):**

  ```lm2
  geo\h3\gridDiskDistancesUnsafe(input_origin input_k input_out input_distances)
  ```

  **Реализация C:** [algos.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-671)

  Источник: [h3api.h.in:267](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2f19d7530c33aa03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDiskDistancesUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L267)

- [`geo\gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L2881)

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

  **Форма вызова [`gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L2881):**

  ```lm2
  geo\h3\gridDistance(input_origin input_h3 input_distance)
  ```

  **Реализация C:** [localij.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-597)

  Источник: [h3api.h.in:831](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L831) · [distance.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_5baf05c450c4bb59).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDistance](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L831)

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

- [`geo\rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4335)

  rtree_clone мгновенно копирует btree.

  **Форма вызова [`rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4335):**

  ```lm2
  geo\rtree\rtree_clone(input_tr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта операция использует затенение/копирование при записи.

  </details>

  **Реализация C:** [rtree.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-792)

  Источник: [rtree.h:25](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L25) · [rtree.h:28](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_e17f29fd21dfb122).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_clone](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)

- [`geo\rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4324)

  rtree_count возвращает количество элементов в дереве.

  **Форма вызова [`rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4324):**

  ```lm2
  geo\rtree\rtree_count(input_tr)
  ```

  **Реализация C:** [rtree.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-627)

  Источник: [rtree.h:77](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L77) · [rtree.h:78](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_d9aef1298360f406).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_count](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)

- [`geo\rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4253)

  rtree_delete удаляет элемент из дерева.

  **Форма вызова [`rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4253):**

  ```lm2
  geo\rtree\rtree_delete(input_tr input_min input_max input_data)
  ```

  <a id="worked-capi_7a3095ca44af00de"></a>
  **Пример на LMX · `rtree_delete`**

  Сохраним ответ `rtree_delete` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag geo\rtree\rtree_delete(tr min max data)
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

  Источник: [rtree.h:80](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L80) · [rtree.h:87](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_7a3095ca44af00de).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_delete](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)

- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4236)

  rtree_delete_with_comparator удаляет элемент из дерева. При этом в дереве выполняется поиск элемента, содержащегося в предоставленном прямоугольнике, и выполняется сравнение его данных с предоставленными данными с помощью function сравнения. Первый найденный элемент удаляется.

  **Форма вызова [`rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4236):**

  ```lm2
  geo\rtree\rtree_delete_with_comparator(input_tr input_min input_max input_data input_compare input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает false, если системе не хватает memory.

  </details>

  **Реализация C:** [rtree.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-784)

  Источник: [rtree.h:89](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L89) · [rtree.h:95](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_884a07bfa7f092bb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_delete_with_comparator](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)

- [`geo\rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4344)

  rtree_free освобождает rtree

  **Форма вызова [`rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4344):**

  ```lm2
  geo\rtree\rtree_free(input_tr)
  ```

  **Реализация C:** [rtree.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-544)

  Источник: [rtree.h:22](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L22) · [rtree.h:23](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_249f3d97d609fe05).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_free](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)

- [`geo\rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4262)

  rtree_insert вставляет элемент в дерево.

  **Форма вызова [`rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4262):**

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

  Источник: [rtree.h:48](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L48) · [rtree.h:59](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_4d096ee227d83779).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_insert](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)

- [`geo\rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4313)

  rtree_new возвращает новое дерево.

  **Форма вызова [`rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4313):**

  ```lm2
  geo\rtree\rtree_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает NULL, если в системе недостаточно memory.

  </details>

  **Реализация C:** [rtree.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-470)

  Источник: [rtree.h:11](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L11) · [rtree.h:14](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_ccc9036738a89c4a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_new](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)

- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4181)

  rtree_new возвращает новое дерево с использованием специального allocator.

  **Форма вызова [`rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4181):**

  ```lm2
  geo\rtree\rtree_new_with_allocator(input_malloc input_free)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает NULL, если в системе недостаточно memory.

  </details>

  **Реализация C:** [rtree.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-457)

  Источник: [rtree.h:17](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L17) · [rtree.h:20](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_5fe0027fb179e342).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_new_with_allocator](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)

- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4350)

  устарел

  **Форма вызова [`rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4350):**

  ```lm2
  geo\rtree\rtree_opt_relaxed_atomics(input_tr)
  ```

  **Реализация C:** [rtree.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-809)

  Источник: [rtree.c:808](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.c#L808) · [rtree.h:105](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_2a90151301899328).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_opt_relaxed_atomics](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L106)

- [`geo\rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4213)

  rtree_scan перебирает каждый элемент в дереве.

  **Форма вызова [`rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4213):**

  ```lm2
  geo\rtree\rtree_scan(input_tr input_iter input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возврат false из iter остановит сканирование.

  </details>

  **Реализация C:** [rtree.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-617)

  Источник: [rtree.h:70](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L70) · [rtree.h:73](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_06279c98eef81c4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_scan](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)

- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4303)

  rtree_set_item_callbacks устанавливает клон элемента и бесплатные callback, которые будут вызываться внутри rtree при вставке и удалении элементов.

  **Форма вызова [`rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4303):**

  ```lm2
  geo\rtree\rtree_set_item_callbacks(input_tr input_clone input_free)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти callback не являются обязательными, но могут потребоваться программам, которым требуется поддержка копирования при записи с помощью function rtree_clone.

  function клонирования должна возвращать true, если клонирование удалось, или false, если в системе недостаточно memory.

  </details>

  **Реализация C:** [rtree.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-474)

  Источник: [rtree.h:30](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L30) · [rtree.h:38](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_28d05c0f42570c11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_set_item_callbacks](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)

- [`geo\rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4274)

  rtree_set_udata устанавливает пользовательские данные.

  **Форма вызова [`rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4274):**

  ```lm2
  geo\rtree\rtree_set_udata(input_tr input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать один раз после rtree_new() и использовать только для callback элементов, как определено в rtree_set_item_callbacks().

  </details>

  **Реализация C:** [rtree.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-131)

  Источник: [rtree.h:42](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L42) · [rtree.h:46](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#method-capi_12f5649112263d49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_set_udata](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)

<a id="example-capi_d9aef1298360f406"></a>
#### Пример на LMX · `rtree_count`

В пространственный индекс внесены два непересекающихся прямоугольника, от (0, 0) до (1, 1) и от (2, 2) до (3, 3). Узнаем размер индекса.

```lm2
IndexedObjects:
    @geo\rtree\const_struct_rtree: tree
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

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L4935)

  **Форма вызова [`DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L4935):**

  ```lm2
  geo\shapelib\DBFWriteAttributeDirectly(input_psDBF input_hEntity input_iField input_pValue)
  ```

  **Реализация C:** [dbfopen.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1516)

  Источник: [shapefil.h:556](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5972e37d939055b3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteAttributeDirectly](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)

- [`geo\DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L5046)

  **Форма вызова [`DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L5046):**

  ```lm2
  geo\shapelib\DBFCloneEmpty(input_psDBF input_pszFilename)
  ```

  **Реализация C:** [dbfopen.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1747)

  Источник: [shapefil.h:566](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_118b2ecd01496d0c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFCloneEmpty](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)

- [`geo\DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L4741)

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

  **Форма вызова [`DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L4741):**

  ```lm2
  geo\shapelib\DBFAddField(input_hDBF input_pszFieldName input_eType input_nWidth input_nDecimals)
  ```

  **Реализация C:** [dbfopen.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-786)

  Источник: [shapefil.h:505](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505) · [dbfcreate.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e62ed04d199d72a8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFAddField](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505)

- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4759)

  **Форма вызова [`DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4759):**

  ```lm2
  geo\shapelib\DBFAddNativeFieldType(input_hDBF input_pszFieldName input_chType input_nWidth input_nDecimals)
  ```

  **Реализация C:** [dbfopen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-831)

  Источник: [shapefil.h:508](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_6311a53e49a54560).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFAddNativeFieldType](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)

- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L4813)

  **Форма вызова [`DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L4813):**

  ```lm2
  geo\shapelib\DBFAlterFieldDefn(input_psDBF input_iField input_pszFieldName input_chType input_nWidth input_nDecimals)
  ```

  **Реализация C:** [dbfopen.c:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2191)

  Источник: [shapefil.h:516](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f2143ce33fd2ba06).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFAlterFieldDefn](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)

- [`geo\DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L4476)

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

  **Форма вызова [`DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L4476):**

  ```lm2
  geo\shapelib\DBFClose(input_hDBF)
  ```

  **Реализация C:** [dbfopen.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-594)

  Источник: [shapefil.h:569](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569) · [dbfadd.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_69b74a21db160888).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFClose](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569)

- [`geo\DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L4711)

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

  **Форма вызова [`DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L4711):**

  ```lm2
  geo\shapelib\DBFCreate(input_pszDBFFile)
  ```

  **Реализация C:** [dbfopen.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-643)

  Источник: [shapefil.h:496](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496) · [dbfcreate.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_43432f4ea6b843f3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFCreate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496)

- [`geo\DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L4702)

  **Форма вызова [`DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L4702):**

  ```lm2
  geo\shapelib\DBFCreateEx(input_pszDBFFile input_pszCodePage)
  ```

  **Реализация C:** [dbfopen.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-654)

  Источник: [shapefil.h:497](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_1f800c34a0e6a274).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFCreateEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)

- [`geo\DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5157)

  **Форма вызова [`DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5157):**

  ```lm2
  geo\shapelib\DBFCreateLL(input_pszDBFFile input_pszCodePage input_psHooks)
  ```

  **Реализация C:** [dbfopen.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-670)

  Источник: [shapefil.h:499](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_bbbc9d39eeb277e8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFCreateLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)

- [`geo\DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4783)

  **Форма вызова [`DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4783):**

  ```lm2
  geo\shapelib\DBFDeleteField(input_hDBF input_iField)
  ```

  **Реализация C:** [dbfopen.c:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1917)

  Источник: [shapefil.h:512](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e112e7e5653669c7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFDeleteField](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)

- [`geo\DBFGetCodePage`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_9ad92e988e9cfd97)

  **Форма вызова `DBFGetCodePage`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [dbfopen.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1904)

  Источник: [shapefil.h:573](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_9ad92e988e9cfd97).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetCodePage](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)

- [`geo\DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L4603)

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

  **Форма вызова [`DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L4603):**

  ```lm2
  geo\shapelib\DBFGetFieldCount(input_psDBF)
  ```

  **Реализация C:** [dbfopen.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1304)

  Источник: [shapefil.h:503](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503) · [dbfadd.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_cf7b23ed3f7790a9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetFieldCount](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503)

- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L5035)

  **Форма вызова [`DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L5035):**

  ```lm2
  geo\shapelib\DBFGetFieldIndex(input_psDBF input_pszFieldName)
  ```

  **Реализация C:** [dbfopen.c:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1824)

  Источник: [shapefil.h:524](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_d524bfcb5be7ea8c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetFieldIndex](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)

- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5101)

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

  **Форма вызова [`DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5101):**

  ```lm2
  geo\shapelib\DBFGetFieldInfo(input_psDBF input_iField input_pszFieldName input_pnWidth input_pnDecimals)
  ```

  **Реализация C:** [dbfopen.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1328)

  Источник: [shapefil.h:520](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520) · [dbfadd.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_dd4e9e59dd08320b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetFieldInfo](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520)

- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5058)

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

  **Форма вызова [`DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5058):**

  ```lm2
  geo\shapelib\DBFGetNativeFieldType(input_hDBF input_iField)
  ```

  **Реализация C:** [dbfopen.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1808)

  Источник: [shapefil.h:571](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571) · [dbfdump.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_7dd94e292b6d6e8d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetNativeFieldType](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571)

- [`geo\DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L4608)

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

  **Форма вызова [`DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L4608):**

  ```lm2
  geo\shapelib\DBFGetRecordCount(input_psDBF)
  ```

  <a id="worked-capi_f8c7fffdff3fb2f1"></a>
  **Пример на LMX · `DBFGetRecordCount`**

  Сравним результат `DBFGetRecordCount` с порогом 16, включая саму границу.

  ```lm2
  int: measured geo\shapelib\DBFGetRecordCount(psDBF)
  int: atLeast16 measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [dbfopen.c:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1315)

  Источник: [shapefil.h:504](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504) · [dbfadd.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f8c7fffdff3fb2f1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFGetRecordCount](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504)

- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L5083)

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

  **Форма вызова [`DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L5083):**

  ```lm2
  geo\shapelib\DBFIsAttributeNULL(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1286)

  Источник: [shapefil.h:537](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537) · [dbfdump.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_1cd9ebcaca83029b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFIsAttributeNULL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537)

- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L5069)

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

  **Форма вызова [`DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L5069):**

  ```lm2
  geo\shapelib\DBFIsRecordDeleted(input_psDBF input_iShape)
  ```

  **Реализация C:** [dbfopen.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1845)

  Источник: [shapefil.h:562](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562) · [dbfdump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_19f0b0ac9cd76dc8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFIsRecordDeleted](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562)

- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4887)

  **Форма вызова [`DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4887):**

  ```lm2
  geo\shapelib\DBFMarkRecordDeleted(input_psDBF input_iShape input_bIsDeleted)
  ```

  **Реализация C:** [dbfopen.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1869)

  Источник: [shapefil.h:563](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_2ed6d5cb1774045e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFMarkRecordDeleted](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)

- [`geo\DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L4691)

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

  **Форма вызова [`DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L4691):**

  ```lm2
  geo\shapelib\DBFOpen(input_pszDBFFile input_pszAccess)
  ```

  **Реализация C:** [dbfopen.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-304)

  Источник: [shapefil.h:488](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L488) · [shapefil.h:491](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5bac70c4629dca64).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFOpen](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491)

- [`geo\DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5144)

  **Форма вызова [`DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5144):**

  ```lm2
  geo\shapelib\DBFOpenLL(input_pszDBFFile input_pszAccess input_psHooks)
  ```

  **Реализация C:** [dbfopen.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-337)

  Источник: [shapefil.h:493](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_ed7a8a5e03b1f371).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFOpenLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)

- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4841)

  **Форма вызова [`DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4841):**

  ```lm2
  geo\shapelib\DBFReadDateAttribute(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1195)

  Источник: [shapefil.h:535](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_bfa5338d8e437c00).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadDateAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)

- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4854)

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

  **Форма вызова [`DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4854):**

  ```lm2
  geo\shapelib\DBFReadDoubleAttribute(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1151)

  Источник: [shapefil.h:529](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529) · [dbfdump.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_3510e59544563123).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadDoubleAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529)

- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4867)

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

  **Форма вызова [`DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4867):**

  ```lm2
  geo\shapelib\DBFReadIntegerAttribute(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1133)

  Источник: [shapefil.h:527](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527) · [dbfdump.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_716cc2a20e8c852a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadIntegerAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527)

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

  Источник: [shapefil.h:534](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534) · [dbfdump.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e6eb346035c2fa30).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadLogicalAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534)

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

  Источник: [shapefil.h:532](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532) · [dbfdump.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_bbb4707e8936138d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadStringAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532)

- [`geo\DBFReadTuple`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_a6f5a02774453f3e)

  **Форма вызова `DBFReadTuple`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [dbfopen.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1729)

  Источник: [shapefil.h:558](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_a6f5a02774453f3e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReadTuple](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)

- [`geo\DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L4771)

  **Форма вызова [`DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L4771):**

  ```lm2
  geo\shapelib\DBFReorderFields(input_psDBF input_panMap)
  ```

  **Реализация C:** [dbfopen.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2045)

  Источник: [shapefil.h:514](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_0abc0284029bac60).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFReorderFields](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)

- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L4981)

  **Форма вызова [`DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L4981):**

  ```lm2
  geo\shapelib\DBFSetLastModifiedDate(input_psDBF input_nYYSince1900 input_nMM input_nDD)
  ```

  **Реализация C:** [dbfopen.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-290)

  Источник: [shapefil.h:575](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_1f93d707183c4eb5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFSetLastModifiedDate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)

- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4793)

  **Форма вызова [`DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4793):**

  ```lm2
  geo\shapelib\DBFSetWriteEndOfFileChar(input_psDBF input_bWriteFlag)
  ```

  **Реализация C:** [dbfopen.c:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-2464)

  Источник: [shapefil.h:578](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_623f678b414e0653).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFSetWriteEndOfFileChar](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)

- [`geo\DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L4481)

  **Форма вызова [`DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L4481):**

  ```lm2
  geo\shapelib\DBFUpdateHeader(input_hDBF)
  ```

  **Реализация C:** [dbfopen.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-256)

  Источник: [shapefil.h:570](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_3c5a2d8e9b7ed53a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFUpdateHeader](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)

- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4997)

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

  **Форма вызова [`DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4997):**

  ```lm2
  geo\shapelib\DBFWriteDateAttribute(input_hDBF input_iShape input_iField input_dateFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1653)

  Источник: [shapefil.h:553](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553) · [dbfadd.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_b580c8c6eb4a9194).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteDateAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553)

- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4951)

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

  **Форма вызова [`DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4951):**

  ```lm2
  geo\shapelib\DBFWriteDoubleAttribute(input_hDBF input_iShape input_iField input_dFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1586)

  Источник: [shapefil.h:542](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542) · [dbfadd.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e5c0acacfee7701e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteDoubleAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542)

  <a id="scenario-more_science_attribute_table_roundtrip"></a>
  **Запись таблицы атрибутов Shapefile**

  Создадим DBF-таблицу атрибутов с числовым полем HEIGHT и запишем значение 31.25. Закроем таблицу и заново откроем её для чтения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/geospatial_shapelib.lm2"

  AttributeTableRoundtrip:
      return: int
      run:
          geo\shapelib\DBFHandle: table geo\DBFCreate("attributes.dbf")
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

- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4967)

  **Форма вызова [`DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4967):**

  ```lm2
  geo\shapelib\DBFWriteIntegerAttribute(input_hDBF input_iShape input_iField input_nFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1599)

  Источник: [shapefil.h:540](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_9293fdbbd018212a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteIntegerAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)

- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4903)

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

  **Форма вызова [`DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4903):**

  ```lm2
  geo\shapelib\DBFWriteLogicalAttribute(input_hDBF input_iShape input_iField input_lFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1639)

  Источник: [shapefil.h:550](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550) · [dbfadd.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_a1fb3a21a8baaaf0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteLogicalAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550)

- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4874)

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

  **Форма вызова [`DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4874):**

  ```lm2
  geo\shapelib\DBFWriteNULLAttribute(input_hDBF input_iShape input_iField)
  ```

  **Реализация C:** [dbfopen.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1628)

  Источник: [shapefil.h:547](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547) · [dbfadd.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_e04316de78b858f3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteNULLAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547)

- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4919)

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

  **Форма вызова [`DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4919):**

  ```lm2
  geo\shapelib\DBFWriteStringAttribute(input_hDBF input_iShape input_iField input_pszFieldValue)
  ```

  **Реализация C:** [dbfopen.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1614)

  Источник: [shapefil.h:544](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544) · [dbfadd.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_3a6e4069fc0c46fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteStringAttribute](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544)

- [`geo\DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L4827)

  **Форма вызова [`DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L4827):**

  ```lm2
  geo\shapelib\DBFWriteTuple(input_psDBF input_hEntity input_pRawTuple)
  ```

  **Реализация C:** [dbfopen.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fdbfopen.c&lang=ru#line-1677)

  Источник: [shapefil.h:559](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5b96a251d6b58187).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: DBFWriteTuple](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)

<a id="example-capi_cf7b23ed3f7790a9"></a>
#### Пример на LMX · `DBFGetFieldCount`

В открытой таблице атрибутов DBF есть текстовое поле `NAME` и числовое поле `VALUE`. Узнаем число столбцов до чтения строк.

```lm2
ColumnCount:
    geo\shapelib\const_DBFHandle: dbf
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

- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5313)

  **Форма вызова [`SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5313):**

  ```lm2
  geo\shapelib\SASetupDefaultHooks(input_psHooks)
  ```

  **Реализация C:** [safileio.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=ru#line-91)

  Источник: [shapefil.h:154](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_47bba231084448d8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SASetupDefaultHooks](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)

- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5318)

  **Форма вызова [`SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5318):**

  ```lm2
  geo\shapelib\SASetupUtf8Hooks(input_psHooks)
  ```

  **Реализация C:** [safileio.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsafileio.c&lang=ru#line-172)

  Источник: [shapefil.h:156](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_f8a996e87e68f258).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SASetupUtf8Hooks](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)

- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4510)

  **Форма вызова [`SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4510):**

  ```lm2
  geo\shapelib\SBNCloseDiskTree(input_hSBN)
  ```

  **Реализация C:** [sbnsearch.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-498)

  Источник: [shapefil.h:405](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_4c3a95578d51f3cf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNCloseDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)

- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5248)

  **Форма вызова [`SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5248):**

  ```lm2
  geo\shapelib\SBNOpenDiskTree(input_pszSBNFilename input_psHooks)
  ```

  **Реализация C:** [sbnsearch.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-123)

  Источник: [shapefil.h:402](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_04ea363aa761df7f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNOpenDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)

- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5355)

  **Форма вызова [`SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5355):**

  ```lm2
  geo\shapelib\SBNSearchFreeIds(input_panShapeId)
  ```

  **Реализация C:** [sbnsearch.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fsbnsearch.c&lang=ru#line-1015)

  Источник: [shapefil.h:417](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_fbd910666f5636af).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SBNSearchFreeIds](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)

- [`geo\SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L4539)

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

  **Форма вызова [`SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L4539):**

  ```lm2
  geo\shapelib\SHPClose(input_hSHP)
  ```

  **Реализация C:** [shpopen.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-896)

  Источник: [shapefil.h:316](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316) · [shprewind.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_68ee366bec06b40a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPClose](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316)

- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4583)

  **Форма вызова [`SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L4583):**

  ```lm2
  geo\shapelib\SHPCloseDiskTree(input_hDiskTree)
  ```

  **Реализация C:** [shptree.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-704)

  Источник: [shapefil.h:386](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_8f4de9ef3c1ecd4a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCloseDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)

- [`geo\SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5327)

  **Форма вызова [`SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5327):**

  ```lm2
  geo\shapelib\SHPComputeExtents(input_psObject)
  ```

  **Реализация C:** [shpopen.c:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1203)

  Источник: [shapefil.h:304](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_b2ed158928c6df30).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPComputeExtents](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)

- [`geo\SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5211)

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

  **Форма вызова [`SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5211):**

  ```lm2
  geo\shapelib\SHPCreate(input_pszShapeFile input_nShapeType)
  ```

  **Реализация C:** [shpopen.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-992)

  Источник: [shapefil.h:292](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292) · [shprewind.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_11a4e0339e3e6710).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreate](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292)

- [`geo\SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5225)

  **Форма вызова [`SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5225):**

  ```lm2
  geo\shapelib\SHPCreateLL(input_pszShapeFile input_nShapeType input_psHooks)
  ```

  **Реализация C:** [shpopen.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1008)

  Источник: [shapefil.h:293](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_7eeca180b22e557a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreateLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)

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

  Источник: [shapefil.h:306](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306) · [shpadd.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpadd.c#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_b3659026b8636f48).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreateObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306)

- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_0566945f89c56218)

  **Форма вызова `SHPCreateSimpleObject`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shpopen.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1376)

  Источник: [shapefil.h:311](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_0566945f89c56218).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreateSimpleObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)

- [`geo\SHPCreateTree`](../../docs/core_catalog/bindings/help/geospatial_shapelib.md#method-capi_31ecc794d54302bf)

  **Форма вызова `SHPCreateTree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для объявления в скобках не определена цель

  **Реализация C:** [shptree.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-80)

  Источник: [shapefil.h:361](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_31ecc794d54302bf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPCreateTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)

- [`geo\SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5332)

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

  **Форма вызова [`SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5332):**

  ```lm2
  geo\shapelib\SHPDestroyObject(input_psObject)
  ```

  **Реализация C:** [shpopen.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2859)

  Источник: [shapefil.h:303](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303) · [shprewind.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_7a08f69b99bbac8d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPDestroyObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303)

- [`geo\SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5341)

  **Форма вызова [`SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5341):**

  ```lm2
  geo\shapelib\SHPDestroyTree(input_hTree)
  ```

  **Реализация C:** [shptree.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-227)

  Источник: [shapefil.h:363](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5b182e810949179a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPDestroyTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)

- [`geo\SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5130)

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

  **Форма вызова [`SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5130):**

  ```lm2
  geo\shapelib\SHPGetInfo(input_hSHP input_pnEntities input_pnShapeType input_padfMinBound input_padfMaxBound)
  ```

  **Реализация C:** [shpopen.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-963)

  Источник: [shapefil.h:295](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295) · [shprewind.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_9b7c26a8f172ed1b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPGetInfo](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295)

- [`geo\SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L4723)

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

  **Форма вызова [`SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L4723):**

  ```lm2
  geo\shapelib\SHPOpen(input_pszShapeFile input_pszAccess)
  ```

  <a id="worked-capi_b18d30bf83dba872"></a>
  **Пример на LMX · `SHPOpen`**

  Соберём входные данные для `SHPOpen` в одном описании метода.

  ```lm2
  ReadSHPOpen:
      const_char_ptr: pszShapeFile
      const_char_ptr: pszAccess
      return: geo\shapelib\SHPHandle
      run:
          return: geo\shapelib\SHPOpen(pszShapeFile pszAccess)
  ```

  При вызове `run` получим значение типа `SHPHandle`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [shpopen.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-225)

  Источник: [shapefil.h:272](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L272) · [shapefil.h:273](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_b18d30bf83dba872).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPOpen](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273)

- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5237)

  **Форма вызова [`SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5237):**

  ```lm2
  geo\shapelib\SHPOpenDiskTree(input_pszQIXFilename input_psHooks)
  ```

  **Реализация C:** [shptree.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-674)

  Источник: [shapefil.h:383](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_8a06921562df298b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPOpenDiskTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)

- [`geo\SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5170)

  **Форма вызова [`SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5170):**

  ```lm2
  geo\shapelib\SHPOpenLL(input_pszShapeFile input_pszAccess input_psHooks)
  ```

  **Реализация C:** [shpopen.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-259)

  Источник: [shapefil.h:275](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_8937de5c81c6209b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPOpenLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)

- [`geo\SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5199)

  **Форма вызова [`SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5199):**

  ```lm2
  geo\shapelib\SHPOpenLLEx(input_pszShapeFile input_pszAccess input_psHooks input_bRestoreSHX)
  ```

  **Реализация C:** [shpopen.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-630)

  Источник: [shapefil.h:278](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_8c58646909f7a763).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPOpenLLEx](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)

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

  Источник: [shapefil.h:320](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320) · [shpdump.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_991d29616347106a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPPartTypeName](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320)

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

  Источник: [shapefil.h:299](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299) · [shprewind.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_2fe98898c5771bee).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPReadObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299)

- [`geo\SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5183)

  **Форма вызова [`SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5183):**

  ```lm2
  geo\shapelib\SHPRestoreSHX(input_pszShapeFile input_pszAccess input_psHooks)
  ```

  **Реализация C:** [shpopen.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-653)

  Источник: [shapefil.h:282](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_55725f896c611139).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPRestoreSHX](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)

- [`geo\SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5113)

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

  **Форма вызова [`SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5113):**

  ```lm2
  geo\shapelib\SHPRewindObject(input_hSHP input_psObject)
  ```

  **Реализация C:** [shpopen.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-2999)

  Источник: [shapefil.h:314](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314) · [shprewind.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_25914c3275f012fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPRewindObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314)

- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L5009)

  type. Запрещено освобождать под рукой любой из member-pointer structure SHPObject.

  **Форма вызова [`SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L5009):**

  ```lm2
  geo\shapelib\SHPSetFastModeReadObject(input_hSHP input_bFastMode)
  ```

  **Реализация C:** [shpopen.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-942)

  Источник: [shpopen.c:941](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shpopen.c#L941) · [shapefil.h:289](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_a0282fee59cb9890).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPSetFastModeReadObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L290)

- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5304)

  **Форма вызова [`SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5304):**

  ```lm2
  geo\shapelib\SHPTreeAddShapeId(input_hTree input_psObject)
  ```

  **Реализация C:** [shptree.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-488)

  Источник: [shapefil.h:367](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_5f7510919ab37825).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPTreeAddShapeId](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)

- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5346)

  **Форма вызова [`SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5346):**

  ```lm2
  geo\shapelib\SHPTreeTrimExtraNodes(input_hTree)
  ```

  **Реализация C:** [shptree.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-659)

  Источник: [shapefil.h:369](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_85395151d9e10ae6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPTreeTrimExtraNodes](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)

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

  Источник: [shapefil.h:319](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319) · [shpdump.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_613f2e10d654faa4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPTypeName](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319)

- [`geo\SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L4544)

  **Форма вызова [`SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L4544):**

  ```lm2
  geo\shapelib\SHPWriteHeader(input_hSHP)
  ```

  **Реализация C:** [shpopen.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-62)

  Источник: [shapefil.h:317](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_6f7d8482a9651d68).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPWriteHeader](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)

- [`geo\SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L5023)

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

  **Форма вызова [`SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L5023):**

  ```lm2
  geo\shapelib\SHPWriteObject(input_hSHP input_iShape input_psObject)
  ```

  **Реализация C:** [shpopen.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshpopen.c&lang=ru#line-1390)

  Источник: [shapefil.h:300](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300) · [shprewind.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_230f57fb958e9660).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPWriteObject](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300)

- [`geo\SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5278)

  **Форма вызова [`SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5278):**

  ```lm2
  geo\shapelib\SHPWriteTree(input_hTree input_pszFilename)
  ```

  **Реализация C:** [shptree.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-1042)

  Источник: [shapefil.h:365](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_4f9b22497cf685ed).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPWriteTree](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)

- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5292)

  **Форма вызова [`SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5292):**

  ```lm2
  geo\shapelib\SHPWriteTreeLL(input_hTree input_pszFilename input_psHooks)
  ```

  **Реализация C:** [shptree.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fshapelib%2Fshptree.c&lang=ru#line-1055)

  Источник: [shapefil.h:393](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#method-capi_82676b43bf6f6f65).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Shapefile](https://ru.wikipedia.org/wiki/Shapefile) · [Репозиторий: shapelib: SHPWriteTreeLL](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)

<a id="family-grid"></a>
### Ячейки географической сетки

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `h3`, `origin`, `start`, `end`, `destination`, `parent`, `child` | Индексы H3-ячеек для обращения к соседям, маршрутам и иерархии. |
| `res`, `parentRes`, `childRes` | Разрешение H3 0–15: у родителя меньше, у потомка больше. |
| `k` | Радиус поиска в шагах по сетке. |
| `h3Set`, `numHexes`, `compactedSet`, `numCompacted`, `children`, `out` | Входные/выходные наборы ячеек и их размеры; размер массива результата сначала получают соответствующим size-запросом. |
| `str`, `childPos` | Текстовый H3-индекс или порядковая позиция потомка в иерархии. |

- [`geo\areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L2867)

  **Форма вызова [`areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L2867):**

  ```lm2
  geo\h3\areNeighborCells(input_origin input_destination input_out)
  ```

  **Реализация C:** [directedEdge.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-38)

  Источник: [h3api.h.in:699](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_f066040a58337ee6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: areNeighborCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L699)

- [`geo\cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2924)

  **Форма вызова [`cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2924):**

  ```lm2
  geo\h3\cellToCenterChild(input_h input_childRes input_child)
  ```

  **Реализация C:** [h3Index.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-536)

  Источник: [h3api.h.in:616](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_24d3ff62be974c3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToCenterChild](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L616)

- [`geo\cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L3057)

  **Форма вызова [`cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L3057):**

  ```lm2
  geo\h3\cellToChildPos(input_child input_parentRes input_out)
  ```

  **Реализация C:** [h3Index.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1387)

  Источник: [h3api.h.in:626](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_af917a3d95a1071f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToChildPos](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L626)

- [`geo\cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2937)

  **Форма вызова [`cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2937):**

  ```lm2
  geo\h3\cellToChildren(input_h input_childRes input_children)
  ```

  **Реализация C:** [h3Index.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-499)

  Источник: [h3api.h.in:606](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_ce305b84260d8c92).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToChildren](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L606)

- [`geo\cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L3070)

  **Форма вызова [`cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L3070):**

  ```lm2
  geo\h3\cellToChildrenSize(input_h input_childRes input_out)
  ```

  **Реализация C:** [h3Index.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-460)

  Источник: [h3api.h.in:602](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_35d29cbc456ab3eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToChildrenSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L602)

- [`geo\cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L2910)

  **Форма вызова [`cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L2910):**

  ```lm2
  geo\h3\cellToLocalIj(input_origin input_h3 input_mode input_out)
  ```

  **Реализация C:** [localij.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-536)

  Источник: [h3api.h.in:853](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L853)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_44dcf5cef7bc75fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToLocalIj](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L853)

- [`geo\cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2950)

  **Форма вызова [`cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2950):**

  ```lm2
  geo\h3\cellToParent(input_h input_parentRes input_parent)
  ```

  **Реализация C:** [h3Index.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-416)

  Источник: [h3api.h.in:592](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_bd4a8e78ad46336b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToParent](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L592)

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

- [`geo\childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L3310)

  **Форма вызова [`childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L3310):**

  ```lm2
  geo\h3\childPosToCell(input_childPos input_parent input_childRes input_child)
  ```

  **Реализация C:** [h3Index.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1467)

  Источник: [h3api.h.in:636](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L636)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_dfe68878f3b85f2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: childPosToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L636)

- [`geo\compactCells`](../../docs/core_catalog/bindings/geo.lm2#L3540)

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

  **Форма вызова [`compactCells`](../../docs/core_catalog/bindings/geo.lm2#L3540):**

  ```lm2
  geo\h3\compactCells(input_h3Set input_compactedSet input_numHexes)
  ```

  **Реализация C:** [h3Index.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-556)

  Источник: [h3api.h.in:645](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L645) · [compactCells.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_f6eeb618b6eec915).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: compactCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L645)

- [`geo\constructCell`](../../docs/core_catalog/bindings/geo.lm2#L3326)

  **Форма вызова [`constructCell`](../../docs/core_catalog/bindings/geo.lm2#L3326):**

  ```lm2
  geo\h3\constructCell(input_res input_baseCellNumber input_digits input_out)
  ```

  **Реализация C:** [h3Index.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-135)

  Источник: [h3api.h.in:545](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L545)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_266e7c3c6efa36af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: constructCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L545)

- [`geo\describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L2684)

  **Форма вызова [`describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L2684):**

  ```lm2
  geo\h3\describeH3Error(input_err)
  ```

  **Реализация C:** [h3Index.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-74)

  Источник: [h3api.h.in:121](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_0a6b17b8e1d27366).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: describeH3Error](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L121)

- [`geo\getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L2713)

  **Форма вызова [`getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L2713):**

  ```lm2
  geo\h3\getBaseCellNumber(input_h)
  ```

  <a id="worked-capi_31873a8f9b583c71"></a>
  **Пример на LMX · `getBaseCellNumber`**

  Сравним результат `getBaseCellNumber` с порогом 16, включая саму границу.

  ```lm2
  int: measured geo\h3\getBaseCellNumber(h)
  int: atLeast16 measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [h3Index.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-98)

  Источник: [h3api.h.in:524](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_31873a8f9b583c71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getBaseCellNumber](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L524)

- [`geo\getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3276)

  **Форма вызова [`getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3276):**

  ```lm2
  geo\h3\getIcosahedronFaces(input_h3 input_out)
  ```

  **Реализация C:** [h3Index.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1249)

  Источник: [h3api.h.in:691](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L691)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_60cd446ca5aea357).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getIcosahedronFaces](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L691)

- [`geo\getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L3043)

  **Форма вызова [`getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L3043):**

  ```lm2
  geo\h3\getIndexDigit(input_h input_res input_out)
  ```

  **Реализация C:** [h3Index.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-116)

  Источник: [h3api.h.in:535](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_51284a83e2fcf941).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getIndexDigit](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L535)

- [`geo\getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L3397)

  **Форма вызова [`getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L3397):**

  ```lm2
  geo\h3\getNumCells(input_res input_out)
  ```

  **Реализация C:** [latLng.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-279)

  Источник: [h3api.h.in:482](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_956c9057ed34f8f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getNumCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L482)

- [`geo\getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L3338)

  **Форма вызова [`getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L3338):**

  ```lm2
  geo\h3\getPentagons(input_res input_out)
  ```

  **Реализация C:** [h3Index.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1337)

  Источник: [h3api.h.in:504](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_4c8b23956a5abace).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getPentagons](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L504)

- [`geo\getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3578)

  **Форма вызова [`getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3578):**

  ```lm2
  geo\h3\getRes0Cells(input_out)
  ```

  **Реализация C:** [baseCells.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=ru#line-931)

  Источник: [h3api.h.in:493](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_4f07fc1f9ab79720).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getRes0Cells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L493)

- [`geo\getResolution`](../../docs/core_catalog/bindings/geo.lm2#L2718)

  **Форма вызова [`getResolution`](../../docs/core_catalog/bindings/geo.lm2#L2718):**

  ```lm2
  geo\h3\getResolution(input_h)
  ```

  **Реализация C:** [h3Index.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-87)

  Источник: [h3api.h.in:513](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_8e6b9f63e55b313d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getResolution](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L513)

- [`geo\gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L2963)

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

  **Форма вызова [`gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L2963):**

  ```lm2
  geo\h3\gridDisk(input_origin input_k input_out)
  ```

  **Реализация C:** [algos.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-201)

  Источник: [h3api.h.in:281](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L281) · [neighbors.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_fc3c954075692378).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDisk](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L281)

- [`geo\gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2970)

  **Форма вызова [`gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2970):**

  ```lm2
  geo\h3\gridDiskUnsafe(input_origin input_k input_out)
  ```

  **Реализация C:** [algos.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-649)

  Источник: [h3api.h.in:262](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_f739fc4c8ebe7ee0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDiskUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L262)

- [`geo\gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3413)

  **Форма вызова [`gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3413):**

  ```lm2
  geo\h3\gridDisksUnsafe(input_h3Set input_length input_k input_out)
  ```

  **Реализация C:** [algos.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-767)

  Источник: [h3api.h.in:277](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_575e3033f7fd3a21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDisksUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L277)

- [`geo\gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L2853)

  **Форма вызова [`gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L2853):**

  ```lm2
  geo\h3\gridPathCells(input_start input_end input_out)
  ```

  **Реализация C:** [localij.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-768)

  Источник: [h3api.h.in:844](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L844)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_dd0aafced9f18e7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridPathCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L844)

- [`geo\gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2894)

  **Форма вызова [`gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2894):**

  ```lm2
  geo\h3\gridPathCellsSize(input_start input_end input_size)
  ```

  **Реализация C:** [localij.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-624)

  Источник: [h3api.h.in:840](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L840)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2c4d276507f722f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridPathCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L840)

- [`geo\gridRing`](../../docs/core_catalog/bindings/geo.lm2#L2977)

  **Форма вызова [`gridRing`](../../docs/core_catalog/bindings/geo.lm2#L2977):**

  ```lm2
  geo\h3\gridRing(input_origin input_k input_out)
  ```

  **Реализация C:** [algos.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-369)

  Источник: [h3api.h.in:305](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_432ac1b89b76b0b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridRing](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L305)

- [`geo\gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2984)

  **Форма вызова [`gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2984):**

  ```lm2
  geo\h3\gridRingUnsafe(input_origin input_k input_out)
  ```

  **Реализация C:** [algos.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-797)

  Источник: [h3api.h.in:302](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_68e10bdd4d951359).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridRingUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L302)

- [`geo\h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3201)

  **Форма вызова [`h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3201):**

  ```lm2
  geo\h3\h3ToString(input_h input_str input_sz)
  ```

  **Реализация C:** [h3Index.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-196)

  Источник: [h3api.h.in:562](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_40e67fe347553716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: h3ToString](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L562)

- [`geo\isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L2723)

  **Форма вызова [`isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L2723):**

  ```lm2
  geo\h3\isPentagon(input_h)
  ```

  **Реализация C:** [h3Index.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-845)

  Источник: [h3api.h.in:680](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_b10655bafa20744c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isPentagon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L680)

- [`geo\isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L2728)

  **Форма вызова [`isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L2728):**

  ```lm2
  geo\h3\isResClassIII(input_h)
  ```

  **Реализация C:** [h3Index.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-838)

  Источник: [h3api.h.in:672](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_610d238030215e20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isResClassIII](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L672)

- [`geo\isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L2733)

  **Форма вызова [`isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L2733):**

  ```lm2
  geo\h3\isValidCell(input_h)
  ```

  **Реализация C:** [h3Index.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-343)

  Источник: [h3api.h.in:572](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_0aeaebae5977e899).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isValidCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L572)

- [`geo\isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L2738)

  **Форма вызова [`isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L2738):**

  ```lm2
  geo\h3\isValidIndex(input_h)
  ```

  **Реализация C:** [h3Index.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-388)

  Источник: [h3api.h.in:583](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_db4208d0f2ad0004).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isValidIndex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L583)

- [`geo\localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3217)

  **Форма вызова [`localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3217):**

  ```lm2
  geo\h3\localIjToCell(input_origin input_ij input_mode input_out)
  ```

  **Реализация C:** [localij.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-570)

  Источник: [h3api.h.in:862](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L862)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_cf491c4731dbb942).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: localIjToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L862)

- [`geo\maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3282)

  **Форма вызова [`maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3282):**

  ```lm2
  geo\h3\maxFaceCount(input_h3 input_out)
  ```

  **Реализация C:** [h3Index.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1233)

  Источник: [h3api.h.in:688](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_7856ce16ab390a59).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxFaceCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L688)

- [`geo\maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L3380)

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

  **Форма вызова [`maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L3380):**

  ```lm2
  geo\h3\maxGridDiskSize(input_k input_out)
  ```

  **Реализация C:** [algos.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-169)

  Источник: [h3api.h.in:259](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L259) · [neighbors.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_cd976581dc68084a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxGridDiskSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L259)

- [`geo\maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L3386)

  **Форма вызова [`maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L3386):**

  ```lm2
  geo\h3\maxGridRingSize(input_k input_out)
  ```

  **Реализация C:** [algos.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-345)

  Источник: [h3api.h.in:299](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2e3d0bbfc419643b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxGridRingSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L299)

- [`geo\pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3563)

  **Форма вызова [`pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3563):**

  ```lm2
  geo\h3\pentagonCount()
  ```

  **Реализация C:** [h3Index.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1329)

  Источник: [h3api.h.in:501](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_b5117897b2caca08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: pentagonCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L501)

- [`geo\res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3568)

  **Форма вызова [`res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3568):**

  ```lm2
  geo\h3\res0CellCount()
  ```

  **Реализация C:** [baseCells.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=ru#line-922)

  Источник: [h3api.h.in:490](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_cb5557d3d9934e9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: res0CellCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L490)

- [`geo\stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3294)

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

  **Форма вызова [`stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3294):**

  ```lm2
  geo\h3\stringToH3(input_str input_out)
  ```

  **Реализация C:** [h3Index.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-179)

  Источник: [h3api.h.in:554](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L554) · [distance.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_1e0c6888c45e6c9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: stringToH3](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L554)

- [`geo\uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L3512)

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

  **Форма вызова [`uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L3512):**

  ```lm2
  geo\h3\uncompactCells(input_compactedSet input_numCompacted input_outSet input_numOut input_res)
  ```

  **Реализация C:** [h3Index.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-779)

  Источник: [h3api.h.in:661](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L661) · [compactCells.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_2dc53834cea3e3c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: uncompactCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L661)

- [`geo\uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3494)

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

  **Форма вызова [`uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3494):**

  ```lm2
  geo\h3\uncompactCellsSize(input_compactedSet input_numCompacted input_res input_out)
  ```

  **Реализация C:** [h3Index.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-806)

  Источник: [h3api.h.in:656](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L656) · [compactCells.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_h3.ru.md#method-capi_24aa6b1d4314f7e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: uncompactCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L656)

<a id="family-navigation"></a>
### Навигационные сообщения NMEA

| Аргументы | Назначение и использование |
| --- | --- |
| `sentence`, `frame` | Исходное NMEA-предложение и структура для разобранных полей выбранного типа сообщения. |
| `strict` | Включает строгую проверку формата/контрольной суммы. |
| `date`, `time_`, `tm`, `ts` | Разобранные дата/время и место для стандартного календарного времени или timestamp. |
| `f`, `new_scale` | Число minmea в виде value/scale и новый масштаб для пересчёта. |
| `format`, `varargs`, `talker`, `id` | Шаблон разбора с выходными аргументами либо идентификаторы отправителя/вида сообщения. |

- [`geo\minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L3859)

  Проверьте валидность предложения и контрольную сумму. Возвращает true для допустимых предложений.

  **Форма вызова [`minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L3859):**

  ```lm2
  geo\minmea\minmea_check(input_sentence input_strict)
  ```

  <a id="worked-capi_ffe28c23608dfadc"></a>
  **Пример на LMX · `minmea_check`**

  Сохраним ответ `minmea_check` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag geo\minmea\minmea_check(sentence strict)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [minmea.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-44)

  Источник: [minmea.h:204](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L204) · [minmea.h:207](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_ffe28c23608dfadc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_check](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)

- [`geo\minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L3770)

  Вычислить контрольную сумму необработанного предложения. Не проверяет целостность предложения.

  **Форма вызова [`minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L3770):**

  ```lm2
  geo\minmea\minmea_checksum(input_sentence)
  ```

  **Реализация C:** [minmea.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-29)

  Источник: [minmea.h:199](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L199) · [minmea.h:202](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_72612dea011e4473).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_checksum](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)

- [`geo\minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4011)

  Преобразуйте представление даты/времени GPS UTC  в календарное время UNIX.

  **Форма вызова [`minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4011):**

  ```lm2
  geo\minmea\minmea_getdatetime(input_tm input_date input_time_)
  ```

  **Реализация C:** [minmea.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-643)

  Источник: [minmea.h:253](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L253) · [minmea.h:256](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_c1d1e5a55f0feeb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_getdatetime](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)

- [`geo\minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L3996)

  Преобразуйте представление даты/времени GPS UTC  в метку времени UNIX.

  **Форма вызова [`minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L3996):**

  ```lm2
  geo\minmea\minmea_gettime(input_ts input_date input_time_)
  ```

  **Реализация C:** [minmea.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-665)

  Источник: [minmea.h:258](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L258) · [minmea.h:261](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_d2bd8ac8ffe0feae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_gettime](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)

- [`geo\minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L3759)

  Проверьте, принадлежит ли символ к набору символов, разрешенному в field данных предложения.

  **Форма вызова [`minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L3759):**

  ```lm2
  geo\minmea\minmea_isfield(input_c)
  ```

  **Реализация в заголовке:** [minmea.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-310)

  Источник: [minmea.h:306](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L306) · [minmea.h:310](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_a204273c8c74d68f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_isfield](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)

- [`geo\minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L3885)

  Разберите определенный type предложения. Возвращает true в случае успеха.

  **Форма вызова [`minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L3885):**

  ```lm2
  geo\minmea\minmea_parse_gbs(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-395)

  Источник: [minmea.h:240](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L240) · [minmea.h:243](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_b16e16f90adabc8f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gbs](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)

- [`geo\minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L3897)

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

  **Форма вызова [`minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L3897):**

  ```lm2
  geo\minmea\minmea_parse_gga(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-445)

  Источник: [minmea.h:245](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245) · [example.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_c3d5f3b2f957ecaa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gga](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245)

- [`geo\minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L3909)

  **Форма вызова [`minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L3909):**

  ```lm2
  geo\minmea\minmea_parse_gll(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-502)

  Источник: [minmea.h:247](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_c0a964df13f1aeac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gll](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)

- [`geo\minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L3921)

  **Форма вызова [`minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L3921):**

  ```lm2
  geo\minmea\minmea_parse_gsa(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-472)

  Источник: [minmea.h:246](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_7bfd3430e1f19f99).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gsa](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)

- [`geo\minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L3933)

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

  **Форма вызова [`minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L3933):**

  ```lm2
  geo\minmea\minmea_parse_gst(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-525)

  Источник: [minmea.h:248](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248) · [example.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_7adef0d696e6d37a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gst](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248)

- [`geo\minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L3945)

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

  **Форма вызова [`minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L3945):**

  ```lm2
  geo\minmea\minmea_parse_gsv(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-545)

  Источник: [minmea.h:249](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249) · [example.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_57b96ee0349422e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_gsv](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249)

- [`geo\minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L3957)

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

  **Форма вызова [`minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L3957):**

  ```lm2
  geo\minmea\minmea_parse_rmc(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-416)

  Источник: [minmea.h:244](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244) · [example.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_22ea8328bbc6c294).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_rmc](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244)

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
          const_char_ptr: sentence "$GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A"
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

- [`geo\minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L3969)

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

  **Форма вызова [`minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L3969):**

  ```lm2
  geo\minmea\minmea_parse_vtg(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-583)

  Источник: [minmea.h:250](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250) · [example.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_802f6638a71ed755).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_vtg](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250)

- [`geo\minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L3981)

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

  **Форма вызова [`minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L3981):**

  ```lm2
  geo\minmea\minmea_parse_zda(input_frame input_sentence)
  ```

  **Реализация C:** [minmea.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-619)

  Источник: [minmea.h:251](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251) · [example.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_18931d033ad88495).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_parse_zda](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251)

- [`geo\minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L3872)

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

  **Форма вызова [`minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L3872):**

  ```lm2
  geo\minmea\minmea_rescale(input_f input_new_scale)
  ```

  **Реализация в заголовке:** [minmea.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-266)

  Источник: [minmea.h:263](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L263) · [minmea.h:266](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_2c74ad8341cd0418).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_rescale](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266)

- [`geo\minmea_scan`](../../docs/core_catalog/bindings/help/geospatial_minmea.md#method-capi_22cb006ea8444816)

  Scanf-подобный процессор для предложений NMEA. Поддерживает следующие format: c — одиночный символ (char *) d — направление, возвращается как 1/-1, default 0 (int *) f — дробный, возвращается как значение + масштаб (struct minmea_float *) i — десятичный, ноль по умолчанию (int *) s — string (char *) t - идентификатор и type говорящего (объединение minmea_type *) D - дата (struct minmea_date *) T - отметка времени (struct minmea_time *) _ - игнорировать это field; - следующие field являются необязательными. В случае успеха возвращается true. Подробности смотрите в исходном коде библиотеки.

  **Форма вызова `minmea_scan`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [minmea.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-88)

  Источник: [minmea.h:224](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L224) · [minmea.h:238](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_22cb006ea8444816).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_scan](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)

- [`geo\minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L3821)

  Получите идентификатор предложения в виде string.

  **Форма вызова [`minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L3821):**

  ```lm2
  geo\minmea\minmea_sentence(input_id)
  ```

  **Реализация C:** [minmea.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-370)

  Источник: [minmea.h:214](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L214) · [minmea.h:217](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_268fe564b358c56c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_sentence](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)

- [`geo\minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L3847)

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

  **Форма вызова [`minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L3847):**

  ```lm2
  geo\minmea\minmea_sentence_id(input_sentence input_strict)
  ```

  **Реализация C:** [minmea.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-377)

  Источник: [minmea.h:219](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L219) · [minmea.h:222](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_a933f08abb88d77f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_sentence_id](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222)

- [`geo\minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L3834)

  Определить идентификатор говорящего.

  **Форма вызова [`minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L3834):**

  ```lm2
  geo\minmea\minmea_talker_id(input_talker input_sentence)
  ```

  **Реализация C:** [minmea.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=ru#line-339)

  Источник: [minmea.h:209](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L209) · [minmea.h:212](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_567659d9bef60a12).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_talker_id](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)

- [`geo\minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4028)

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

  **Форма вызова [`minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4028):**

  ```lm2
  geo\minmea\minmea_tofloat(input_f)
  ```

  **Реализация в заголовке:** [minmea.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=ru#line-282)

  Источник: [minmea.h:278](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L278) · [minmea.h:282](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_5c12e8e371fabc52).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: NMEA 0183](https://ru.wikipedia.org/wiki/NMEA_0183) · [Репозиторий: minmea: minmea_tofloat](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282)

<a id="example-capi_5c12e8e371fabc52"></a>
#### Пример на LMX · `minmea_tofloat`

После разбора сообщения приёмника в поле `reading` записано целое 25 и масштаб 10. Восстановим дробное значение.

```lm2
ReadDecimal:
    @geo\minmea\const_struct_minmea_float: reading
    return: float
    run:
        return: geo\minmea\minmea_tofloat(reading)
```

Деление на масштаб даёт 2,5. Единица измерения зависит от поля исходного сообщения.

[`minmea_tofloat`](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#method-capi_5c12e8e371fabc52) · [Исходные данные](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/geospatial_minmea.help.lm2#L59)

**Практические примеры**

- [Координаты из сообщения GPS](../../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#scenario-more_science_gps_position)
