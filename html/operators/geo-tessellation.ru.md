# Разбиение геометрических фигур

Разбиение геометрических фигур — библиотека libtess2.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `geo.tessellation`.

Тесселяция превращает контуры в вершины и индексы элементов. Создайте тесселятор, добавьте контуры, выберите правило обхода и тип результата, затем прочитайте массивы вершин и элементов перед освобождением объекта.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libtess2 | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L5284) | Тесселяция многоугольников формирует вершины и индексы элементов по выбранному правилу заполнения контуров (winding rule). |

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

- [`geo.tessellation\tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L5353)

  tessAddContour() — добавляет контур для мозаики. type координат vertex предполагается TESSreal. parameter: tess — pointer на object тесселятора. размер - количество координат на vertex. Должен быть 2 или 3. pointer - pointer на первую координату первой vertex array. stride — определяет offset в byte между последовательными vertex. count - количество vertex в контуре.

  **Форма вызова [`tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L5353):**

  ```lm2
  geo.tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
  ```

  **Реализация C:** [tess.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-927)

  Источник: [tesselator.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-200) · [LMX adapter: geo.lm2:5338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338) · [tesselator.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-208) · [LMX adapter: geo.lm2:5338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_978eb2430789b8f5).

  <a id="reading-method-capi_978eb2430789b8f5"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L5474)

  tessDeleteTess() — удаляет тесселятор. parameter: tess - pointer на удаляемый object тесселятора.

  **Форма вызова [`tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L5474):**

  ```lm2
  geo.tessellation\libtess2\tessDeleteTess(input_tess)
  ```

  **Реализация C:** [tess.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-665)

  Источник: [tesselator.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-195) · [LMX adapter: geo.lm2:5469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5469) · [tesselator.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-198) · [LMX adapter: geo.lm2:5469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5469)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_5e43d201f0e80eea).

  <a id="reading-method-capi_5e43d201f0e80eea"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L5427)

  tessGetElementCount() — возвращает количество элементов в мозаичном выводе.

  **Форма вызова [`tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L5427):**

  ```lm2
  geo.tessellation\libtess2\tessGetElementCount(input_tess)
  ```

  **Реализация C:** [tess.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1119)

  Источник: [tesselator.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-241) · [LMX adapter: geo.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5420) · [tesselator.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-242) · [LMX adapter: geo.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5420)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_91d3e09bf582cb8b).

  <a id="reading-method-capi_91d3e09bf582cb8b"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L5445)

  tessGetElements() — возвращает pointer на первый элемент.

  **Форма вызова [`tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L5445):**

  ```lm2
  geo.tessellation\libtess2\tessGetElements(input_tess)
  ```

  **Реализация C:** [tess.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1124)

  Источник: [tesselator.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-244) · [LMX adapter: geo.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5438) · [tesselator.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-245) · [LMX adapter: geo.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5438)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_79947d17440aa25a).

  <a id="reading-method-capi_79947d17440aa25a"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L5416)

  Верните статус успеха или неудачи. Если tessTesselate дает сбой (или произойдет сбой, например, после передачи неверных данных в tessAddContour), это может более конкретно указать причину. Его также можно проверить после tessAddContour, чтобы узнать, нужно ли выходить из системы досрочно.

  **Форма вызова [`tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L5416):**

  ```lm2
  geo.tessellation\libtess2\tessGetStatus(input_tess)
  ```

  **Реализация C:** [tess.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1129)

  Источник: [tesselator.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-253) · [LMX adapter: geo.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5407) · [tesselator.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-257) · [LMX adapter: geo.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5407)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_491fe1e976dbd214).

  <a id="reading-method-capi_491fe1e976dbd214"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L5434)

  tessGetVertexCount() — возвращает количество vertex в мозаичном выводе.

  **Форма вызова [`tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L5434):**

  ```lm2
  geo.tessellation\libtess2\tessGetVertexCount(input_tess)
  ```

  <a id="worked-capi_26428dc780dcabde"></a>
  **Пример на LMX · `tessGetVertexCount`**

  Сравним результат `tessGetVertexCount` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := geo.tessellation\libtess2\tessGetVertexCount(tess)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [tess.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1104)

  Источник: [tesselator.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-229) · [LMX adapter: geo.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5420) · [tesselator.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-230) · [LMX adapter: geo.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5420)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_26428dc780dcabde).

  <a id="reading-method-capi_26428dc780dcabde"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L5454)

  tessGetVertexIndices() — возвращает pointer на index первой vertex. index vertex можно использовать для сопоставления сгенерированных vertex с исходными vertex. Каждая точка, добавленная с помощью tessAddContour(), получит новый index, начинающийся с 0. Новым vertex, сгенерированным на пересечениях отрезков, присваивается значение TESS_UNDEF.

  **Форма вызова [`tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L5454):**

  ```lm2
  geo.tessellation\libtess2\tessGetVertexIndices(input_tess)
  ```

  **Реализация C:** [tess.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1114)

  Источник: [tesselator.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-235) · [LMX adapter: geo.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5438) · [tesselator.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-239) · [LMX adapter: geo.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5438)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_23b1ed6ae05fe9de).

  <a id="reading-method-capi_23b1ed6ae05fe9de"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L5465)

  tessGetVertices() — Возвращает pointer на первую координату первой vertex.

  **Форма вызова [`tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L5465):**

  ```lm2
  geo.tessellation\libtess2\tessGetVertices(input_tess)
  ```

  **Реализация C:** [tess.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1109)

  Источник: [tesselator.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-232) · [LMX adapter: geo.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5458) · [tesselator.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-233) · [LMX adapter: geo.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5458)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_837d0492d29616a5).

  <a id="reading-method-capi_837d0492d29616a5"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L5402)

  Пример использования:

  **Результат:** новый object тесселятора.

  **Форма вызова [`tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L5402):**

  ```lm2
  geo.tessellation\libtess2\tessNewTess(input_alloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  tessNewTess() — Создает новый тесселатор.
  Используйте tessDeleteTess(), чтобы удалить тесселятор.
  parameter:
  alloc — pointer на заполненную структуру TESSalloc или NULL для использования allocator на основе malloc по умолчанию.

  </details>

  **Реализация C:** [tess.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-601)

  Источник: [tesselator.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-180) · [LMX adapter: geo.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5395) · [tesselator.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-193) · [LMX adapter: geo.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5395)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_0523c7767eee8e2b).

  <a id="reading-method-capi_0523c7767eee8e2b"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L5368)

  tessSetOption() — переключает дополнительные parameter тесселяции. parameter: option — одно из значений TessOption — 1, если включено, 0, если отключено.

  **Форма вызова [`tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L5368):**

  ```lm2
  geo.tessellation\libtess2\tessSetOption(input_tess input_option input_value)
  ```

  **Реализация C:** [tess.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-999)

  Источник: [tesselator.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-210) · [LMX adapter: geo.lm2:5358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5358) · [tesselator.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-214) · [LMX adapter: geo.lm2:5358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5358)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_62ed488404da0ee2).

  <a id="reading-method-capi_62ed488404da0ee2"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.tessellation\tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L5390)

  tessTesselate() — мозаичные контуры. parameter: tess — pointer на object тесселятора. windingRule — правила намотки, используемые для тесселяции, должны быть одним из TessWindingRule. elementType — определяет type элемента результата тесселяции, должен быть одним из TessElementType. polySize — определяет максимальное количество vertex на полигоны, если выходные данные представляют собой полигоны. vertexSize - определяет количество координат в vertex результата тесселяции, должно быть 2 или 3. нормальный - определяет нормаль входных контуров, при нулевом значении нормаль рассчитывается автоматически.

  **Результат:** 1 в случае успеха, 0 в случае неудачи (tessGetStatus можно использовать после, чтобы получить более конкретный статус ошибки)

  **Форма вызова [`tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L5390):**

  ```lm2
  geo.tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  tessTesselate() — мозаичные контуры. parameter: tess — pointer на object тесселятора. windingRule — правила намотки, используемые для тесселяции, должны быть одним из TessWindingRule. elementType — определяет type элемента результата тесселяции, должен быть одним из TessElementType. polySize — определяет максимальное количество vertex на полигоны, если выходные данные представляют собой полигоны. vertexSize - определяет количество координат в vertex результата тесселяции, должно быть 2 или 3. нормальный - определяет нормаль входных контуров, при нулевом значении нормаль рассчитывается автоматически.

  </details>

  **Реализация C:** [tess.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1013)

  Источник: [tesselator.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-216) · [LMX adapter: geo.lm2:5373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373) · [tesselator.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-227) · [LMX adapter: geo.lm2:5373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_c8e1f5868b0f5b0f).

  <a id="reading-method-capi_c8e1f5868b0f5b0f"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

  <a id="scenario-more_science_square_triangulation"></a>
  **Разбиение квадрата на треугольники**

  Передадим контур квадрата площадью 4 тесселятору и запросим треугольники. Тесселяция превращает контур в набор простых граней для рисования или расчётов.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"
  include: "../bindings/extensions/text_hash_extra_libtess2.lm2"

  SquareTriangulation:
      return: int
      run:
          contour :[8]float [0, 0, 2, 0, 2, 2, 0, 2]
          tess :@geo.tessellation\libtess2\TESStesselator geo.tessellation\tessNewTess(0)
          standard.assert(tess != 0)
          geo.tessellation\tessAddContour(tess 2 @contour[0] 2 * sizeof(float) 4)
          standard.assert(geo.tessellation\tessTesselate(tess text_hash_extra_libtess2.oddWinding() text_hash_extra_libtess2.polygonElements() 3 2 0))
          count :int geo.tessellation\tessGetElementCount(tess)
          standard.assert(count = 2)
          const: vertices :@float geo.tessellation\tessGetVertices(tess)
          const: indices :@int geo.tessellation\tessGetElements(tess)
          area :double 0
          i :int 0
          while: i < count
              int:
                  a := indices[3 * i]
                  b := indices[3 * i + 1]
                  third := indices[3 * i + 2]
              standard.assert(a != text_hash_extra_libtess2.undefinedIndex() && b != text_hash_extra_libtess2.undefinedIndex() && third != text_hash_extra_libtess2.undefinedIndex())
              double:
                  ux := vertices[2 * b] - vertices[2 * a]
                  uy := vertices[2 * b + 1] - vertices[2 * a + 1]
                  vx := vertices[2 * third] - vertices[2 * a]
                  vy := vertices[2 * third + 1] - vertices[2 * a + 1]
              area := area + 0.5 * math.fabs(ux * vy - uy * vx)
              i := i + 1
          standard.assert(math.fabs(area - 4) < 1e-6)
          geo.tessellation\tessDeleteTess(tess)
          standard.puts("square triangulation = 2 triangles; total area = 4")
          return: 0
  ```

  Получаем два треугольника. По их вершинам независимо вычисляем площади и проверяем, что сумма равна 4; затем освобождаем тесселятор.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_91d3e09bf582cb8b"></a>
### Пример на LMX · `tessGetElementCount`

Зададим контур из вершин (0, 0), (1, 0), (0, 1). После успешного разбиения `tessTesselate` на многоугольники по три вершины узнаем число элементов.

```lm2
TriangleCount:
    mesh :@geo.tessellation\libtess2\TESStesselator
    return: int
    run:
        return: geo.tessellation\libtess2\tessGetElementCount(mesh)
```

Контур сам является треугольником. В результате один элемент, хотя вершин три.

[`tessGetElementCount`](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#method-capi_91d3e09bf582cb8b) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L61)

**Практические примеры**

- [Разбиение квадрата на треугольники](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#scenario-more_science_square_triangulation)
