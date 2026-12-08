# Разбиение геометрических фигур

Разбиение геометрических фигур — библиотека libtess2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo\tessellation`.

Тесселяция превращает контуры в вершины и индексы элементов. Создайте тесселятор, добавьте контуры, выберите правило обхода и тип результата, затем прочитайте массивы вершин и элементов перед освобождением объекта.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libtess2 | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L5474) | Тесселяция многоугольников формирует вершины и индексы элементов по выбранному правилу заполнения контуров (winding rule). |

<a id="purpose-projection"></a>
## Контуры и результат тесселяции

`tessAddContour` принимает один контур, `tessTesselate` строит результат, а `tessGetVertices` и `tessGetElements` предоставляют его массивы. Формат элементов зависит от выбранного типа тесселяции.

| Аргументы | Назначение и использование |
| --- | --- |
| `tess`, `alloc` | Состояние тесселятора и необязательные функции выделения памяти. |
| `pointer`, `size`, `stride`, `count` | Вершины входного контура: `size` — 2 или 3 координаты на вершину, `stride` — шаг в байтах, `count` — число вершин. |
| `windingRule`, `elementType`, `polySize` | Правило заполнения, вид результата и максимальное число вершин выходного polygon. |
| `vertexSize`, `normal` | Число координат выходной вершины (2/3) и нормаль плоскости; нулевой указатель позволяет вычислить нормаль. |
| `option`, `value` | Параметр алгоритма и 0/1 для его выключения/включения. |

- [`geo\tessellation\tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L5543)

  tessAddContour() — добавляет контур для мозаики. type координат vertex предполагается TESSreal. parameter: tess — pointer на object тесселятора. размер - количество координат на vertex. Должен быть 2 или 3. pointer - pointer на первую координату первой vertex array. stride — определяет offset в byte между последовательными vertex. count - количество vertex в контуре.

  **Форма вызова [`tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L5543):**

  ```lm2
  geo\tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-927)

  Источник: [tesselator.h:200](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L200) · [tesselator.h:208](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_978eb2430789b8f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessAddContour](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)

- [`geo\tessellation\tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L5661)

  tessDeleteTess() — удаляет тесселятор. parameter: tess - pointer на удаляемый object тесселятора.

  **Форма вызова [`tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L5661):**

  ```lm2
  geo\tessellation\libtess2\tessDeleteTess(input_tess)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-665)

  Источник: [tesselator.h:195](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L195) · [tesselator.h:198](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_5e43d201f0e80eea).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessDeleteTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)

- [`geo\tessellation\tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L5618)

  tessGetElementCount() — возвращает количество элементов в мозаичном выводе.

  **Форма вызова [`tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L5618):**

  ```lm2
  geo\tessellation\libtess2\tessGetElementCount(input_tess)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1119)

  Источник: [tesselator.h:241](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L241) · [tesselator.h:242](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_91d3e09bf582cb8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetElementCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)

- [`geo\tessellation\tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L5634)

  tessGetElements() — возвращает pointer на первый элемент.

  **Форма вызова [`tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L5634):**

  ```lm2
  geo\tessellation\libtess2\tessGetElements(input_tess)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1124)

  Источник: [tesselator.h:244](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L244) · [tesselator.h:245](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_79947d17440aa25a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetElements](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)

- [`geo\tessellation\tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L5608)

  Верните статус успеха или неудачи. Если tessTesselate дает сбой (или произойдет сбой, например, после передачи неверных данных в tessAddContour), это может более конкретно указать причину. Его также можно проверить после tessAddContour, чтобы узнать, нужно ли выходить из системы досрочно.

  **Форма вызова [`tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L5608):**

  ```lm2
  geo\tessellation\libtess2\tessGetStatus(input_tess)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1129)

  Источник: [tesselator.h:253](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L253) · [tesselator.h:257](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_491fe1e976dbd214).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetStatus](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)

- [`geo\tessellation\tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L5624)

  tessGetVertexCount() — возвращает количество vertex в мозаичном выводе.

  **Форма вызова [`tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L5624):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertexCount(input_tess)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1104)

  Источник: [tesselator.h:229](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L229) · [tesselator.h:230](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_26428dc780dcabde).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetVertexCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)

- [`geo\tessellation\tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L5642)

  tessGetVertexIndices() — возвращает pointer на index первой vertex. index vertex можно использовать для сопоставления сгенерированных vertex с исходными vertex. Каждая точка, добавленная с помощью tessAddContour(), получит новый index, начинающийся с 0. Новым vertex, сгенерированным на пересечениях отрезков, присваивается значение TESS_UNDEF.

  **Форма вызова [`tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L5642):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertexIndices(input_tess)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1114)

  Источник: [tesselator.h:235](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L235) · [tesselator.h:239](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_23b1ed6ae05fe9de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetVertexIndices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)

- [`geo\tessellation\tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L5652)

  tessGetVertices() — Возвращает pointer на первую координату первой vertex.

  **Форма вызова [`tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L5652):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertices(input_tess)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1109)

  Источник: [tesselator.h:232](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L232) · [tesselator.h:233](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_837d0492d29616a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetVertices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)

- [`geo\tessellation\tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L5595)

  Пример использования:

  **Результат:** новый object тесселятора.

  **Форма вызова [`tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L5595):**

  ```lm2
  geo\tessellation\libtess2\tessNewTess(input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-601)

  Источник: [tesselator.h:180](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L180) · [tesselator.h:193](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_0523c7767eee8e2b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessNewTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)

- [`geo\tessellation\tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L5558)

  tessSetOption() — переключает дополнительные parameter тесселяции. parameter: option — одно из значений TessOption — 1, если включено, 0, если отключено.

  **Форма вызова [`tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L5558):**

  ```lm2
  geo\tessellation\libtess2\tessSetOption(input_tess input_option input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-999)

  Источник: [tesselator.h:210](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L210) · [tesselator.h:214](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_62ed488404da0ee2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessSetOption](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)

- [`geo\tessellation\tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L5583)

  tessTesselate() — мозаичные контуры. parameter: tess — pointer на object тесселятора. windingRule — правила намотки, используемые для тесселяции, должны быть одним из TessWindingRule. elementType — определяет type элемента результата тесселяции, должен быть одним из TessElementType. polySize — определяет максимальное количество vertex на полигоны, если выходные данные представляют собой полигоны. vertexSize - определяет количество координат в vertex результата тесселяции, должно быть 2 или 3. нормальный - определяет нормаль входных контуров, при нулевом значении нормаль рассчитывается автоматически.

  **Результат:** 1 в случае успеха, 0 в случае неудачи (tessGetStatus можно использовать после, чтобы получить более конкретный статус ошибки)

  **Форма вызова [`tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L5583):**

  ```lm2
  geo\tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tess.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1013)

  Источник: [tesselator.h:216](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L216) · [tesselator.h:227](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_c8e1f5868b0f5b0f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessTesselate](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)

<a id="example-capi_91d3e09bf582cb8b"></a>
### Шаблон вызова: `geo\tessellation\tessGetElementCount`

Тесселяция треугольника (0,0), (1,0), (0,1) с получением одного треугольного элемента.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @geo\tessellation\libtess2\TESStesselator: tess
        return: int
        run:
            return: geo\tessellation\tessGetElementCount(tess)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `tess` | A live TESStesselator after tessAddContour with the three two-dimensional vertices and a successful tessTesselate using TESS_WINDING_ODD, TESS_POLYGONS, polySize=3 and vertexSize=2. |

Условия этого примера:

- Create the tessellator successfully and check tessTesselate returned 1 before reading output counts. Use the selected TESSreal layout and correct vertex stride.
- The tessellator owns generated vertex and index arrays. Keep it live while reading results and destroy it with tessDeleteTess.

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L48) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L61)

Статус исполнения проверок: `NOT_RUN`.
