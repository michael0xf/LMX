# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo\collision`.

Для проверки столкновения задайте геометрию и преобразование каждого объекта. Двумерные примитивы можно проверять непосредственно; GJK и MPR используют методы приложения, возвращающие опорную точку выпуклого тела в заданном направлении.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_c2 | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L12) | Двумерные проверки столкновений, контактные данные и расстояния между простыми выпуклыми фигурами. |
| libccd | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L1314) | Обнаружение столкновений выпуклых фигур через опорные функции приложения и алгоритмы GJK или MPR. |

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

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1059)

  Надувание формы.

  **Форма вызова [`c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1059):**

  ```lm2
  geo\collision\cute_c2\c2Inflate(input_shape input_type input_skin_factor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно для численного увеличения или уменьшения многогранника. Например, при вызове function времени воздействия может быть полезно использовать фигуру немного меньшего размера. Затем, как только обе формы будут перемещены в момент удара, можно создать многообразие столкновений из немного больших (и теперь перекрывающихся) фигур.

  Важное примечание. Раздувание фигуры с острыми углами может привести к резкому смещению этих углов.
  Сдувание фигуры позволяет избежать этой проблемы, но сдувание очень маленькой фигуры может перевернуть ее.
  плоскости и в результате получается нечто, что больше не является выпуклым. Обязательно выберите подходящий скин-фактор, например 1.0e-6f.

  </details>

  **Реализация в заголовке:** [cute_c2.h:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1326) · [Адаптер LMX: geo.lm2:1050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1050)

  Источник: [cute_c2.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-401) · [Адаптер LMX: geo.lm2:1050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1050) · [cute_c2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-413) · [Адаптер LMX: geo.lm2:1050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1050)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_eadfeede3e68a243).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L753)

  **Форма вызова [`c2Project`](../../docs/core_catalog/bindings/geo.lm2#L753):**

  ```lm2
  geo\collision\cute_c2\c2Project(input_h input_p)
  ```

  <a id="worked-capi_6ae29fa33ad71b6d"></a>
  **Пример на LMX · `c2Project`**

  Соберём входные данные для `c2Project` в одном описании метода.

  ```lm2
  ReadC2Project:
      geo\collision\cute_c2\c2h: h
      geo\collision\cute_c2\c2v: p
      return: geo\collision\cute_c2\c2v
      run:
          return: geo\collision\cute_c2\c2Project(h p)
  ```

  При вызове `run` получим значение типа `c2v`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-746)

  Источник: [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-746)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_6ae29fa33ad71b6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L874)

  **Форма вызова [`c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L874):**

  ```lm2
  geo\collision\cute_c2\c2Transform(input_p input_radians)
  ```

  **Реализация в заголовке:** [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-511) · [Адаптер LMX: geo.lm2:867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-867)

  Источник: [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-511) · [Адаптер LMX: geo.lm2:867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-867)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a57e3a1f847aca53).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

<a id="purpose-intersection"></a>
## Пересечения и столкновения

Проверка пересечения возвращает факт контакта. Запрос контактного многообразия или глубины проникновения дополнительно вычисляет данные для разрешения столкновения.

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | Двумерные фигуры cute_c2, их типы и преобразования в общее пространство. |
| `obj1`, `obj2`, `ccd` | Трёхмерные объекты libccd и настройки с callback support-функций. |
| `out`, `m`, `outA`, `outB` | Результат столкновения, manifold или ближайшие точки на фигурах. |
| `use_radius`, `iterations`, `cache` | Учитывать радиусы оболочки, место для числа итераций и повторно используемый cache GJK. |

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L723)

  **Форма вызова [`c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L723):**

  ```lm2
  geo\collision\cute_c2\c2CastRay(input_A input_B input_bx input_typeB input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-637) · [Адаптер LMX: geo.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-709)

  Источник: [cute_c2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-429) · [Адаптер LMX: geo.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-709)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_055bc5d59d206cf4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L1005)

  **Форма вызова [`c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L1005):**

  ```lm2
  geo\collision\cute_c2\c2Collide(input_A input_ax input_typeA input_B input_bx input_typeB input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-589) · [Адаптер LMX: geo.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-986)

  Источник: [cute_c2.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-428) · [Адаптер LMX: geo.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4d9fc477aaf8834d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L1032)

  Общие процедуры обнаружения коллизий, полезные для игр, которые хотят использовать некоторый полиморфизм для написания более общего кода. Внутренне вызывает различные вышеуказанные function. Для AABB/кругов/капсул ax и bx игнорируются. Для полигонов ax и bx могут определять трансформации модели в мир (только для полигонов) или быть NULL для тождественных преобразований.

  **Форма вызова [`c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L1032):**

  ```lm2
  geo\collision\cute_c2\c2Collided(input_A input_ax input_typeA input_B input_bx input_typeB)
  ```

  **Реализация в заголовке:** [cute_c2.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-536) · [Адаптер LMX: geo.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1010)

  Источник: [cute_c2.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-423) · [Адаптер LMX: geo.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1010) · [cute_c2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-427) · [Адаптер LMX: geo.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1010)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2a2e753ef9aa55f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L981)

  Это расширенная function, предназначенная для людей, которые знают, что делают.

  **Форма вызова [`c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L981):**

  ```lm2
  geo\collision\cute_c2\c2GJK(input_A input_typeA input_ax_ptr input_B input_typeB input_bx_ptr input_outA input_outB input_use_radius input_iterations input_cache)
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

  **Реализация в заголовке:** [cute_c2.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-901) · [Адаптер LMX: geo.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-950)

  Источник: [cute_c2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-342) · [Адаптер LMX: geo.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-950) · [cute_c2.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-358) · [Адаптер LMX: geo.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-950)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7ceb1872dc84d7b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L845)

  **Форма вызова [`c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L845):**

  ```lm2
  geo\collision\cute_c2\c2Intersect(input_a input_b input_da input_db)
  ```

  **Реализация в заголовке:** [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-519) · [Адаптер LMX: geo.lm2:834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-834)

  Источник: [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-519) · [Адаптер LMX: geo.lm2:834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-834)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b021649bf645ab0c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1443)

  Возвращает true, если интересуют два заданных object.

  **Форма вызова [`ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1443):**

  ```lm2
  geo\collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
  ```

  **Реализация C:** [ccd.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-91)

  Источник: [ccd.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-93) · [Адаптер LMX: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432) · [ccd.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-96) · [Адаптер LMX: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_6bc0a889cada71cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:96 (libccd: ccdGJKIntersect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-96) · [Адаптер LMX: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)

- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1476)

  Вычисляет проникновение obj2 в obj1. Возвращается глубина проникновения, направление и положение. Это значит, что если obj2 переводится на глубину расстояния в направлении dir, то object будут иметь соприкасающийся контакт, pos должна быть позицией в глобальных координатах, где должна иметь место сила.

  **Форма вызова [`ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1476):**

  ```lm2
  geo\collision\libccd\ccdGJKPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используется CCD+EPA алгоритм.

  Возвращает 0, если obj1 и obj2 пересекаются, а глубина, dir и pos заполняются, если заданы pointer, отличные от NULL.
  Если obj1 и obj2 не пересекаются, возвращается -1.
  Если memory allocation не удалось, возвращается -2.

  </details>

  **Реализация C:** [ccd.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-175)

  Источник: [ccd.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457) · [ccd.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-124) · [Адаптер LMX: geo.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_644b2984617de276).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:124 (libccd: ccdGJKPenetration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-124) · [Адаптер LMX: geo.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457)

- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1510)

  Эта function вычисляет вектор разделения двух object. Вектор разделения — это минимальный перевод obj2 для разделения obj1 и obj2 (без пересечения). Возвращает 0, если obj1 и obj2 пересекаются и sep заполнен вектором перевода. Если obj1 и obj2 не пересекаются, возвращается -1. Если memory allocation не удалось, возвращается -2.

  **Форма вызова [`ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1510):**

  ```lm2
  geo\collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
  ```

  <a id="worked-capi_0eed090aaae55860"></a>
  **Пример на LMX · `ccdGJKSeparate`**

  Для двух тел проверим, нужно ли сдвинуть второе, чтобы они перестали пересекаться.

  ```lm2
  int: status := geo\collision\libccd\ccdGJKSeparate(first second settings displacement)
  int: hasDisplacement := status = 0
  ```

  При нулевом коде в `displacement` записан вектор сдвига. Код −1 означает, что пересечения нет, а −2 сообщает о нехватке памяти.

  **Реализация C:** [ccd.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-97)

  Источник: [ccd.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-99) · [Адаптер LMX: geo.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1495) · [ccd.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1495)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_0eed090aaae55860).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:107 (libccd: ccdGJKSeparate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1495)

- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1452)

  Возвращает true, если два заданных object пересекаются — используется алгоритм MPR.

  **Форма вызова [`ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1452):**

  ```lm2
  geo\collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
  ```

  **Реализация C:** [mpr.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-99)

  Источник: [ccd.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-128) · [Адаптер LMX: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432) · [ccd.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ebb31df8d0febb52).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:131 (libccd: ccdMPRIntersect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)

<a id="example-capi_6bc0a889cada71cd"></a>
### Пример на LMX · `ccdGJKIntersect`

Два куба со стороной 2 имеют центры (0, 0, 0) и (3, 0, 0). Их грани параллельны координатным плоскостям. В `geometry` зададим функции, находящие крайнюю точку каждого куба в нужном направлении.

```lm2
IntersectingCubes:
    const: @: first
    const: @: second
    const: @geo\collision\libccd\ccd_t: geometry
    return: int
    run:
        return: geo\collision\libccd\ccdGJKIntersect(first second geometry)
```

Между кубами зазор 1 вдоль первой оси. Проверка пересечения вернёт 0.

[`ccdGJKIntersect`](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_6bc0a889cada71cd) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L72)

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

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L43)

  **Форма вызова [`c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L43):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoAABB(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1376) · [Адаптер LMX: geo.lm2:35](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-35)

  Источник: [cute_c2.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-289) · [Адаптер LMX: geo.lm2:35](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1f7619bffab42ace).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L441)

  **Форма вызова [`c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L441):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoAABBManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1784) · [Адаптер LMX: geo.lm2:432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-432)

  Источник: [cute_c2.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-314) · [Адаптер LMX: geo.lm2:432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-432)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f7c8f917aa244f58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L454)

  **Форма вызова [`c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L454):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoCapsule(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1429) · [Адаптер LMX: geo.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-446)

  Источник: [cute_c2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-290) · [Адаптер LMX: geo.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-446)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_caac0f126563c0df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L468)

  **Форма вызова [`c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L468):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1841) · [Адаптер LMX: geo.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-459)

  Источник: [cute_c2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-315) · [Адаптер LMX: geo.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-459)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2164ef3867deaa90).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L485)

  **Форма вызова [`c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L485):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1447) · [Адаптер LMX: geo.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-473)

  Источник: [cute_c2.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-473)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_e19f2804269d45a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L504)

  Формирует c2Poly и использует c2PolytoPolyManifold.

  **Форма вызова [`c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L504):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1932) · [Адаптер LMX: geo.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-490)

  Источник: [cute_c2.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1931) · [Адаптер LMX: geo.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-490) · [cute_c2.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-318) · [Адаптер LMX: geo.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-490)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_05fcbf54452de098).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L66)

  **Форма вызова [`c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L66):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoCapsule(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1435) · [Адаптер LMX: geo.lm2:58](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-58)

  Источник: [cute_c2.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-291) · [Адаптер LMX: geo.lm2:58](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_52b77997513b0e97).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L518)

  **Форма вызова [`c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L518):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1852) · [Адаптер LMX: geo.lm2:509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-509)

  Источник: [cute_c2.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-316) · [Адаптер LMX: geo.lm2:509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-509)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_576e713c2fcbef54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L535)

  **Форма вызова [`c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L535):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1453) · [Адаптер LMX: geo.lm2:523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-523)

  Источник: [cute_c2.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-294) · [Адаптер LMX: geo.lm2:523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-523)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1b96a912e50f5a2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L553)

  **Форма вызова [`c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L553):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2052) · [Адаптер LMX: geo.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-540)

  Источник: [cute_c2.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-319) · [Адаптер LMX: geo.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-540)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_e243a2dbb850e17d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L566)

  **Форма вызова [`c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L566):**

  ```lm2
  geo\collision\cute_c2\c2CircletoAABB(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1367) · [Адаптер LMX: geo.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-558)

  Источник: [cute_c2.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-287) · [Адаптер LMX: geo.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-558)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1894ad112fcaaf21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L580)

  **Форма вызова [`c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L580):**

  ```lm2
  geo\collision\cute_c2\c2CircletoAABBManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1708) · [Адаптер LMX: geo.lm2:571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-571)

  Источник: [cute_c2.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-312) · [Адаптер LMX: geo.lm2:571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be428887cfa981cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L594)

  См.: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html.

  **Форма вызова [`c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L594):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCapsule(input_A input_B)
  ```

  <a id="worked-capi_c819d89ca70b8a41"></a>
  **Пример на LMX · `c2CircletoCapsule`**

  Сверим ответ `c2CircletoCapsule` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := geo\collision\cute_c2\c2CircletoCapsule(A B)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [cute_c2.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1402) · [Адаптер LMX: geo.lm2:585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-585)

  Источник: [cute_c2.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1401) · [Адаптер LMX: geo.lm2:585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-585) · [cute_c2.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-288) · [Адаптер LMX: geo.lm2:585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-585)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c819d89ca70b8a41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L608)

  **Форма вызова [`c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L608):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1765) · [Адаптер LMX: geo.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-599)

  Источник: [cute_c2.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-313) · [Адаптер LMX: geo.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-599)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_9906dc148100cb9c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L90)

  boolean обнаружение столкновений, эти версии работают быстрее, чем версии коллектора, но дают только результат YES/нет результата.

  **Форма вызова [`c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L90):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCircle(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1358) · [Адаптер LMX: geo.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-81)

  Источник: [cute_c2.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-284) · [Адаптер LMX: geo.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-81) · [cute_c2.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-286) · [Адаптер LMX: geo.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c7c06695b6a0cf60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_circle_contact"></a>
  **Найти глубину пересечения двух кругов**

  Два круга радиуса 1 стоят на расстоянии 1,5. Проверим пересечение и получим контакт: нормаль указывает направление раздвижения, глубина — величину наложения.

  ```lm3
  include: "../bindings/geo.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsCircleContact:
      return: int
      run:
          geo\collision\cute_c2\c2Circle: a
          geo\collision\cute_c2\c2Circle: b
          geo\collision\cute_c2\c2Manifold: contact
          a\p\x := 0
          a\p\y := 0
          a\r := 1
          b\p\x := 1.5
          b\p\y := 0
          b\r := 1
          Standard\assert(geo\collision\cute_c2\c2CircletoCircle(a b))
          geo\collision\cute_c2\c2CircletoCircleManifold(a b @contact)
          Standard\assert(contact\count = 1 && contact\depths[0] > 0.49999 && contact\depths[0] < 0.50001)
          Standard\assert(contact\n\x > 0.99999 && contact\n\x < 1.00001 && contact\n\y = 0)
          b\p\x := 3
          Standard\assert(geo\collision\cute_c2\c2CircletoCircle(a b) = 0)
          Standard\puts("circle penetration = 0.5; moved circles are disjoint")
          return: 0
  ```

  Глубина равна 0,5. После переноса второго центра в точку (3, 0) круги больше не пересекаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.lm3&lang=ru&ref=main#line-1)

- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L625)

  создание многообразия. Эти function (обычно) медленнее, чем boolean версии, но вычисляют одну или две точки, представляющие плоскость контакта. Эта информация обычно необходима для разрешения и предотвращения столкновений фигур. Если конфликта не произошло, элемент счетчика структуры коллектора устанавливается на 0.

  **Форма вызова [`c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L625):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCircleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1691) · [Адаптер LMX: geo.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-613)

  Источник: [cute_c2.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-306) · [Адаптер LMX: geo.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-613) · [cute_c2.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-311) · [Адаптер LMX: geo.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-613)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_61ba49f01970b4b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L642)

  **Форма вызова [`c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L642):**

  ```lm2
  geo\collision\cute_c2\c2CircletoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1441) · [Адаптер LMX: geo.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-630)

  Источник: [cute_c2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-630)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7919335e68a0564b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L660)

  **Форма вызова [`c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L660):**

  ```lm2
  geo\collision\cute_c2\c2CircletoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1879) · [Адаптер LMX: geo.lm2:647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-647)

  Источник: [cute_c2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-317) · [Адаптер LMX: geo.lm2:647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-647)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4448a7849196aca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1073)

  Вычисляет двумерную выпуклую оболочку. Ничего не будет делать, если подано менее двух вертов. Если указано более C2_MAX_POLYGON_VERTS, дополнительные параметры игнорируются.

  **Форма вызова [`c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1073):**

  ```lm2
  geo\collision\cute_c2\c2Hull(input_verts input_count)
  ```

  **Реализация в заголовке:** [cute_c2.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1195) · [Адаптер LMX: geo.lm2:1064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1064)

  Источник: [cute_c2.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-415) · [Адаптер LMX: geo.lm2:1064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1064) · [cute_c2.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-417) · [Адаптер LMX: geo.lm2:1064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1064)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3e522ed6e3d77237).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1170)

  запускает c2Hull и c2Norms, предполагает, что для p->verts и p->count установлены действительные значения

  **Форма вызова [`c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1170):**

  ```lm2
  geo\collision\cute_c2\c2MakePoly(input_p)
  ```

  **Реализация в заголовке:** [cute_c2.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1261) · [Адаптер LMX: geo.lm2:1165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1165)

  Источник: [cute_c2.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-420) · [Адаптер LMX: geo.lm2:1165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1165) · [cute_c2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-421) · [Адаптер LMX: geo.lm2:1165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1165)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_0905d734027bce8c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1117)

  **Форма вызова [`c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1117):**

  ```lm2
  geo\collision\cute_c2\c2PolytoPoly(input_A input_ax input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1459) · [Адаптер LMX: geo.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1102)

  Источник: [cute_c2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-295) · [Адаптер LMX: geo.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1102)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a3a0c33938ca43e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1142)

  Полный обзор алгоритма см. в лекции Дирка Грегориуса 2013 GDC  по теореме о разделяющей оси. Краткое описание: Испытание A на гранях B, испытание B на гранях A. Определить опорную и инцидентную формы (обозначенные r и i соответственно). Определить опорную грань как ось минимального проникновения. Найти падающую грань, которая наиболее антинормальна. Обрезать инцидентную грань по боковым плоскостям эталонной грани. Сохранять все точки позади эталонной грани.

  **Форма вызова [`c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1142):**

  ```lm2
  geo\collision\cute_c2\c2PolytoPolyManifold(input_A input_ax input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2195) · [Адаптер LMX: geo.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1122)

  Источник: [cute_c2.h:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2187) · [Адаптер LMX: geo.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1122) · [cute_c2.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-320) · [Адаптер LMX: geo.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1122)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a31968e15b3df06d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L674)

  **Форма вызова [`c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L674):**

  ```lm2
  geo\collision\cute_c2\c2RaytoAABB(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1502) · [Адаптер LMX: geo.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-665)

  Источник: [cute_c2.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-302) · [Адаптер LMX: geo.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-665)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_47d8caef8e09a0e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L688)

  **Форма вызова [`c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L688):**

  ```lm2
  geo\collision\cute_c2\c2RaytoCapsule(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1581) · [Адаптер LMX: geo.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-679)

  Источник: [cute_c2.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-679)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_22e87aaee1258a76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L704)

  Вывод операций с лучами помещается в структуру c2Raycast, которая представляет местоположение попадания луча. параметр out не содержит значимой информации, если эти функции возвращают 0

  **Форма вызова [`c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L704):**

  ```lm2
  geo\collision\cute_c2\c2RaytoCircle(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1465) · [Адаптер LMX: geo.lm2:693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-693)

  Источник: [cute_c2.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-297) · [Адаптер LMX: geo.lm2:693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-693) · [cute_c2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-301) · [Адаптер LMX: geo.lm2:693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-693)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_6e06e5206151a291).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L741)

  **Форма вызова [`c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L741):**

  ```lm2
  geo\collision\cute_c2\c2RaytoPoly(input_A input_B input_bx_ptr input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1654) · [Адаптер LMX: geo.lm2:728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-728)

  Источник: [cute_c2.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-304) · [Адаптер LMX: geo.lm2:728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-728)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_734348796b887bfd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_c7c06695b6a0cf60"></a>
### Пример на LMX · `c2CircletoCircle`

Два круга радиуса 1 имеют центры (0, 0) и (1, 0). Проверим, пересекаются ли они.

```lm2
OverlappingDiscs:
    geo\collision\cute_c2\c2Circle: first
    geo\collision\cute_c2\c2Circle: second
    return: int
    run:
        return: geo\collision\cute_c2\c2CircletoCircle(first second)
```

Расстояние между центрами равно 1, сумма радиусов равна 2. Результат 1 подтверждает пересечение.

[`c2CircletoCircle`](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c7c06695b6a0cf60) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L50) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L64)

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

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L372)

  **Форма вызова [`c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L372):**

  ```lm2
  geo\collision\cute_c2\c2Dot(input_a input_b)
  ```

  <a id="worked-capi_88ea02d6ebf2df28"></a>
  **Пример на LMX · `c2Dot`**

  Измерим отклонение результата `c2Dot` от опорного значения `reference`.

  ```lm2
  float: observed := geo\collision\cute_c2\c2Dot(a b)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-464) · [Адаптер LMX: geo.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-359)

  Источник: [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-464) · [Адаптер LMX: geo.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-359)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_88ea02d6ebf2df28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1557)

  **Форма вызова [`ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1557):**

  ```lm2
  geo\collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
  ```

  **Реализация в заголовке:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-116) · [Адаптер LMX: geo.lm2:1547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1547)

  Источник: [quat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-44) · [Адаптер LMX: geo.lm2:1547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1547)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_93240ac296a61c3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:44 (libccd: ccdQuatSetAngleAxis)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-44) · [Адаптер LMX: geo.lm2:1547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1547)

- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1695)

  Перекрестное произведение: d = a x b.

  **Форма вызова [`ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1695):**

  ```lm2
  geo\collision\libccd\ccdVec3Cross(input_d input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-329) · [Адаптер LMX: geo.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1683)

  Источник: [vec3.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-177) · [Адаптер LMX: geo.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1683) · [vec3.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-180) · [Адаптер LMX: geo.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1683)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c4ca968e6236c1df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:180 (libccd: ccdVec3Cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-180) · [Адаптер LMX: geo.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1683)

- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1816)

  Скалярное произведение двух векторов.

  **Форма вызова [`ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1816):**

  ```lm2
  geo\collision\libccd\ccdVec3Dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-319) · [Адаптер LMX: geo.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

  Источник: [vec3.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-172) · [Адаптер LMX: geo.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797) · [vec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-175) · [Адаптер LMX: geo.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_9ba547e077fffd17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:175 (libccd: ccdVec3Dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-175) · [Адаптер LMX: geo.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1747)

  Возвращает расстояние^2 от точки P до сегмента ab. Если свидетель не NULL, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

  **Форма вызова [`ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1747):**

  ```lm2
  geo\collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
  ```

  **Реализация C:** [vec3.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-130)

  Источник: [vec3.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-183) · [Адаптер LMX: geo.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734) · [vec3.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-188) · [Адаптер LMX: geo.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_3a8687f038a297c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:188 (libccd: ccdVec3PointSegmentDist2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-188) · [Адаптер LMX: geo.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734)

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
          geo\collision\libccd\ccd_vec3_t: a
          geo\collision\libccd\ccd_vec3_t: b
          geo\collision\libccd\ccd_vec3_t: point
          geo\collision\libccd\ccd_vec3_t: nearest
          geo\collision\ccdVec3Set(@a 0 0 0)
          geo\collision\ccdVec3Set(@b 4 0 0)
          geo\collision\ccdVec3Set(@point 2 3 0)
          double: squared := geo\collision\ccdVec3PointSegmentDist2(@point @a @b @nearest)
          Standard\assert(math\fabs(squared - 9) < 1e-12)
          Standard\assert(math\fabs(geo\collision\ccdVec3X(@nearest) - 2) < 1e-12)
          Standard\assert(geo\collision\ccdVec3Y(@nearest) = 0 && geo\collision\ccdVec3Z(@nearest) = 0)
          Standard\puts("nearest point = (2, 0, 0); squared clearance = 9")
          return: 0
  ```

  Ближайшая точка равна (2,0,0), квадрат расстояния — 9, то есть зазор равен 3. Проверяем геометрический результат без вычисления лишнего квадратного корня.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.lm3&lang=ru&ref=main#line-1)

- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1729)

  Возвращает расстояние^2 точки P от треугольника, образованного тройкой a, b, c. Если указан вектор-свидетель, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

  **Форма вызова [`ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1729):**

  ```lm2
  geo\collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
  ```

  **Реализация C:** [vec3.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-137)

  Источник: [vec3.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-193) · [Адаптер LMX: geo.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1714) · [vec3.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-198) · [Адаптер LMX: geo.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1714)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ebb5b32ca7e38679).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:198 (libccd: ccdVec3PointTriDist2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-198) · [Адаптер LMX: geo.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1714)

<a id="purpose-support"></a>
## Контексты и настройки вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Векторы, преобразования или кватернионы вспомогательной арифметики. В `ccdVec3*` изменяемый первый аргумент получает результат. |
| `dest`, `src`, `out` | Явные назначение/источник копирования и место результата. |
| `x`, `y`, `z`, `radians` | Координаты компонентов и угол поворота в радианах. |
| `s`, `k`, `val`, `lo`, `hi` | Скалярный множитель, значение заполнения либо границы ограничения. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L263)

  **Форма вызова [`c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L263):**

  ```lm2
  geo\collision\cute_c2\c2Absv(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-474) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  Источник: [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-474) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b9a7de0b6dac141a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L331)

  **Форма вызова [`c2Add`](../../docs/core_catalog/bindings/geo.lm2#L331):**

  ```lm2
  geo\collision\cute_c2\c2Add(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-462) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  Источник: [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-462) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ca799efe0a30c69f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1084)

  **Форма вызова [`c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1084):**

  ```lm2
  geo\collision\cute_c2\c2BBVerts(input_out input_bb)
  ```

  **Реализация в заголовке:** [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-521) · [Адаптер LMX: geo.lm2:1078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1078)

  Источник: [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-521) · [Адаптер LMX: geo.lm2:1078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1078)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1b7869f7eba89ded).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L268)

  **Форма вызова [`c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L268):**

  ```lm2
  geo\collision\cute_c2\c2CCW90(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-469) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  Источник: [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-469) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be2125befcecddff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L301)

  **Форма вызова [`c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L301):**

  ```lm2
  geo\collision\cute_c2\c2Clampv(input_a input_lo input_hi)
  ```

  **Реализация в заголовке:** [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-473) · [Адаптер LMX: geo.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-292)

  Источник: [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-473) · [Адаптер LMX: geo.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-292)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_bbeb0aef16e7b22b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L366)

  **Форма вызова [`c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L366):**

  ```lm2
  geo\collision\cute_c2\c2Det2(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-470) · [Адаптер LMX: geo.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-359)

  Источник: [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-470) · [Адаптер LMX: geo.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-359)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7ac7997858a16472).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L764)

  **Форма вызова [`c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L764):**

  ```lm2
  geo\collision\cute_c2\c2Dist(input_h input_p)
  ```

  **Реализация в заголовке:** [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-515) · [Адаптер LMX: geo.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-757)

  Источник: [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-515) · [Адаптер LMX: geo.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_12ddcb4e56d43fc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L857)

  **Форма вызова [`c2Div`](../../docs/core_catalog/bindings/geo.lm2#L857):**

  ```lm2
  geo\collision\cute_c2\c2Div(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-467) · [Адаптер LMX: geo.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-850)

  Источник: [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-467) · [Адаптер LMX: geo.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-850)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c81faf46273d02a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L310)

  **Форма вызова [`c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L310):**

  ```lm2
  geo\collision\cute_c2\c2Hmax(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-476) · [Адаптер LMX: geo.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-305)

  Источник: [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-476) · [Адаптер LMX: geo.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b2f7e81014b74b83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L315)

  **Форма вызова [`c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L315):**

  ```lm2
  geo\collision\cute_c2\c2Hmin(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-475) · [Адаптер LMX: geo.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-305)

  Источник: [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-475) · [Адаптер LMX: geo.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c6cde31c783ab631).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L320)

  **Форма вызова [`c2Len`](../../docs/core_catalog/bindings/geo.lm2#L320):**

  ```lm2
  geo\collision\cute_c2\c2Len(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-477) · [Адаптер LMX: geo.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-305)

  Источник: [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-477) · [Адаптер LMX: geo.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_5ba1c9535dcd7c18).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L829)

  **Форма вызова [`c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L829):**

  ```lm2
  geo\collision\cute_c2\c2Lerp(input_a input_b input_t)
  ```

  **Реализация в заголовке:** [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-481) · [Адаптер LMX: geo.lm2:820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-820)

  Источник: [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-481) · [Адаптер LMX: geo.lm2:820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-820)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_49359d19b3e9c8d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L337)

  **Форма вызова [`c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L337):**

  ```lm2
  geo\collision\cute_c2\c2Maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-472) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  Источник: [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-472) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_870fb96f32e3cd08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L343)

  **Форма вызова [`c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L343):**

  ```lm2
  geo\collision\cute_c2\c2Minv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-471) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  Источник: [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-471) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cdc81af6b117d57a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L193)

  **Форма вызова [`c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L193):**

  ```lm2
  geo\collision\cute_c2\c2Mulmm(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-502) · [Адаптер LMX: geo.lm2:186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-186)

  Источник: [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-502) · [Адаптер LMX: geo.lm2:186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-186)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b0e6e39224bd9ad0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L199)

  **Форма вызова [`c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L199):**

  ```lm2
  geo\collision\cute_c2\c2MulmmT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-186)

  Источник: [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-186)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_17a42b77ed2e75aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L776)

  **Форма вызова [`c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L776):**

  ```lm2
  geo\collision\cute_c2\c2Mulmv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-500) · [Адаптер LMX: geo.lm2:769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-769)

  Источник: [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-500) · [Адаптер LMX: geo.lm2:769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-769)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_306c0ae98c8c896a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L782)

  **Форма вызова [`c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L782):**

  ```lm2
  geo\collision\cute_c2\c2MulmvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-501) · [Адаптер LMX: geo.lm2:769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-769)

  Источник: [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-501) · [Адаптер LMX: geo.lm2:769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-769)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cc3917f65799ab84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L222)

  **Форма вызова [`c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L222):**

  ```lm2
  geo\collision\cute_c2\c2Mulrr(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-214)

  Источник: [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3bea752901c588eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L229)

  **Форма вызова [`c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L229):**

  ```lm2
  geo\collision\cute_c2\c2MulrrT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-498) · [Адаптер LMX: geo.lm2:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-214)

  Источник: [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-498) · [Адаптер LMX: geo.lm2:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_641d7d6099c28a85).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L795)

  **Форма вызова [`c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L795):**

  ```lm2
  geo\collision\cute_c2\c2Mulrv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-495) · [Адаптер LMX: geo.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-787)

  Источник: [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-495) · [Адаптер LMX: geo.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-787)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_316a29dcf84e3ee7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L802)

  **Форма вызова [`c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L802):**

  ```lm2
  geo\collision\cute_c2\c2MulrvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-787)

  Источник: [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-787)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3eaeb4232e4f10c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L863)

  **Форма вызова [`c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L863):**

  ```lm2
  geo\collision\cute_c2\c2Mulvs(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-465) · [Адаптер LMX: geo.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-850)

  Источник: [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-465) · [Адаптер LMX: geo.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-850)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_131a5aea0bf81ac8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L349)

  **Форма вызова [`c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L349):**

  ```lm2
  geo\collision\cute_c2\c2Mulvv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-466) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  Источник: [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-466) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_0ea98f9859ae4f14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L887)

  **Форма вызова [`c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L887):**

  ```lm2
  geo\collision\cute_c2\c2Mulxh(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-517) · [Адаптер LMX: geo.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-879)

  Источник: [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-517) · [Адаптер LMX: geo.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-879)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f865084132de49d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L894)

  **Форма вызова [`c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L894):**

  ```lm2
  geo\collision\cute_c2\c2MulxhT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-518) · [Адаптер LMX: geo.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-879)

  Источник: [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-518) · [Адаптер LMX: geo.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-879)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_26270bc9116224df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L907)

  **Форма вызова [`c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L907):**

  ```lm2
  geo\collision\cute_c2\c2Mulxv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-507) · [Адаптер LMX: geo.lm2:899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-899)

  Источник: [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-507) · [Адаптер LMX: geo.lm2:899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-899)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be6ea5534d175035).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L914)

  **Форма вызова [`c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L914):**

  ```lm2
  geo\collision\cute_c2\c2MulxvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-899)

  Источник: [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-899)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cd7217af35070468).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L395)

  **Форма вызова [`c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L395):**

  ```lm2
  geo\collision\cute_c2\c2Mulxx(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-509) · [Адаптер LMX: geo.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-387)

  Источник: [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-509) · [Адаптер LMX: geo.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f3fdfcd919f841f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L402)

  **Форма вызова [`c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L402):**

  ```lm2
  geo\collision\cute_c2\c2MulxxT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-510) · [Адаптер LMX: geo.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-387)

  Источник: [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-510) · [Адаптер LMX: geo.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_5b04858576c94dd6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L273)

  **Форма вызова [`c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L273):**

  ```lm2
  geo\collision\cute_c2\c2Neg(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-480) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  Источник: [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-480) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_d3e4b43f5bf1ba24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L278)

  **Форма вызова [`c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L278):**

  ```lm2
  geo\collision\cute_c2\c2Norm(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-478) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  Источник: [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-478) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1179e64d6de84967).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1097)

  **Форма вызова [`c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1097):**

  ```lm2
  geo\collision\cute_c2\c2Norms(input_verts input_norms input_count)
  ```

  **Реализация в заголовке:** [cute_c2.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1250) · [Адаптер LMX: geo.lm2:1089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1089)

  Источник: [cute_c2.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-418) · [Адаптер LMX: geo.lm2:1089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1089)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3cca7066ae2f56b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L171)

  полупространственные операции

  **Форма вызова [`c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L171):**

  ```lm2
  geo\collision\cute_c2\c2Origin(input_h)
  ```

  **Реализация в заголовке:** [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-165)

  Источник: [cute_c2.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-513) · [Адаптер LMX: geo.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-165) · [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1d00b18f9f17d0a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L816)

  **Форма вызова [`c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L816):**

  ```lm2
  geo\collision\cute_c2\c2Parallel(input_a input_b input_kTol)
  ```

  **Реализация в заголовке:** [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-482) · [Адаптер LMX: geo.lm2:807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-807)

  Источник: [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-482) · [Адаптер LMX: geo.lm2:807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-807)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a050842712e1f701).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L413)

  ротация

  **Форма вызова [`c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L413):**

  ```lm2
  geo\collision\cute_c2\c2Rot(input_radians)
  ```

  **Реализация в заголовке:** [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-407)

  Источник: [cute_c2.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-490) · [Адаптер LMX: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-407) · [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c8d948d0d4b2b826).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1151)

  **Форма вызова [`c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1151):**

  ```lm2
  geo\collision\cute_c2\c2RotIdentity()
  ```

  **Реализация в заголовке:** [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-492) · [Адаптер LMX: geo.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1146)

  Источник: [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-492) · [Адаптер LMX: geo.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1146)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_63e02f002374c80d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L238)

  **Форма вызова [`c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L238):**

  ```lm2
  geo\collision\cute_c2\c2RotX(input_r)
  ```

  **Реализация в заголовке:** [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-233)

  Источник: [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_d7e47d1318d6199b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L243)

  **Форма вызова [`c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L243):**

  ```lm2
  geo\collision\cute_c2\c2RotY(input_r)
  ```

  **Реализация в заголовке:** [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-494) · [Адаптер LMX: geo.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-233)

  Источник: [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-494) · [Адаптер LMX: geo.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ffd0c710f631085c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L283)

  **Форма вызова [`c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L283):**

  ```lm2
  geo\collision\cute_c2\c2SafeNorm(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-479) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  Источник: [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-479) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_521b2a5c55901219).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1045)

  **Форма вызова [`c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1045):**

  ```lm2
  geo\collision\cute_c2\c2SinCos(input_radians input_s input_c)
  ```

  **Реализация в заголовке:** [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-447) · [Адаптер LMX: geo.lm2:1037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1037)

  Источник: [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-447) · [Адаптер LMX: geo.lm2:1037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1037)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_208a01a5937e2dae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L288)

  **Форма вызова [`c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L288):**

  ```lm2
  geo\collision\cute_c2\c2Skew(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-468) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  Источник: [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-468) · [Адаптер LMX: geo.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-258)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ca6aa26a754ed7ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L355)

  **Форма вызова [`c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L355):**

  ```lm2
  geo\collision\cute_c2\c2Sub(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-463) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  Источник: [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-463) · [Адаптер LMX: geo.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2b4562bc06015fea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L945)

  Это расширенная function, предназначенная для людей, которые знают, что делают.

  **Форма вызова [`c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L945):**

  ```lm2
  geo\collision\cute_c2\c2TOI(input_A input_typeA input_ax_ptr input_vA input_B input_typeB input_bx_ptr input_vB input_use_radius)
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

  **Реализация в заголовке:** [cute_c2.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1088) · [Адаптер LMX: geo.lm2:919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-919)

  Источник: [cute_c2.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-370) · [Адаптер LMX: geo.lm2:919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-919) · [cute_c2.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-399) · [Адаптер LMX: geo.lm2:919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-919)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4702357cd5335eb2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L427)

  Остальные function в части, содержащей только заголовок, предназначены для внутреннего использования и используют личные соглашения об именах автора. Рекомендуется использовать собственную математическую библиотеку вместо встроенной в cute_c2, но для тех, кому интересно или интересно попробовать ее, вот подробности:

  **Форма вызова [`c2V`](../../docs/core_catalog/bindings/geo.lm2#L427):**

  ```lm2
  geo\collision\cute_c2\c2V(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function Mul используются для выполнения умножения. x означает преобразование, v означает вектор, s означает скаляр, r означает вращение, h означает полупространство, а T означает транспонирование. Например, c2MulxvT означает «умножить преобразование на вектор и транспонировать преобразование».

  векторные операции

  </details>

  **Реализация в заголовке:** [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-461) · [Адаптер LMX: geo.lm2:417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-417)

  Источник: [cute_c2.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-450) · [Адаптер LMX: geo.lm2:417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-417) · [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-461) · [Адаптер LMX: geo.lm2:417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c53f564f8928f7a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1160)

  трансформировать операции

  **Форма вызова [`c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1160):**

  ```lm2
  geo\collision\cute_c2\c2xIdentity()
  ```

  **Реализация в заголовке:** [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-506) · [Адаптер LMX: geo.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1154)

  Источник: [cute_c2.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-505) · [Адаптер LMX: geo.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1154) · [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-506) · [Адаптер LMX: geo.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1154)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_114e3c20083ecd0c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1375)

  Возвращает true, если a и b равны. *

  **Форма вызова [`ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1375):**

  ```lm2
  geo\collision\libccd\ccdEq(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-221) · [Адаптер LMX: geo.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1367)

  Источник: [vec3.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-109) · [Адаптер LMX: geo.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1367) · [vec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1367)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_18caf5ebfbf9e9b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:110 (libccd: ccdEq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1367)

- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1427)

  Первое направление по умолчанию.

  **Форма вызова [`ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1427):**

  ```lm2
  geo\collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
  ```

  **Реализация C:** [ccd.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-86)

  Источник: [ccd.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-72) · [Адаптер LMX: geo.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1416) · [ccd.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1416)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_918d28002d0c9ea3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:75 (libccd: ccdFirstDirDefault)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1416)

- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1385)

  Возвращает true, если val равно нулю. *

  **Форма вызова [`ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1385):**

  ```lm2
  geo\collision\libccd\ccdIsZero(input_val)
  ```

  **Реализация в заголовке:** [vec3.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-216) · [Адаптер LMX: geo.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

  Источник: [vec3.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379) · [vec3.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-108) · [Адаптер LMX: geo.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ffea12cdf4f1104c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:108 (libccd: ccdIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-108) · [Адаптер LMX: geo.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1490)

  Вычисляет проникновение obj2 в obj1. Возвращаются глубина проникновения, направление и положение, т. е. если obj2 перемещается по вычисленной глубине в результирующем направлении, obj1 и obj2 будут иметь соприкасающийся контакт. Позиция — это точка в глобальных координатах, где должна иметь место сила.

  **Форма вызова [`ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1490):**

  ```lm2
  geo\collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используется алгоритм уточнения портала Минковского (MPR, он же XenoCollide, см. Game Programming Gem 7).

  Возвращает 0, если obj1 и obj2 пересекаются, в противном случае возвращается -1.

  </details>

  **Реализация C:** [mpr.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-117)

  Источник: [ccd.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-134) · [Адаптер LMX: geo.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457) · [ccd.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_4c3090e68d08eb34).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:146 (libccd: ccdMPRPenetration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457)

- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1580)

  **Форма вызова [`ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1580):**

  ```lm2
  geo\collision\libccd\ccdQuatCopy(input_dest input_src)
  ```

  **Реализация в заголовке:** [quat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-100) · [Адаптер LMX: geo.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1573)

  Источник: [quat.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-40) · [Адаптер LMX: geo.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_2c9f763769c345de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:40 (libccd: ccdQuatCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-40) · [Адаптер LMX: geo.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1573)

- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1759)

  Инвертирует кватернион. В случае успеха возвращает 0.

  **Форма вызова [`ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1759):**

  ```lm2
  geo\collision\libccd\ccdQuatInvert(input_q)
  ```

  **Реализация в заголовке:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-179) · [Адаптер LMX: geo.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

  Источник: [quat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-60) · [Адаптер LMX: geo.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752) · [quat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-64) · [Адаптер LMX: geo.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_7b9683dbd9ca0f47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:64 (libccd: ccdQuatInvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-64) · [Адаптер LMX: geo.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1569)

  **Форма вызова [`ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1569):**

  ```lm2
  geo\collision\libccd\ccdQuatInvert2(input_dest input_src)
  ```

  **Реализация в заголовке:** [quat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-194) · [Адаптер LMX: geo.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1562)

  Источник: [quat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-65) · [Адаптер LMX: geo.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1562)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_054c48d1ee8a64c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:65 (libccd: ccdQuatInvert2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-65) · [Адаптер LMX: geo.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1562)

- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1786)

  **Форма вызова [`ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1786):**

  ```lm2
  geo\collision\libccd\ccdQuatLen(input_q)
  ```

  **Реализация в заголовке:** [quat.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-87) · [Адаптер LMX: geo.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

  Источник: [quat.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-37) · [Адаптер LMX: geo.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c79d0e55fd6915da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:37 (libccd: ccdQuatLen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-37) · [Адаптер LMX: geo.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1792)

  * INLINES ***

  **Форма вызова [`ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1792):**

  ```lm2
  geo\collision\libccd\ccdQuatLen2(input_q)
  ```

  <a id="worked-capi_e203008ee5d99d0c"></a>
  **Пример на LMX · `ccdQuatLen2`**

  Соберём входные данные для `ccdQuatLen2` в одном описании метода.

  ```lm2
  ReadCcdQuatLen2:
      const: @geo\collision\libccd\ccd_quat_t: q
      return: geo\collision\libccd\ccd_inline_ccd_real_t
      run:
          return: geo\collision\libccd\ccdQuatLen2(q)
  ```

  При вызове `run` получим значение типа `ccd_inline_ccd_real_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

  Источник: [quat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-74) · [Адаптер LMX: geo.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781) · [quat.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-36) · [Адаптер LMX: geo.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_e203008ee5d99d0c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:36 (libccd: ccdQuatLen2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-36) · [Адаптер LMX: geo.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1593)

  q = q * q2

  **Форма вызова [`ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1593):**

  ```lm2
  geo\collision\libccd\ccdQuatMul(input_q input_q2)
  ```

  **Реализация в заголовке:** [quat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-151) · [Адаптер LMX: geo.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1584)

  Источник: [quat.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-49) · [Адаптер LMX: geo.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1584) · [quat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-52) · [Адаптер LMX: geo.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1584)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_f253d37051c5c50e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:52 (libccd: ccdQuatMul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-52) · [Адаптер LMX: geo.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1584)

- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1609)

  д = а * б

  **Форма вызова [`ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1609):**

  ```lm2
  geo\collision\libccd\ccdQuatMul2(input_q input_a input_b)
  ```

  **Реализация в заголовке:** [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-158) · [Адаптер LMX: geo.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)

  Источник: [quat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-54) · [Адаптер LMX: geo.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598) · [quat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-57) · [Адаптер LMX: geo.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_42616380d128f77b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:57 (libccd: ccdQuatMul2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-57) · [Адаптер LMX: geo.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)

- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1765)

  **Форма вызова [`ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1765):**

  ```lm2
  geo\collision\libccd\ccdQuatNormalize(input_q)
  ```

  **Реализация в заголовке:** [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

  Источник: [quat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-42) · [Адаптер LMX: geo.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_042eaebb961b52b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:42 (libccd: ccdQuatNormalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-42) · [Адаптер LMX: geo.lm2:1752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1651)

  Поворот вектора v на кватернион q.

  **Форма вызова [`ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1651):**

  ```lm2
  geo\collision\libccd\ccdQuatRotVec(input_v input_q)
  ```

  **Реализация в заголовке:** [quat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-200) · [Адаптер LMX: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

  Источник: [quat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-68) · [Адаптер LMX: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643) · [quat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-71) · [Адаптер LMX: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_8bc38776e0e76ce2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:71 (libccd: ccdQuatRotVec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-71) · [Адаптер LMX: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1523)

  **Форма вызова [`ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1523):**

  ```lm2
  geo\collision\libccd\ccdQuatScale(input_q input_k)
  ```

  **Реализация в заголовке:** [quat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1515)

  Источник: [quat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-47) · [Адаптер LMX: geo.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1515)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ff68009124284565).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:47 (libccd: ccdQuatScale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-47) · [Адаптер LMX: geo.lm2:1515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1515)

- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1542)

  **Форма вызова [`ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1542):**

  ```lm2
  geo\collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
  ```

  **Реализация в заголовке:** [quat.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-92) · [Адаптер LMX: geo.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1528)

  Источник: [quat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-39) · [Адаптер LMX: geo.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1528)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_41007660bc3a0e29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:39 (libccd: ccdQuatSet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-39) · [Адаптер LMX: geo.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1528)

- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1391)

  Возвращает знак значения.

  **Форма вызова [`ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1391):**

  ```lm2
  geo\collision\libccd\ccdSign(input_val)
  ```

  **Реализация в заголовке:** [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-206) · [Адаптер LMX: geo.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

  Источник: [vec3.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-105) · [Адаптер LMX: geo.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379) · [vec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_2c82d3cdedfa1202).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:106 (libccd: ccdSign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1664)

  Добавляет координаты вектора w к вектору v. v = v + w

  **Форма вызова [`ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1664):**

  ```lm2
  geo\collision\libccd\ccdVec3Add(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-299) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

  Источник: [vec3.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-151) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656) · [vec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_65a3968744a01d79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:154 (libccd: ccdVec3Add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1671)

  v = ш

  **Форма вызова [`ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1671):**

  ```lm2
  geo\collision\libccd\ccdVec3Copy(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-281) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

  Источник: [vec3.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-141) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656) · [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_61e04c44a0b49cee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:144 (libccd: ccdVec3Copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1807)

  Возвращает расстояние между a и b.

  **Форма вызова [`ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1807):**

  ```lm2
  geo\collision\libccd\ccdVec3Dist2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-267) · [Адаптер LMX: geo.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

  Источник: [vec3.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-133) · [Адаптер LMX: geo.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797) · [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-136) · [Адаптер LMX: geo.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_327f50326bad13d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:136 (libccd: ccdVec3Dist2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-136) · [Адаптер LMX: geo.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1830)

  Возвращает true, если a и b равны.

  **Форма вызова [`ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1830):**

  ```lm2
  geo\collision\libccd\ccdVec3Eq(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-255) · [Адаптер LMX: geo.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1820)

  Источник: [vec3.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-123) · [Адаптер LMX: geo.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1820) · [vec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-126) · [Адаптер LMX: geo.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1820)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_9fc95c637d97b8f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:126 (libccd: ccdVec3Eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-126) · [Адаптер LMX: geo.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1820)

- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1840)

  Возвращает квадрат длины вектора.

  **Форма вызова [`ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1840):**

  ```lm2
  geo\collision\libccd\ccdVec3Len2(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-262) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  Источник: [vec3.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-128) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834) · [vec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_5109b193bd6148bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:131 (libccd: ccdVec3Len2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1776)

  Нормализует заданный вектор к единичной длине.

  **Форма вызова [`ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1776):**

  ```lm2
  geo\collision\libccd\ccdVec3Normalize(input_d)
  ```

  **Реализация в заголовке:** [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-313) · [Адаптер LMX: geo.lm2:1770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1770)

  Источник: [vec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-166) · [Адаптер LMX: geo.lm2:1770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1770) · [vec3.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-169) · [Адаптер LMX: geo.lm2:1770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1770)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_37658ec0b8f4e19a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:169 (libccd: ccdVec3Normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-169) · [Адаптер LMX: geo.lm2:1770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1770)

- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1622)

  д = д*к;

  **Форма вызова [`ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1622):**

  ```lm2
  geo\collision\libccd\ccdVec3Scale(input_d input_k)
  ```

  **Реализация в заголовке:** [vec3.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-306) · [Адаптер LMX: geo.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1614)

  Источник: [vec3.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-161) · [Адаптер LMX: geo.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1614) · [vec3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-164) · [Адаптер LMX: geo.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1614)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_01c6a315019a2b31).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:164 (libccd: ccdVec3Scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-164) · [Адаптер LMX: geo.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1614)

- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1638)

  **Форма вызова [`ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1638):**

  ```lm2
  geo\collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
  ```

  **Реализация в заголовке:** [vec3.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-274) · [Адаптер LMX: geo.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1627)

  Источник: [vec3.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-139) · [Адаптер LMX: geo.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1627)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_114136701cd97310).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:139 (libccd: ccdVec3Set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-139) · [Адаптер LMX: geo.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1627)

- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1678)

  Вычитает координаты вектора w из вектора v. v = v - w

  **Форма вызова [`ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1678):**

  ```lm2
  geo\collision\libccd\ccdVec3Sub(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-286) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

  Источник: [vec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656) · [vec3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-149) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_4bbf79f8cdcee0c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:149 (libccd: ccdVec3Sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-149) · [Адаптер LMX: geo.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1709)

  д = v - ш

  **Форма вызова [`ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1709):**

  ```lm2
  geo\collision\libccd\ccdVec3Sub2(input_d input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1699)

  Источник: [vec3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-156) · [Адаптер LMX: geo.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1699) · [vec3.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-159) · [Адаптер LMX: geo.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_f885b45c72994398).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:159 (libccd: ccdVec3Sub2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-159) · [Адаптер LMX: geo.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1699)

- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1845)

  **Форма вызова [`ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1845):**

  ```lm2
  geo\collision\libccd\ccdVec3X(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-240) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  Источник: [vec3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-119) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_d58b5c578838b73b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:119 (libccd: ccdVec3X)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-119) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1850)

  **Форма вызова [`ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1850):**

  ```lm2
  geo\collision\libccd\ccdVec3Y(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-245) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  Источник: [vec3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-120) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_a95d6466c4e2de16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:120 (libccd: ccdVec3Y)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-120) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1855)

  **Форма вызова [`ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1855):**

  ```lm2
  geo\collision\libccd\ccdVec3Z(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-250) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  Источник: [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-121) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c6ff774bbae17ca2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:121 (libccd: ccdVec3Z)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-121) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

[Все группы операторов](../operators.ru.md)
