# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `geo.collision`.

Для проверки столкновения задайте геометрию и преобразование каждого объекта. Двумерные примитивы можно проверять непосредственно; GJK и MPR используют методы приложения, возвращающие опорную точку выпуклого тела в заданном направлении.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cute_c2 | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L11) | Двумерные проверки столкновений, контактные данные и расстояния между простыми выпуклыми фигурами. |
| libccd | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L1293) | Обнаружение столкновений выпуклых фигур через опорные функции приложения и алгоритмы GJK или MPR. |

## Содержание

- [Координаты и картографические преобразования](#purpose-projection)
- [Пересечения и столкновения](#purpose-intersection)
- [Фигуры и границы](#purpose-shapes)
- [Расстояния, площади и ориентация](#purpose-measures)
- [Контексты и настройки вычислений](#purpose-support)

<a id="purpose-projection"></a>
## Координаты и картографические преобразования

Вспомогательные операции переводят точки и направления между локальными системами объектов. Для проверки нескольких пар можно повторно использовать подготовленные преобразования.

| Аргументы | Назначение и использование |
| --- | --- |
| `shape`, `type`, `skin_factor` | Двумерная фигура, её тип и величина расширения границы. |
| `p`, `h`, `radians` | Положение, преобразование или угол в радианах для построения координатного преобразования. |

- [`geo.collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1039)

  Надувание формы.

  **Форма вызова [`c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1039):**

  ```lm2
  geo.collision\cute_c2\c2Inflate(input_shape input_type input_skin_factor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно для численного увеличения или уменьшения многогранника. Например, при вызове function времени воздействия может быть полезно использовать фигуру немного меньшего размера. Затем, как только обе формы будут перемещены в момент удара, можно создать многообразие столкновений из немного больших (и теперь перекрывающихся) фигур.

  Важное примечание. Раздувание фигуры с острыми углами может привести к резкому смещению этих углов.
  Сдувание фигуры позволяет избежать этой проблемы, но сдувание очень маленькой фигуры может перевернуть ее.
  плоскости и в результате получается нечто, что больше не является выпуклым. Обязательно выберите подходящий скин-фактор, например 1.0e-6f.

  </details>

  **Реализация в заголовке:** [cute_c2.h:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1326) · [LMX adapter: geo.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1030)

  Источник: [cute_c2.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-401) · [LMX adapter: geo.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1030) · [cute_c2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-413) · [LMX adapter: geo.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1030)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_eadfeede3e68a243).

  <a id="reading-method-capi_eadfeede3e68a243"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L739)

  **Форма вызова [`c2Project`](../../docs/core_catalog/bindings/geo.lm2#L739):**

  ```lm2
  geo.collision\cute_c2\c2Project(input_h input_p)
  ```

  <a id="worked-capi_6ae29fa33ad71b6d"></a>
  **Пример на LMX · `c2Project`**

  Соберём входные данные для `c2Project` в одном описании метода.

  ```lm2
  ReadC2Project:
      h :geo.collision\cute_c2\c2h
      p :geo.collision\cute_c2\c2v
      return: geo.collision\cute_c2\c2v
      run:
          return: geo.collision\cute_c2\c2Project(h p)
  ```

  При вызове `run` получим значение типа `c2v`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-516) · [LMX adapter: geo.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-732)

  Источник: [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-516) · [LMX adapter: geo.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-732)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_6ae29fa33ad71b6d).

  <a id="reading-method-capi_6ae29fa33ad71b6d"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L856)

  **Форма вызова [`c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L856):**

  ```lm2
  geo.collision\cute_c2\c2Transform(input_p input_radians)
  ```

  **Реализация в заголовке:** [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-511) · [LMX adapter: geo.lm2:849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-849)

  Источник: [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-511) · [LMX adapter: geo.lm2:849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-849)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a57e3a1f847aca53).

  <a id="reading-method-capi_a57e3a1f847aca53"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

<a id="purpose-intersection"></a>
## Пересечения и столкновения

Проверка пересечения возвращает факт контакта. Запрос контактного многообразия или глубины проникновения дополнительно вычисляет данные для разрешения столкновения.

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | Двумерные фигуры cute_c2, их типы и преобразования в общее пространство. |
| `obj1`, `obj2`, `ccd` | Трёхмерные объекты libccd и настройки с callback support-функций. |
| `out`, `m`, `outA`, `outB` | Результат столкновения, manifold или ближайшие точки на фигурах. |
| `use_radius`, `iterations`, `cache` | Учитывать радиусы оболочки, место для числа итераций и повторно используемый cache GJK. |

- [`geo.collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L709)

  **Форма вызова [`c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L709):**

  ```lm2
  geo.collision\cute_c2\c2CastRay(input_A input_B input_bx input_typeB input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-637) · [LMX adapter: geo.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-695)

  Источник: [cute_c2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-429) · [LMX adapter: geo.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-695)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_055bc5d59d206cf4).

  <a id="reading-method-capi_055bc5d59d206cf4"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L986)

  **Форма вызова [`c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L986):**

  ```lm2
  geo.collision\cute_c2\c2Collide(input_A input_ax input_typeA input_B input_bx input_typeB input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-589) · [LMX adapter: geo.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-967)

  Источник: [cute_c2.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-428) · [LMX adapter: geo.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-967)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4d9fc477aaf8834d).

  <a id="reading-method-capi_4d9fc477aaf8834d"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L1013)

  Общие процедуры обнаружения коллизий, полезные для игр, которые хотят использовать некоторый полиморфизм для написания более общего кода. Внутренне вызывает различные вышеуказанные function. Для AABB/кругов/капсул ax и bx игнорируются. Для полигонов ax и bx могут определять трансформации модели в мир (только для полигонов) или быть NULL для тождественных преобразований.

  **Форма вызова [`c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L1013):**

  ```lm2
  geo.collision\cute_c2\c2Collided(input_A input_ax input_typeA input_B input_bx input_typeB)
  ```

  **Реализация в заголовке:** [cute_c2.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-536) · [LMX adapter: geo.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-991)

  Источник: [cute_c2.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-423) · [LMX adapter: geo.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-991) · [cute_c2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-427) · [LMX adapter: geo.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-991)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2a2e753ef9aa55f9).

  <a id="reading-method-capi_2a2e753ef9aa55f9"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L962)

  Это расширенная function, предназначенная для людей, которые знают, что делают.

  **Форма вызова [`c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L962):**

  ```lm2
  geo.collision\cute_c2\c2GJK(input_A input_typeA input_ax_ptr input_B input_typeB input_bx_ptr input_outA input_outB input_use_radius input_iterations input_cache)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запускает алгоритм GJK для поиска ближайших точек, возвращает расстояние между ближайшими точками.
  outA и outB могут быть NULL, в этом случае возвращается только расстояние. ax_ptr и bx_ptr могут быть NULL и представлять локальные преобразования мира для фигур A и B соответственно.
  use_radius будет применять радиусы для капсул и кругов (если установлено значение false, сферы рассматриваются как точки, а капсулы — как сегменты линий, т. е. лучи). parameter cache
  должен быть NULL, так как он предназначен только для расширенного использования (если вы не знаете, что делаете, используйте его). итерации — необязательный parameter.

  важное замечание:
  function GJK чувствительна к крупным фигурам, поскольку внутри нее вычисляются значения площади со знаком. `c2GJK` в cute c2 называется по-разному, поэтому постарайтесь убедиться, что все ваши формы столкновений не являются гигантскими. Например, постарайтесь, чтобы объем всех ваших фигур был меньше 100.0f. Если вам нужны большие формы, вам следует использовать крошечную геометрию столкновений для всех симпатичных function c2 и просто отображать геометрию на экране больше, увеличивая ее масштаб.

  </details>

  **Реализация в заголовке:** [cute_c2.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-901) · [LMX adapter: geo.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-932)

  Источник: [cute_c2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-342) · [LMX adapter: geo.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-932) · [cute_c2.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-358) · [LMX adapter: geo.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-932)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7ceb1872dc84d7b0).

  <a id="reading-method-capi_7ceb1872dc84d7b0"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L827)

  **Форма вызова [`c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L827):**

  ```lm2
  geo.collision\cute_c2\c2Intersect(input_a input_b input_da input_db)
  ```

  **Реализация в заголовке:** [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-519) · [LMX adapter: geo.lm2:818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-818)

  Источник: [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-519) · [LMX adapter: geo.lm2:818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-818)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b021649bf645ab0c).

  <a id="reading-method-capi_b021649bf645ab0c"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1350)

  Возвращает true, если интересуют два заданных object.

  **Форма вызова [`ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1350):**

  ```lm2
  geo.collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
  ```

  **Реализация C:** [ccd.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-91)

  Источник: [ccd.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-93) · [LMX adapter: geo.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1340) · [ccd.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-96) · [LMX adapter: geo.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_6bc0a889cada71cd).

  <a id="reading-method-capi_6bc0a889cada71cd"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1381)

  Вычисляет проникновение obj2 в obj1. Возвращается глубина проникновения, направление и положение. Это значит, что если obj2 переводится на глубину расстояния в направлении dir, то object будут иметь соприкасающийся контакт, pos должна быть позицией в глобальных координатах, где должна иметь место сила.

  **Форма вызова [`ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1381):**

  ```lm2
  geo.collision\libccd\ccdGJKPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используется CCD+EPA алгоритм.

  Возвращает 0, если obj1 и obj2 пересекаются, а глубина, dir и pos заполняются, если заданы pointer, отличные от NULL.
  Если obj1 и obj2 не пересекаются, возвращается -1.
  Если memory allocation не удалось, возвращается -2.

  </details>

  **Реализация C:** [ccd.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-175)

  Источник: [ccd.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-110) · [LMX adapter: geo.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1364) · [ccd.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-124) · [LMX adapter: geo.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1364)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_644b2984617de276).

  <a id="reading-method-capi_644b2984617de276"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1414)

  Эта function вычисляет вектор разделения двух object. Вектор разделения — это минимальный перевод obj2 для разделения obj1 и obj2 (без пересечения). Возвращает 0, если obj1 и obj2 пересекаются и sep заполнен вектором перевода. Если obj1 и obj2 не пересекаются, возвращается -1. Если memory allocation не удалось, возвращается -2.

  **Форма вызова [`ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1414):**

  ```lm2
  geo.collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
  ```

  <a id="worked-capi_0eed090aaae55860"></a>
  **Пример на LMX · `ccdGJKSeparate`**

  Для двух тел проверим, нужно ли сдвинуть второе, чтобы они перестали пересекаться.

  ```lm2
  int:
      status := geo.collision\libccd\ccdGJKSeparate(first second settings displacement)
      hasDisplacement := status = 0
  ```

  При нулевом коде в `displacement` записан вектор сдвига. Код −1 означает, что пересечения нет, а −2 сообщает о нехватке памяти.

  **Реализация C:** [ccd.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-97)

  Источник: [ccd.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-99) · [LMX adapter: geo.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1400) · [ccd.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-107) · [LMX adapter: geo.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1400)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_0eed090aaae55860).

  <a id="reading-method-capi_0eed090aaae55860"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1359)

  Возвращает true, если два заданных object пересекаются — используется алгоритм MPR.

  **Форма вызова [`ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1359):**

  ```lm2
  geo.collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
  ```

  **Реализация C:** [mpr.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-99)

  Источник: [ccd.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-128) · [LMX adapter: geo.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1340) · [ccd.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-131) · [LMX adapter: geo.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1340)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ebb31df8d0febb52).

  <a id="reading-method-capi_ebb31df8d0febb52"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

<a id="example-capi_6bc0a889cada71cd"></a>
### Пример на LMX · `ccdGJKIntersect`

Два куба со стороной 2 имеют центры (0, 0, 0) и (3, 0, 0). Их грани параллельны координатным плоскостям. В `geometry` зададим функции, находящие крайнюю точку каждого куба в нужном направлении.

```lm2
IntersectingCubes:
    const: first :@
    const: second :@
    const: geometry :@geo.collision\libccd\ccd_t
    return: int
    run:
        return: geo.collision\libccd\ccdGJKIntersect(first second geometry)
```

Между кубами зазор 1 вдоль первой оси. Проверка пересечения вернёт 0.

[`ccdGJKIntersect`](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_6bc0a889cada71cd) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L56) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L70)

**Практические примеры**

- [Расстояние от точки до отрезка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#scenario-more_science_point_segment_clearance)

<a id="purpose-shapes"></a>
## Фигуры и границы

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B` | Пара двумерных фигур: circle, capsule, AABB или polygon согласно имени метода. |
| `ax`, `bx`, `bx_ptr` | Преобразования фигур в общее пространство. |
| `m`, `out` | Места для manifold либо результата пересечения. |
| `verts`, `count`, `p` | Массив двумерных вершин, их число и строящийся polygon. |

- [`geo.collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L172)

  **Форма вызова [`c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L172):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoAABB(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1376) · [LMX adapter: geo.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-165)

  Источник: [cute_c2.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-289) · [LMX adapter: geo.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1f7619bffab42ace).

  <a id="reading-method-capi_1f7619bffab42ace"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L429)

  **Форма вызова [`c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L429):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoAABBManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1784) · [LMX adapter: geo.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-421)

  Источник: [cute_c2.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-314) · [LMX adapter: geo.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f7c8f917aa244f58).

  <a id="reading-method-capi_f7c8f917aa244f58"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L442)

  **Форма вызова [`c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L442):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoCapsule(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1429) · [LMX adapter: geo.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-434)

  Источник: [cute_c2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-290) · [LMX adapter: geo.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-434)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_caac0f126563c0df).

  <a id="reading-method-capi_caac0f126563c0df"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L456)

  **Форма вызова [`c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L456):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1841) · [LMX adapter: geo.lm2:447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-447)

  Источник: [cute_c2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-315) · [LMX adapter: geo.lm2:447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2164ef3867deaa90).

  <a id="reading-method-capi_2164ef3867deaa90"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L473)

  **Форма вызова [`c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L473):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1447) · [LMX adapter: geo.lm2:461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-461)

  Источник: [cute_c2.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-293) · [LMX adapter: geo.lm2:461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-461)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_e19f2804269d45a0).

  <a id="reading-method-capi_e19f2804269d45a0"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L492)

  Формирует c2Poly и использует c2PolytoPolyManifold.

  **Форма вызова [`c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L492):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1932) · [LMX adapter: geo.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-478)

  Источник: [cute_c2.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1931) · [LMX adapter: geo.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-478) · [cute_c2.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-318) · [LMX adapter: geo.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-478)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_05fcbf54452de098).

  <a id="reading-method-capi_05fcbf54452de098"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L184)

  **Форма вызова [`c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L184):**

  ```lm2
  geo.collision\cute_c2\c2CapsuletoCapsule(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1435) · [LMX adapter: geo.lm2:177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-177)

  Источник: [cute_c2.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-291) · [LMX adapter: geo.lm2:177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_52b77997513b0e97).

  <a id="reading-method-capi_52b77997513b0e97"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L505)

  **Форма вызова [`c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L505):**

  ```lm2
  geo.collision\cute_c2\c2CapsuletoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1852) · [LMX adapter: geo.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-497)

  Источник: [cute_c2.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-316) · [LMX adapter: geo.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-497)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_576e713c2fcbef54).

  <a id="reading-method-capi_576e713c2fcbef54"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L522)

  **Форма вызова [`c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L522):**

  ```lm2
  geo.collision\cute_c2\c2CapsuletoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1453) · [LMX adapter: geo.lm2:510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-510)

  Источник: [cute_c2.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-294) · [LMX adapter: geo.lm2:510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-510)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1b96a912e50f5a2c).

  <a id="reading-method-capi_1b96a912e50f5a2c"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L540)

  **Форма вызова [`c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L540):**

  ```lm2
  geo.collision\cute_c2\c2CapsuletoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2052) · [LMX adapter: geo.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-527)

  Источник: [cute_c2.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-319) · [LMX adapter: geo.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-527)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_e243a2dbb850e17d).

  <a id="reading-method-capi_e243a2dbb850e17d"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L553)

  **Форма вызова [`c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L553):**

  ```lm2
  geo.collision\cute_c2\c2CircletoAABB(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1367) · [LMX adapter: geo.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-545)

  Источник: [cute_c2.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-287) · [LMX adapter: geo.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-545)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1894ad112fcaaf21).

  <a id="reading-method-capi_1894ad112fcaaf21"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L567)

  **Форма вызова [`c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L567):**

  ```lm2
  geo.collision\cute_c2\c2CircletoAABBManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1708) · [LMX adapter: geo.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-558)

  Источник: [cute_c2.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-312) · [LMX adapter: geo.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-558)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be428887cfa981cd).

  <a id="reading-method-capi_be428887cfa981cd"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L581)

  См.: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html.

  **Форма вызова [`c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L581):**

  ```lm2
  geo.collision\cute_c2\c2CircletoCapsule(input_A input_B)
  ```

  <a id="worked-capi_c819d89ca70b8a41"></a>
  **Пример на LMX · `c2CircletoCapsule`**

  Сверим ответ `c2CircletoCapsule` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := geo.collision\cute_c2\c2CircletoCapsule(A B)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [cute_c2.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1402) · [LMX adapter: geo.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-572)

  Источник: [cute_c2.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1401) · [LMX adapter: geo.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-572) · [cute_c2.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-288) · [LMX adapter: geo.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-572)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c819d89ca70b8a41).

  <a id="reading-method-capi_c819d89ca70b8a41"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L595)

  **Форма вызова [`c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L595):**

  ```lm2
  geo.collision\cute_c2\c2CircletoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1765) · [LMX adapter: geo.lm2:586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-586)

  Источник: [cute_c2.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-313) · [LMX adapter: geo.lm2:586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-586)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_9906dc148100cb9c).

  <a id="reading-method-capi_9906dc148100cb9c"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L197)

  boolean обнаружение столкновений, эти версии работают быстрее, чем версии коллектора, но дают только результат YES/нет результата.

  **Форма вызова [`c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L197):**

  ```lm2
  geo.collision\cute_c2\c2CircletoCircle(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1358) · [LMX adapter: geo.lm2:189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-189)

  Источник: [cute_c2.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-284) · [LMX adapter: geo.lm2:189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-189) · [cute_c2.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-286) · [LMX adapter: geo.lm2:189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-189)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c7c06695b6a0cf60).

  <a id="reading-method-capi_c7c06695b6a0cf60"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

  <a id="scenario-more_systems_circle_contact"></a>
  **Найти глубину пересечения двух кругов**

  Два круга радиуса 1 стоят на расстоянии 1,5. Проверим пересечение и получим контакт: нормаль указывает направление раздвижения, глубина — величину наложения.

  ```lm3
  include: "../bindings/geo.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsCircleContact:
      return: int
      run:
          geo.collision\cute_c2\c2Circle: a b
          contact :geo.collision\cute_c2\c2Manifold
          a\p\x := 0
          a\p\y := 0
          a\r := 1
          b\p\x := 1.5
          b\p\y := 0
          b\r := 1
          standard.assert(geo.collision\cute_c2\c2CircletoCircle(a b))
          geo.collision\cute_c2\c2CircletoCircleManifold(a b @contact)
          standard.assert(contact\count = 1 && contact\depths[0] > 0.49999 && contact\depths[0] < 0.50001)
          standard.assert(contact\n\x > 0.99999 && contact\n\x < 1.00001 && contact\n\y = 0)
          b\p\x := 3
          standard.assert(geo.collision\cute_c2\c2CircletoCircle(a b) = 0)
          standard.puts("circle penetration = 0.5; moved circles are disjoint")
          return: 0
  ```

  Глубина равна 0,5. После переноса второго центра в точку (3, 0) круги больше не пересекаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.lm3&lang=ru&ref=main#line-1)

- [`geo.collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L611)

  создание многообразия. Эти function (обычно) медленнее, чем boolean версии, но вычисляют одну или две точки, представляющие плоскость контакта. Эта информация обычно необходима для разрешения и предотвращения столкновений фигур. Если конфликта не произошло, элемент счетчика структуры коллектора устанавливается на 0.

  **Форма вызова [`c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L611):**

  ```lm2
  geo.collision\cute_c2\c2CircletoCircleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1691) · [LMX adapter: geo.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-600)

  Источник: [cute_c2.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-306) · [LMX adapter: geo.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-600) · [cute_c2.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-311) · [LMX adapter: geo.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-600)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_61ba49f01970b4b9).

  <a id="reading-method-capi_61ba49f01970b4b9"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L628)

  **Форма вызова [`c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L628):**

  ```lm2
  geo.collision\cute_c2\c2CircletoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1441) · [LMX adapter: geo.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-616)

  Источник: [cute_c2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-292) · [LMX adapter: geo.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-616)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7919335e68a0564b).

  <a id="reading-method-capi_7919335e68a0564b"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L646)

  **Форма вызова [`c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L646):**

  ```lm2
  geo.collision\cute_c2\c2CircletoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1879) · [LMX adapter: geo.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-633)

  Источник: [cute_c2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-317) · [LMX adapter: geo.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4448a7849196aca6).

  <a id="reading-method-capi_4448a7849196aca6"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1053)

  Вычисляет двумерную выпуклую оболочку. Ничего не будет делать, если подано менее двух вертов. Если указано более C2_MAX_POLYGON_VERTS, дополнительные параметры игнорируются.

  **Форма вызова [`c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1053):**

  ```lm2
  geo.collision\cute_c2\c2Hull(input_verts input_count)
  ```

  **Реализация в заголовке:** [cute_c2.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1195) · [LMX adapter: geo.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1044)

  Источник: [cute_c2.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-415) · [LMX adapter: geo.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1044) · [cute_c2.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-417) · [LMX adapter: geo.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1044)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3e522ed6e3d77237).

  <a id="reading-method-capi_3e522ed6e3d77237"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1149)

  запускает c2Hull и c2Norms, предполагает, что для p->verts и p->count установлены действительные значения

  **Форма вызова [`c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1149):**

  ```lm2
  geo.collision\cute_c2\c2MakePoly(input_p)
  ```

  **Реализация в заголовке:** [cute_c2.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1261) · [LMX adapter: geo.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1144)

  Источник: [cute_c2.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-420) · [LMX adapter: geo.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1144) · [cute_c2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-421) · [LMX adapter: geo.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1144)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_0905d734027bce8c).

  <a id="reading-method-capi_0905d734027bce8c"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1096)

  **Форма вызова [`c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1096):**

  ```lm2
  geo.collision\cute_c2\c2PolytoPoly(input_A input_ax input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1459) · [LMX adapter: geo.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1081)

  Источник: [cute_c2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-295) · [LMX adapter: geo.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1081)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a3a0c33938ca43e7).

  <a id="reading-method-capi_a3a0c33938ca43e7"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1121)

  Полный обзор алгоритма см. в лекции Дирка Грегориуса 2013 GDC  по теореме о разделяющей оси. Краткое описание: Испытание A на гранях B, испытание B на гранях A. Определить опорную и инцидентную формы (обозначенные r и i соответственно). Определить опорную грань как ось минимального проникновения. Найти падающую грань, которая наиболее антинормальна. Обрезать инцидентную грань по боковым плоскостям эталонной грани. Сохранять все точки позади эталонной грани.

  **Форма вызова [`c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1121):**

  ```lm2
  geo.collision\cute_c2\c2PolytoPolyManifold(input_A input_ax input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2195) · [LMX adapter: geo.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1101)

  Источник: [cute_c2.h:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2187) · [LMX adapter: geo.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1101) · [cute_c2.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-320) · [LMX adapter: geo.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a31968e15b3df06d).

  <a id="reading-method-capi_a31968e15b3df06d"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L660)

  **Форма вызова [`c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L660):**

  ```lm2
  geo.collision\cute_c2\c2RaytoAABB(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1502) · [LMX adapter: geo.lm2:651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-651)

  Источник: [cute_c2.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-302) · [LMX adapter: geo.lm2:651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-651)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_47d8caef8e09a0e3).

  <a id="reading-method-capi_47d8caef8e09a0e3"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L674)

  **Форма вызова [`c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L674):**

  ```lm2
  geo.collision\cute_c2\c2RaytoCapsule(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1581) · [LMX adapter: geo.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-665)

  Источник: [cute_c2.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-303) · [LMX adapter: geo.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-665)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_22e87aaee1258a76).

  <a id="reading-method-capi_22e87aaee1258a76"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L690)

  Вывод операций с лучами помещается в структуру c2Raycast, которая представляет местоположение попадания луча. параметр out не содержит значимой информации, если эти функции возвращают 0

  **Форма вызова [`c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L690):**

  ```lm2
  geo.collision\cute_c2\c2RaytoCircle(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1465) · [LMX adapter: geo.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-679)

  Источник: [cute_c2.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-297) · [LMX adapter: geo.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-679) · [cute_c2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-301) · [LMX adapter: geo.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-679)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_6e06e5206151a291).

  <a id="reading-method-capi_6e06e5206151a291"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L727)

  **Форма вызова [`c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L727):**

  ```lm2
  geo.collision\cute_c2\c2RaytoPoly(input_A input_B input_bx_ptr input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1654) · [LMX adapter: geo.lm2:714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-714)

  Источник: [cute_c2.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-304) · [LMX adapter: geo.lm2:714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-714)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_734348796b887bfd).

  <a id="reading-method-capi_734348796b887bfd"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

<a id="example-capi_c7c06695b6a0cf60"></a>
### Пример на LMX · `c2CircletoCircle`

Два круга радиуса 1 имеют центры (0, 0) и (1, 0). Проверим, пересекаются ли они.

```lm2
OverlappingDiscs:
    first :geo.collision\cute_c2\c2Circle
    second :geo.collision\cute_c2\c2Circle
    return: int
    run:
        return: geo.collision\cute_c2\c2CircletoCircle(first second)
```

Расстояние между центрами равно 1, сумма радиусов равна 2. Результат 1 подтверждает пересечение.

[`c2CircletoCircle`](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c7c06695b6a0cf60) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L49) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L62)

**Практические примеры**

- [Найти глубину пересечения двух кругов](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#scenario-more_systems_circle_contact)

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Запрос расстояния находит ближайшие точки; raycast ищет пересечение луча с фигурой. Направление, длина луча и преобразования фигур передаются явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `P`, `a`, `b`, `c`, `d` | Точка и концы отрезка/вершины треугольника для вычисления расстояния. |
| `witness` | Место для ближайшей точки на фигуре. |
| `q`, `angle`, `axis` | Кватернион, угол в радианах и ось поворота для установки/чтения ориентации. |

- [`geo.collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L373)

  **Форма вызова [`c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L373):**

  ```lm2
  geo.collision\cute_c2\c2Dot(input_a input_b)
  ```

  <a id="worked-capi_88ea02d6ebf2df28"></a>
  **Пример на LMX · `c2Dot`**

  Измерим отклонение результата `c2Dot` от опорного значения `reference`.

  ```lm2
  float:
      observed := geo.collision\cute_c2\c2Dot(a b), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-464) · [LMX adapter: geo.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-361)

  Источник: [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-464) · [LMX adapter: geo.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-361)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_88ea02d6ebf2df28).

  <a id="reading-method-capi_88ea02d6ebf2df28"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1458)

  **Форма вызова [`ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1458):**

  ```lm2
  geo.collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
  ```

  **Реализация в заголовке:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-116) · [LMX adapter: geo.lm2:1448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1448)

  Источник: [quat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-44) · [LMX adapter: geo.lm2:1448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1448)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_93240ac296a61c3b).

  <a id="reading-method-capi_93240ac296a61c3b"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1592)

  Перекрестное произведение: d = a x b.

  **Форма вызова [`ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1592):**

  ```lm2
  geo.collision\libccd\ccdVec3Cross(input_d input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-329) · [LMX adapter: geo.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1581)

  Источник: [vec3.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-177) · [LMX adapter: geo.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1581) · [vec3.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-180) · [LMX adapter: geo.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1581)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c4ca968e6236c1df).

  <a id="reading-method-capi_c4ca968e6236c1df"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1706)

  Скалярное произведение двух векторов.

  **Форма вызова [`ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1706):**

  ```lm2
  geo.collision\libccd\ccdVec3Dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-319) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1688)

  Источник: [vec3.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-172) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1688) · [vec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-175) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1688)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_9ba547e077fffd17).

  <a id="reading-method-capi_9ba547e077fffd17"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1638)

  Возвращает расстояние^2 от точки P до сегмента ab. Если свидетель не NULL, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

  **Форма вызова [`ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1638):**

  ```lm2
  geo.collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
  ```

  **Реализация C:** [vec3.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-130)

  Источник: [vec3.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-183) · [LMX adapter: geo.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1627) · [vec3.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-188) · [LMX adapter: geo.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1627)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_3a8687f038a297c4).

  <a id="reading-method-capi_3a8687f038a297c4"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

  <a id="scenario-more_science_point_segment_clearance"></a>
  **Расстояние от точки до отрезка**

  Найдём ближайшую точку отрезка от (0,0,0) до (4,0,0) для точки (2,3,0). Функция возвращает квадрат расстояния и саму ближайшую точку.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/geo.lm2"
  include: "../bindings/math.lm2"

  PointSegmentClearance:
      return: int
      run:
          geo.collision\libccd\ccd_vec3_t: a b point nearest
          geo.collision\ccdVec3Set(@a 0 0 0)
          geo.collision\ccdVec3Set(@b 4 0 0)
          geo.collision\ccdVec3Set(@point 2 3 0)
          squared :double geo.collision\ccdVec3PointSegmentDist2(@point @a @b @nearest)
          standard.assert(math.fabs(squared - 9) < 1e-12)
          standard.assert(math.fabs(geo.collision\ccdVec3X(@nearest) - 2) < 1e-12)
          standard.assert(geo.collision\ccdVec3Y(@nearest) = 0 && geo.collision\ccdVec3Z(@nearest) = 0)
          standard.puts("nearest point = (2, 0, 0); squared clearance = 9")
          return: 0
  ```

  Ближайшая точка равна (2,0,0), квадрат расстояния — 9, то есть зазор равен 3. Проверяем геометрический результат без вычисления лишнего квадратного корня.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.lm3&lang=ru&ref=main#line-1)

- [`geo.collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1622)

  Возвращает расстояние^2 точки P от треугольника, образованного тройкой a, b, c. Если указан вектор-свидетель, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

  **Форма вызова [`ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1622):**

  ```lm2
  geo.collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
  ```

  **Реализация C:** [vec3.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-137)

  Источник: [vec3.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-193) · [LMX adapter: geo.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1610) · [vec3.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-198) · [LMX adapter: geo.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1610)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ebb5b32ca7e38679).

  <a id="reading-method-capi_ebb5b32ca7e38679"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

<a id="purpose-support"></a>
## Контексты и настройки вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Векторы, преобразования или кватернионы вспомогательной арифметики. В `ccdVec3*` изменяемый первый аргумент получает результат. |
| `dest`, `src`, `out` | Явные назначение/источник копирования и место результата. |
| `x`, `y`, `z`, `radians` | Координаты компонентов и угол поворота в радианах. |
| `s`, `k`, `val`, `lo`, `hi` | Скалярный множитель, значение заполнения либо границы ограничения. |

- [`geo.collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L268)

  **Форма вызова [`c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L268):**

  ```lm2
  geo.collision\cute_c2\c2Absv(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-474) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  Источник: [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-474) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b9a7de0b6dac141a).

  <a id="reading-method-capi_b9a7de0b6dac141a"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L333)

  **Форма вызова [`c2Add`](../../docs/core_catalog/bindings/geo.lm2#L333):**

  ```lm2
  geo.collision\cute_c2\c2Add(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-462) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  Источник: [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-462) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ca799efe0a30c69f).

  <a id="reading-method-capi_ca799efe0a30c69f"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1064)

  **Форма вызова [`c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1064):**

  ```lm2
  geo.collision\cute_c2\c2BBVerts(input_out input_bb)
  ```

  **Реализация в заголовке:** [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-521) · [LMX adapter: geo.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1058)

  Источник: [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-521) · [LMX adapter: geo.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1058)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1b7869f7eba89ded).

  <a id="reading-method-capi_1b7869f7eba89ded"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L273)

  **Форма вызова [`c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L273):**

  ```lm2
  geo.collision\cute_c2\c2CCW90(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-469) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  Источник: [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-469) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be2125befcecddff).

  <a id="reading-method-capi_be2125befcecddff"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L304)

  **Форма вызова [`c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L304):**

  ```lm2
  geo.collision\cute_c2\c2Clampv(input_a input_lo input_hi)
  ```

  **Реализация в заголовке:** [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-473) · [LMX adapter: geo.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-297)

  Источник: [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-473) · [LMX adapter: geo.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-297)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_bbeb0aef16e7b22b).

  <a id="reading-method-capi_bbeb0aef16e7b22b"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L367)

  **Форма вызова [`c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L367):**

  ```lm2
  geo.collision\cute_c2\c2Det2(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-470) · [LMX adapter: geo.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-361)

  Источник: [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-470) · [LMX adapter: geo.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-361)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7ac7997858a16472).

  <a id="reading-method-capi_7ac7997858a16472"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L750)

  **Форма вызова [`c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L750):**

  ```lm2
  geo.collision\cute_c2\c2Dist(input_h input_p)
  ```

  **Реализация в заголовке:** [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-515) · [LMX adapter: geo.lm2:743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-743)

  Источник: [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-515) · [LMX adapter: geo.lm2:743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-743)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_12ddcb4e56d43fc9).

  <a id="reading-method-capi_12ddcb4e56d43fc9"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L839)

  **Форма вызова [`c2Div`](../../docs/core_catalog/bindings/geo.lm2#L839):**

  ```lm2
  geo.collision\cute_c2\c2Div(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-467) · [LMX adapter: geo.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-832)

  Источник: [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-467) · [LMX adapter: geo.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c81faf46273d02a5).

  <a id="reading-method-capi_c81faf46273d02a5"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L313)

  **Форма вызова [`c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L313):**

  ```lm2
  geo.collision\cute_c2\c2Hmax(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-476) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-308)

  Источник: [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-476) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-308)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b2f7e81014b74b83).

  <a id="reading-method-capi_b2f7e81014b74b83"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L318)

  **Форма вызова [`c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L318):**

  ```lm2
  geo.collision\cute_c2\c2Hmin(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-475) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-308)

  Источник: [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-475) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-308)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c6cde31c783ab631).

  <a id="reading-method-capi_c6cde31c783ab631"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L323)

  **Форма вызова [`c2Len`](../../docs/core_catalog/bindings/geo.lm2#L323):**

  ```lm2
  geo.collision\cute_c2\c2Len(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-477) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-308)

  Источник: [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-477) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-308)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_5ba1c9535dcd7c18).

  <a id="reading-method-capi_5ba1c9535dcd7c18"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L813)

  **Форма вызова [`c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L813):**

  ```lm2
  geo.collision\cute_c2\c2Lerp(input_a input_b input_t)
  ```

  **Реализация в заголовке:** [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-481) · [LMX adapter: geo.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-805)

  Источник: [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-481) · [LMX adapter: geo.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-805)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_49359d19b3e9c8d1).

  <a id="reading-method-capi_49359d19b3e9c8d1"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L339)

  **Форма вызова [`c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L339):**

  ```lm2
  geo.collision\cute_c2\c2Maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-472) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  Источник: [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-472) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_870fb96f32e3cd08).

  <a id="reading-method-capi_870fb96f32e3cd08"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L345)

  **Форма вызова [`c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L345):**

  ```lm2
  geo.collision\cute_c2\c2Minv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-471) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  Источник: [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-471) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cdc81af6b117d57a).

  <a id="reading-method-capi_cdc81af6b117d57a"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L219)

  **Форма вызова [`c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L219):**

  ```lm2
  geo.collision\cute_c2\c2Mulmm(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-502) · [LMX adapter: geo.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-213)

  Источник: [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-502) · [LMX adapter: geo.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-213)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b0e6e39224bd9ad0).

  <a id="reading-method-capi_b0e6e39224bd9ad0"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L225)

  **Форма вызова [`c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L225):**

  ```lm2
  geo.collision\cute_c2\c2MulmmT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-503) · [LMX adapter: geo.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-213)

  Источник: [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-503) · [LMX adapter: geo.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-213)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_17a42b77ed2e75aa).

  <a id="reading-method-capi_17a42b77ed2e75aa"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L762)

  **Форма вызова [`c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L762):**

  ```lm2
  geo.collision\cute_c2\c2Mulmv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-500) · [LMX adapter: geo.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-755)

  Источник: [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-500) · [LMX adapter: geo.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-755)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_306c0ae98c8c896a).

  <a id="reading-method-capi_306c0ae98c8c896a"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L768)

  **Форма вызова [`c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L768):**

  ```lm2
  geo.collision\cute_c2\c2MulmvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-501) · [LMX adapter: geo.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-755)

  Источник: [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-501) · [LMX adapter: geo.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-755)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cc3917f65799ab84).

  <a id="reading-method-capi_cc3917f65799ab84"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L237)

  **Форма вызова [`c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L237):**

  ```lm2
  geo.collision\cute_c2\c2Mulrr(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-497) · [LMX adapter: geo.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-230)

  Источник: [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-497) · [LMX adapter: geo.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3bea752901c588eb).

  <a id="reading-method-capi_3bea752901c588eb"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L244)

  **Форма вызова [`c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L244):**

  ```lm2
  geo.collision\cute_c2\c2MulrrT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-498) · [LMX adapter: geo.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-230)

  Источник: [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-498) · [LMX adapter: geo.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_641d7d6099c28a85).

  <a id="reading-method-capi_641d7d6099c28a85"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L781)

  **Форма вызова [`c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L781):**

  ```lm2
  geo.collision\cute_c2\c2Mulrv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-495) · [LMX adapter: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-773)

  Источник: [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-495) · [LMX adapter: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-773)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_316a29dcf84e3ee7).

  <a id="reading-method-capi_316a29dcf84e3ee7"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L788)

  **Форма вызова [`c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L788):**

  ```lm2
  geo.collision\cute_c2\c2MulrvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-496) · [LMX adapter: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-773)

  Источник: [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-496) · [LMX adapter: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-773)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3eaeb4232e4f10c3).

  <a id="reading-method-capi_3eaeb4232e4f10c3"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L845)

  **Форма вызова [`c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L845):**

  ```lm2
  geo.collision\cute_c2\c2Mulvs(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-465) · [LMX adapter: geo.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-832)

  Источник: [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-465) · [LMX adapter: geo.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_131a5aea0bf81ac8).

  <a id="reading-method-capi_131a5aea0bf81ac8"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L351)

  **Форма вызова [`c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L351):**

  ```lm2
  geo.collision\cute_c2\c2Mulvv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-466) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  Источник: [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-466) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_0ea98f9859ae4f14).

  <a id="reading-method-capi_0ea98f9859ae4f14"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L869)

  **Форма вызова [`c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L869):**

  ```lm2
  geo.collision\cute_c2\c2Mulxh(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-517) · [LMX adapter: geo.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-861)

  Источник: [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-517) · [LMX adapter: geo.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-861)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f865084132de49d5).

  <a id="reading-method-capi_f865084132de49d5"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L876)

  **Форма вызова [`c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L876):**

  ```lm2
  geo.collision\cute_c2\c2MulxhT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-518) · [LMX adapter: geo.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-861)

  Источник: [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-518) · [LMX adapter: geo.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-861)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_26270bc9116224df).

  <a id="reading-method-capi_26270bc9116224df"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L889)

  **Форма вызова [`c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L889):**

  ```lm2
  geo.collision\cute_c2\c2Mulxv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-507) · [LMX adapter: geo.lm2:881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-881)

  Источник: [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-507) · [LMX adapter: geo.lm2:881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-881)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be6ea5534d175035).

  <a id="reading-method-capi_be6ea5534d175035"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L896)

  **Форма вызова [`c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L896):**

  ```lm2
  geo.collision\cute_c2\c2MulxvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-508) · [LMX adapter: geo.lm2:881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-881)

  Источник: [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-508) · [LMX adapter: geo.lm2:881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-881)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cd7217af35070468).

  <a id="reading-method-capi_cd7217af35070468"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L385)

  **Форма вызова [`c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L385):**

  ```lm2
  geo.collision\cute_c2\c2Mulxx(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-509) · [LMX adapter: geo.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-378)

  Источник: [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-509) · [LMX adapter: geo.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-378)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f3fdfcd919f841f5).

  <a id="reading-method-capi_f3fdfcd919f841f5"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L392)

  **Форма вызова [`c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L392):**

  ```lm2
  geo.collision\cute_c2\c2MulxxT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-510) · [LMX adapter: geo.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-378)

  Источник: [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-510) · [LMX adapter: geo.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-378)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_5b04858576c94dd6).

  <a id="reading-method-capi_5b04858576c94dd6"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L278)

  **Форма вызова [`c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L278):**

  ```lm2
  geo.collision\cute_c2\c2Neg(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-480) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  Источник: [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-480) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_d3e4b43f5bf1ba24).

  <a id="reading-method-capi_d3e4b43f5bf1ba24"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L283)

  **Форма вызова [`c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L283):**

  ```lm2
  geo.collision\cute_c2\c2Norm(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-478) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  Источник: [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-478) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1179e64d6de84967).

  <a id="reading-method-capi_1179e64d6de84967"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1076)

  **Форма вызова [`c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1076):**

  ```lm2
  geo.collision\cute_c2\c2Norms(input_verts input_norms input_count)
  ```

  **Реализация в заголовке:** [cute_c2.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1250) · [LMX adapter: geo.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1069)

  Источник: [cute_c2.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-418) · [LMX adapter: geo.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1069)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3cca7066ae2f56b0).

  <a id="reading-method-capi_3cca7066ae2f56b0"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L208)

  полупространственные операции

  **Форма вызова [`c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L208):**

  ```lm2
  geo.collision\cute_c2\c2Origin(input_h)
  ```

  **Реализация в заголовке:** [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-514) · [LMX adapter: geo.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-202)

  Источник: [cute_c2.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-513) · [LMX adapter: geo.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-202) · [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-514) · [LMX adapter: geo.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-202)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1d00b18f9f17d0a9).

  <a id="reading-method-capi_1d00b18f9f17d0a9"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L801)

  **Форма вызова [`c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L801):**

  ```lm2
  geo.collision\cute_c2\c2Parallel(input_a input_b input_kTol)
  ```

  **Реализация в заголовке:** [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-482) · [LMX adapter: geo.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-793)

  Источник: [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-482) · [LMX adapter: geo.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-793)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a050842712e1f701).

  <a id="reading-method-capi_a050842712e1f701"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L403)

  ротация

  **Форма вызова [`c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L403):**

  ```lm2
  geo.collision\cute_c2\c2Rot(input_radians)
  ```

  **Реализация в заголовке:** [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-491) · [LMX adapter: geo.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-397)

  Источник: [cute_c2.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-490) · [LMX adapter: geo.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-397) · [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-491) · [LMX adapter: geo.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-397)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c8d948d0d4b2b826).

  <a id="reading-method-capi_c8d948d0d4b2b826"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1130)

  **Форма вызова [`c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1130):**

  ```lm2
  geo.collision\cute_c2\c2RotIdentity()
  ```

  **Реализация в заголовке:** [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-492) · [LMX adapter: geo.lm2:1125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1125)

  Источник: [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-492) · [LMX adapter: geo.lm2:1125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1125)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_63e02f002374c80d).

  <a id="reading-method-capi_63e02f002374c80d"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L253)

  **Форма вызова [`c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L253):**

  ```lm2
  geo.collision\cute_c2\c2RotX(input_r)
  ```

  **Реализация в заголовке:** [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-493) · [LMX adapter: geo.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-248)

  Источник: [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-493) · [LMX adapter: geo.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_d7e47d1318d6199b).

  <a id="reading-method-capi_d7e47d1318d6199b"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L258)

  **Форма вызова [`c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L258):**

  ```lm2
  geo.collision\cute_c2\c2RotY(input_r)
  ```

  **Реализация в заголовке:** [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-494) · [LMX adapter: geo.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-248)

  Источник: [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-494) · [LMX adapter: geo.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ffd0c710f631085c).

  <a id="reading-method-capi_ffd0c710f631085c"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L288)

  **Форма вызова [`c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L288):**

  ```lm2
  geo.collision\cute_c2\c2SafeNorm(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-479) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  Источник: [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-479) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_521b2a5c55901219).

  <a id="reading-method-capi_521b2a5c55901219"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1025)

  **Форма вызова [`c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1025):**

  ```lm2
  geo.collision\cute_c2\c2SinCos(input_radians input_s input_c)
  ```

  **Реализация в заголовке:** [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-447) · [LMX adapter: geo.lm2:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1018)

  Источник: [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-447) · [LMX adapter: geo.lm2:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1018)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_208a01a5937e2dae).

  <a id="reading-method-capi_208a01a5937e2dae"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L293)

  **Форма вызова [`c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L293):**

  ```lm2
  geo.collision\cute_c2\c2Skew(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-468) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  Источник: [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-468) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ca6aa26a754ed7ef).

  <a id="reading-method-capi_ca6aa26a754ed7ef"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L357)

  **Форма вызова [`c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L357):**

  ```lm2
  geo.collision\cute_c2\c2Sub(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-463) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  Источник: [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-463) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2b4562bc06015fea).

  <a id="reading-method-capi_2b4562bc06015fea"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L927)

  Это расширенная function, предназначенная для людей, которые знают, что делают.

  **Форма вызова [`c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L927):**

  ```lm2
  geo.collision\cute_c2\c2TOI(input_A input_typeA input_ax_ptr input_vA input_B input_typeB input_bx_ptr input_vB input_use_radius)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет время удара формы A и формы B. Скорость каждой формы определяется vA и vB соответственно. Фигурам *не* разрешено вращаться с течением времени.

  Предполагается, что скорость представляет собой изменение движения с момента времени 0 до времени 1, поэтому return value будет числом от 0 до 1. Чтобы переместить каждую фигуру в конфликтующую конфигурацию, умножьте vA и vB на return value. ax_ptr и bx_ptr являются дополнительными parameter для преобразования каждой фигуры и обычно используются для многоугольных фигур для преобразования из модели в мировое пространство.

  Установите для них значение NULL, чтобы представить преобразования идентичности. итерации — необязательный parameter. use_radius будет применять радиусы для капсул и кругов (если установлено значение false, сферы рассматриваются как точки, а капсулы — как сегменты линий, т. е. лучи).

  важное замечание:
  function c2TOI можно использовать для реализации "swept character controller", но сделать это может быть сложно. Допустим, мы вычисляем время удара с помощью `c2TOI`, перемещаем фигуры к моменту удара и корректируем скорость, обнуляя скорость вдоль нормали к поверхности.
  Если мы затем снова вызовем `c2TOI`, это потерпит неудачу, поскольку будет считаться, что фигуры начинаются с конфликтующей конфигурации. Существует множество приемов, позволяющих обойти эту проблему, и
  все они предполагают предоставление передышки следующему вызову `c2TOI`. Рекомендуется использовать некоторые варианты следующего алгоритма:

  1. Позвоните в c2TOI.
  2. Переместите фигуры в TOI.
  3. . Слегка увеличьте размер одной или обеих фигур, чтобы они пересекались.
  Цель состоит в том, чтобы сделать фигуры пересекающимися численно, но не визуально.
  Другой вариант — вызвать c2TOI со слегка спущенными формами.
  Дополнительную информацию см. в function `c2Inflate`.
  4. Вычислите коллектор столкновений между завышенными фигурами (например, используйте c2PolytoPolyManifold).
  5. Аккуратно раздвиньте фигуры. Это даст следующему вызову c2TOI некоторую передышку.

  </details>

  **Реализация в заголовке:** [cute_c2.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1088) · [LMX adapter: geo.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-901)

  Источник: [cute_c2.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-370) · [LMX adapter: geo.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-901) · [cute_c2.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-399) · [LMX adapter: geo.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-901)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4702357cd5335eb2).

  <a id="reading-method-capi_4702357cd5335eb2"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L416)

  Остальные function в части, содержащей только заголовок, предназначены для внутреннего использования и используют личные соглашения об именах автора. Рекомендуется использовать собственную математическую библиотеку вместо встроенной в cute_c2, но для тех, кому интересно или интересно попробовать ее, вот подробности:

  **Форма вызова [`c2V`](../../docs/core_catalog/bindings/geo.lm2#L416):**

  ```lm2
  geo.collision\cute_c2\c2V(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function Mul используются для выполнения умножения. x означает преобразование, v означает вектор, s означает скаляр, r означает вращение, h означает полупространство, а T означает транспонирование. Например, c2MulxvT означает «умножить преобразование на вектор и транспонировать преобразование».

  векторные операции

  </details>

  **Реализация в заголовке:** [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-461) · [LMX adapter: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-407)

  Источник: [cute_c2.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-450) · [LMX adapter: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-407) · [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-461) · [LMX adapter: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c53f564f8928f7a7).

  <a id="reading-method-capi_c53f564f8928f7a7"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1139)

  трансформировать операции

  **Форма вызова [`c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1139):**

  ```lm2
  geo.collision\cute_c2\c2xIdentity()
  ```

  **Реализация в заголовке:** [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-506) · [LMX adapter: geo.lm2:1133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1133)

  Источник: [cute_c2.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-505) · [LMX adapter: geo.lm2:1133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1133) · [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-506) · [LMX adapter: geo.lm2:1133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1133)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_114e3c20083ecd0c).

  <a id="reading-method-capi_114e3c20083ecd0c"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1304)

  Возвращает true, если a и b равны. *

  **Форма вызова [`ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1304):**

  ```lm2
  geo.collision\libccd\ccdEq(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-221) · [LMX adapter: geo.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1297)

  Источник: [vec3.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-109) · [LMX adapter: geo.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1297) · [vec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-110) · [LMX adapter: geo.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1297)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_18caf5ebfbf9e9b5).

  <a id="reading-method-capi_18caf5ebfbf9e9b5"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1335)

  Первое направление по умолчанию.

  **Форма вызова [`ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1335):**

  ```lm2
  geo.collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
  ```

  **Реализация C:** [ccd.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-86)

  Источник: [ccd.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-72) · [LMX adapter: geo.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1325) · [ccd.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-75) · [LMX adapter: geo.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1325)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_918d28002d0c9ea3).

  <a id="reading-method-capi_918d28002d0c9ea3"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1314)

  Возвращает true, если val равно нулю. *

  **Форма вызова [`ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1314):**

  ```lm2
  geo.collision\libccd\ccdIsZero(input_val)
  ```

  **Реализация в заголовке:** [vec3.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-216) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1308)

  Источник: [vec3.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-107) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1308) · [vec3.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-108) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1308)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ffea12cdf4f1104c).

  <a id="reading-method-capi_ffea12cdf4f1104c"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1395)

  Вычисляет проникновение obj2 в obj1. Возвращаются глубина проникновения, направление и положение, т. е. если obj2 перемещается по вычисленной глубине в результирующем направлении, obj1 и obj2 будут иметь соприкасающийся контакт. Позиция — это точка в глобальных координатах, где должна иметь место сила.

  **Форма вызова [`ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1395):**

  ```lm2
  geo.collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используется алгоритм уточнения портала Минковского (MPR, он же XenoCollide, см. Game Programming Gem 7).

  Возвращает 0, если obj1 и obj2 пересекаются, в противном случае возвращается -1.

  </details>

  **Реализация C:** [mpr.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-117)

  Источник: [ccd.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-134) · [LMX adapter: geo.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1364) · [ccd.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-146) · [LMX adapter: geo.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1364)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_4c3090e68d08eb34).

  <a id="reading-method-capi_4c3090e68d08eb34"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1481)

  **Форма вызова [`ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1481):**

  ```lm2
  geo.collision\libccd\ccdQuatCopy(input_dest input_src)
  ```

  **Реализация в заголовке:** [quat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-100) · [LMX adapter: geo.lm2:1474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1474)

  Источник: [quat.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-40) · [LMX adapter: geo.lm2:1474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1474)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_2c9f763769c345de).

  <a id="reading-method-capi_2c9f763769c345de"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1650)

  Инвертирует кватернион. В случае успеха возвращает 0.

  **Форма вызова [`ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1650):**

  ```lm2
  geo.collision\libccd\ccdQuatInvert(input_q)
  ```

  **Реализация в заголовке:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-179) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

  Источник: [quat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-60) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643) · [quat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-64) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_7b9683dbd9ca0f47).

  <a id="reading-method-capi_7b9683dbd9ca0f47"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1470)

  **Форма вызова [`ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1470):**

  ```lm2
  geo.collision\libccd\ccdQuatInvert2(input_dest input_src)
  ```

  **Реализация в заголовке:** [quat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-194) · [LMX adapter: geo.lm2:1463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1463)

  Источник: [quat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-65) · [LMX adapter: geo.lm2:1463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1463)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_054c48d1ee8a64c6).

  <a id="reading-method-capi_054c48d1ee8a64c6"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1677)

  **Форма вызова [`ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1677):**

  ```lm2
  geo.collision\libccd\ccdQuatLen(input_q)
  ```

  **Реализация в заголовке:** [quat.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-87) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1672)

  Источник: [quat.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-37) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1672)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c79d0e55fd6915da).

  <a id="reading-method-capi_c79d0e55fd6915da"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1683)

  * INLINES ***

  **Форма вызова [`ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1683):**

  ```lm2
  geo.collision\libccd\ccdQuatLen2(input_q)
  ```

  <a id="worked-capi_e203008ee5d99d0c"></a>
  **Пример на LMX · `ccdQuatLen2`**

  Соберём входные данные для `ccdQuatLen2` в одном описании метода.

  ```lm2
  ReadCcdQuatLen2:
      const: q :@geo.collision\libccd\ccd_quat_t
      return: geo.collision\libccd\ccd_inline_ccd_real_t
      run:
          return: geo.collision\libccd\ccdQuatLen2(q)
  ```

  При вызове `run` получим значение типа `ccd_inline_ccd_real_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-75) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1672)

  Источник: [quat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-74) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1672) · [quat.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-36) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1672)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_e203008ee5d99d0c).

  <a id="reading-method-capi_e203008ee5d99d0c"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1494)

  q = q * q2

  **Форма вызова [`ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1494):**

  ```lm2
  geo.collision\libccd\ccdQuatMul(input_q input_q2)
  ```

  **Реализация в заголовке:** [quat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-151) · [LMX adapter: geo.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1485)

  Источник: [quat.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-49) · [LMX adapter: geo.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1485) · [quat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-52) · [LMX adapter: geo.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1485)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_f253d37051c5c50e).

  <a id="reading-method-capi_f253d37051c5c50e"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1509)

  д = а * б

  **Форма вызова [`ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1509):**

  ```lm2
  geo.collision\libccd\ccdQuatMul2(input_q input_a input_b)
  ```

  **Реализация в заголовке:** [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-158) · [LMX adapter: geo.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1499)

  Источник: [quat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-54) · [LMX adapter: geo.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1499) · [quat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-57) · [LMX adapter: geo.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1499)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_42616380d128f77b).

  <a id="reading-method-capi_42616380d128f77b"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1656)

  **Форма вызова [`ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1656):**

  ```lm2
  geo.collision\libccd\ccdQuatNormalize(input_q)
  ```

  **Реализация в заголовке:** [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-106) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

  Источник: [quat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-42) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_042eaebb961b52b5).

  <a id="reading-method-capi_042eaebb961b52b5"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1549)

  Поворот вектора v на кватернион q.

  **Форма вызова [`ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1549):**

  ```lm2
  geo.collision\libccd\ccdQuatRotVec(input_v input_q)
  ```

  **Реализация в заголовке:** [quat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-200) · [LMX adapter: geo.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1541)

  Источник: [quat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-68) · [LMX adapter: geo.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1541) · [quat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-71) · [LMX adapter: geo.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1541)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_8bc38776e0e76ce2).

  <a id="reading-method-capi_8bc38776e0e76ce2"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1427)

  **Форма вызова [`ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1427):**

  ```lm2
  geo.collision\libccd\ccdQuatScale(input_q input_k)
  ```

  **Реализация в заголовке:** [quat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-144) · [LMX adapter: geo.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1419)

  Источник: [quat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-47) · [LMX adapter: geo.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1419)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ff68009124284565).

  <a id="reading-method-capi_ff68009124284565"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1443)

  **Форма вызова [`ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1443):**

  ```lm2
  geo.collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
  ```

  **Реализация в заголовке:** [quat.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-92) · [LMX adapter: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)

  Источник: [quat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-39) · [LMX adapter: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_41007660bc3a0e29).

  <a id="reading-method-capi_41007660bc3a0e29"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1320)

  Возвращает знак значения.

  **Форма вызова [`ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1320):**

  ```lm2
  geo.collision\libccd\ccdSign(input_val)
  ```

  **Реализация в заголовке:** [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-206) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1308)

  Источник: [vec3.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-105) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1308) · [vec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-106) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1308)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_2c82d3cdedfa1202).

  <a id="reading-method-capi_2c82d3cdedfa1202"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1562)

  Добавляет координаты вектора w к вектору v. v = v + w

  **Форма вызова [`ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1562):**

  ```lm2
  geo.collision\libccd\ccdVec3Add(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-299) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554)

  Источник: [vec3.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-151) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554) · [vec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-154) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_65a3968744a01d79).

  <a id="reading-method-capi_65a3968744a01d79"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1569)

  v = ш

  **Форма вызова [`ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1569):**

  ```lm2
  geo.collision\libccd\ccdVec3Copy(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-281) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554)

  Источник: [vec3.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-141) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554) · [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-144) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_61e04c44a0b49cee).

  <a id="reading-method-capi_61e04c44a0b49cee"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1697)

  Возвращает расстояние между a и b.

  **Форма вызова [`ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1697):**

  ```lm2
  geo.collision\libccd\ccdVec3Dist2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-267) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1688)

  Источник: [vec3.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-133) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1688) · [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-136) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1688)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_327f50326bad13d0).

  <a id="reading-method-capi_327f50326bad13d0"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1719)

  Возвращает true, если a и b равны.

  **Форма вызова [`ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1719):**

  ```lm2
  geo.collision\libccd\ccdVec3Eq(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-255) · [LMX adapter: geo.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1710)

  Источник: [vec3.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-123) · [LMX adapter: geo.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1710) · [vec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-126) · [LMX adapter: geo.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1710)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_9fc95c637d97b8f2).

  <a id="reading-method-capi_9fc95c637d97b8f2"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1729)

  Возвращает квадрат длины вектора.

  **Форма вызова [`ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1729):**

  ```lm2
  geo.collision\libccd\ccdVec3Len2(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-262) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723)

  Источник: [vec3.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-128) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723) · [vec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-131) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_5109b193bd6148bd).

  <a id="reading-method-capi_5109b193bd6148bd"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1667)

  Нормализует заданный вектор к единичной длине.

  **Форма вызова [`ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1667):**

  ```lm2
  geo.collision\libccd\ccdVec3Normalize(input_d)
  ```

  **Реализация в заголовке:** [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-313) · [LMX adapter: geo.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1661)

  Источник: [vec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-166) · [LMX adapter: geo.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1661) · [vec3.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-169) · [LMX adapter: geo.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1661)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_37658ec0b8f4e19a).

  <a id="reading-method-capi_37658ec0b8f4e19a"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1522)

  д = д*к;

  **Форма вызова [`ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1522):**

  ```lm2
  geo.collision\libccd\ccdVec3Scale(input_d input_k)
  ```

  **Реализация в заголовке:** [vec3.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-306) · [LMX adapter: geo.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1514)

  Источник: [vec3.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-161) · [LMX adapter: geo.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1514) · [vec3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-164) · [LMX adapter: geo.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1514)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_01c6a315019a2b31).

  <a id="reading-method-capi_01c6a315019a2b31"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1536)

  **Форма вызова [`ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1536):**

  ```lm2
  geo.collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
  ```

  **Реализация в заголовке:** [vec3.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-274) · [LMX adapter: geo.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1527)

  Источник: [vec3.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-139) · [LMX adapter: geo.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1527)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_114136701cd97310).

  <a id="reading-method-capi_114136701cd97310"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1576)

  Вычитает координаты вектора w из вектора v. v = v - w

  **Форма вызова [`ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1576):**

  ```lm2
  geo.collision\libccd\ccdVec3Sub(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-286) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554)

  Источник: [vec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-146) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554) · [vec3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-149) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1554)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_4bbf79f8cdcee0c5).

  <a id="reading-method-capi_4bbf79f8cdcee0c5"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1605)

  д = v - ш

  **Форма вызова [`ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1605):**

  ```lm2
  geo.collision\libccd\ccdVec3Sub2(input_d input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-292) · [LMX adapter: geo.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1596)

  Источник: [vec3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-156) · [LMX adapter: geo.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1596) · [vec3.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-159) · [LMX adapter: geo.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1596)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_f885b45c72994398).

  <a id="reading-method-capi_f885b45c72994398"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1734)

  **Форма вызова [`ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1734):**

  ```lm2
  geo.collision\libccd\ccdVec3X(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-240) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723)

  Источник: [vec3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-119) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_d58b5c578838b73b).

  <a id="reading-method-capi_d58b5c578838b73b"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1739)

  **Форма вызова [`ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1739):**

  ```lm2
  geo.collision\libccd\ccdVec3Y(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-245) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723)

  Источник: [vec3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-120) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_a95d6466c4e2de16).

  <a id="reading-method-capi_a95d6466c4e2de16"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

- [`geo.collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1744)

  **Форма вызова [`ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1744):**

  ```lm2
  geo.collision\libccd\ccdVec3Z(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-250) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723)

  Источник: [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-121) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1723)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c6ff774bbae17ca2).

  <a id="reading-method-capi_c6ff774bbae17ca2"></a>

  [По теме: Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
