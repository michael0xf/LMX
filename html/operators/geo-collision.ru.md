# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo\collision`.

Для проверки столкновения задайте геометрию и преобразование каждого объекта. Двумерные примитивы можно проверять непосредственно; GJK и MPR используют методы приложения, возвращающие опорную точку выпуклого тела в заданном направлении.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_c2 | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L12) | Двумерные проверки столкновений, контактные данные и расстояния между простыми выпуклыми фигурами. |
| libccd | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L1334) | Обнаружение столкновений выпуклых фигур через опорные функции приложения и алгоритмы GJK или MPR. |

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

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1069)

  Надувание формы.

  **Форма вызова [`c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1069):**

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

  **Реализация в заголовке:** [cute_c2.h:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1326) · [Адаптер LMX: geo.lm2:1060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1060)

  Источник: [cute_c2.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-401) · [Адаптер LMX: geo.lm2:1060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1060) · [cute_c2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-413) · [Адаптер LMX: geo.lm2:1060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1060)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_eadfeede3e68a243).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L769)

  **Форма вызова [`c2Project`](../../docs/core_catalog/bindings/geo.lm2#L769):**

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

  **Реализация в заголовке:** [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-762)

  Источник: [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-762)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_6ae29fa33ad71b6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L886)

  **Форма вызова [`c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L886):**

  ```lm2
  geo\collision\cute_c2\c2Transform(input_p input_radians)
  ```

  **Реализация в заголовке:** [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-511) · [Адаптер LMX: geo.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-879)

  Источник: [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-511) · [Адаптер LMX: geo.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-879)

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

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L739)

  **Форма вызова [`c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L739):**

  ```lm2
  geo\collision\cute_c2\c2CastRay(input_A input_B input_bx input_typeB input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-637) · [Адаптер LMX: geo.lm2:725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-725)

  Источник: [cute_c2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-429) · [Адаптер LMX: geo.lm2:725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-725)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_055bc5d59d206cf4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L1016)

  **Форма вызова [`c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L1016):**

  ```lm2
  geo\collision\cute_c2\c2Collide(input_A input_ax input_typeA input_B input_bx input_typeB input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-589) · [Адаптер LMX: geo.lm2:997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-997)

  Источник: [cute_c2.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-428) · [Адаптер LMX: geo.lm2:997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-997)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4d9fc477aaf8834d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L1043)

  Общие процедуры обнаружения коллизий, полезные для игр, которые хотят использовать некоторый полиморфизм для написания более общего кода. Внутренне вызывает различные вышеуказанные function. Для AABB/кругов/капсул ax и bx игнорируются. Для полигонов ax и bx могут определять трансформации модели в мир (только для полигонов) или быть NULL для тождественных преобразований.

  **Форма вызова [`c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L1043):**

  ```lm2
  geo\collision\cute_c2\c2Collided(input_A input_ax input_typeA input_B input_bx input_typeB)
  ```

  **Реализация в заголовке:** [cute_c2.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-536) · [Адаптер LMX: geo.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1021)

  Источник: [cute_c2.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-423) · [Адаптер LMX: geo.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1021) · [cute_c2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-427) · [Адаптер LMX: geo.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1021)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2a2e753ef9aa55f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L992)

  Это расширенная function, предназначенная для людей, которые знают, что делают.

  **Форма вызова [`c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L992):**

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

  **Реализация в заголовке:** [cute_c2.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-901) · [Адаптер LMX: geo.lm2:962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-962)

  Источник: [cute_c2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-342) · [Адаптер LMX: geo.lm2:962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-962) · [cute_c2.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-358) · [Адаптер LMX: geo.lm2:962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-962)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7ceb1872dc84d7b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L857)

  **Форма вызова [`c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L857):**

  ```lm2
  geo\collision\cute_c2\c2Intersect(input_a input_b input_da input_db)
  ```

  **Реализация в заголовке:** [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-519) · [Адаптер LMX: geo.lm2:848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-848)

  Источник: [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-519) · [Адаптер LMX: geo.lm2:848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-848)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b021649bf645ab0c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1474)

  Возвращает true, если интересуют два заданных object.

  **Форма вызова [`ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1474):**

  ```lm2
  geo\collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
  ```

  **Реализация C:** [ccd.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-91)

  Источник: [ccd.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-93) · [Адаптер LMX: geo.lm2:1464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1464) · [ccd.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-96) · [Адаптер LMX: geo.lm2:1464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1464)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_6bc0a889cada71cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:96 (libccd: ccdGJKIntersect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-96) · [Адаптер LMX: geo.lm2:1464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1464)

- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1505)

  Вычисляет проникновение obj2 в obj1. Возвращается глубина проникновения, направление и положение. Это значит, что если obj2 переводится на глубину расстояния в направлении dir, то object будут иметь соприкасающийся контакт, pos должна быть позицией в глобальных координатах, где должна иметь место сила.

  **Форма вызова [`ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1505):**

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

  Источник: [ccd.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1488) · [ccd.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-124) · [Адаптер LMX: geo.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1488)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_644b2984617de276).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:124 (libccd: ccdGJKPenetration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-124) · [Адаптер LMX: geo.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1488)

- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1538)

  Эта function вычисляет вектор разделения двух object. Вектор разделения — это минимальный перевод obj2 для разделения obj1 и obj2 (без пересечения). Возвращает 0, если obj1 и obj2 пересекаются и sep заполнен вектором перевода. Если obj1 и obj2 не пересекаются, возвращается -1. Если memory allocation не удалось, возвращается -2.

  **Форма вызова [`ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1538):**

  ```lm2
  geo\collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
  ```

  <a id="worked-capi_0eed090aaae55860"></a>
  **Пример на LMX · `ccdGJKSeparate`**

  Для двух тел проверим, нужно ли сдвинуть второе, чтобы они перестали пересекаться.

  ```lm2
  int:
      status := geo\collision\libccd\ccdGJKSeparate(first second settings displacement)
      hasDisplacement := status = 0
  ```

  При нулевом коде в `displacement` записан вектор сдвига. Код −1 означает, что пересечения нет, а −2 сообщает о нехватке памяти.

  **Реализация C:** [ccd.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-97)

  Источник: [ccd.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-99) · [Адаптер LMX: geo.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1524) · [ccd.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1524)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_0eed090aaae55860).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:107 (libccd: ccdGJKSeparate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1524)

- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1483)

  Возвращает true, если два заданных object пересекаются — используется алгоритм MPR.

  **Форма вызова [`ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1483):**

  ```lm2
  geo\collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
  ```

  **Реализация C:** [mpr.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-99)

  Источник: [ccd.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-128) · [Адаптер LMX: geo.lm2:1464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1464) · [ccd.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1464)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ebb31df8d0febb52).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:131 (libccd: ccdMPRIntersect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1464)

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

[`ccdGJKIntersect`](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_6bc0a889cada71cd) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L64) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L79)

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

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L46)

  **Форма вызова [`c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L46):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoAABB(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1376) · [Адаптер LMX: geo.lm2:39](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-39)

  Источник: [cute_c2.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-289) · [Адаптер LMX: geo.lm2:39](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1f7619bffab42ace).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L459)

  **Форма вызова [`c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L459):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoAABBManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1784) · [Адаптер LMX: geo.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-451)

  Источник: [cute_c2.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-314) · [Адаптер LMX: geo.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-451)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f7c8f917aa244f58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L472)

  **Форма вызова [`c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L472):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoCapsule(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1429) · [Адаптер LMX: geo.lm2:464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-464)

  Источник: [cute_c2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-290) · [Адаптер LMX: geo.lm2:464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-464)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_caac0f126563c0df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L486)

  **Форма вызова [`c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L486):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1841) · [Адаптер LMX: geo.lm2:477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-477)

  Источник: [cute_c2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-315) · [Адаптер LMX: geo.lm2:477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2164ef3867deaa90).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L503)

  **Форма вызова [`c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L503):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1447) · [Адаптер LMX: geo.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-491)

  Источник: [cute_c2.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_e19f2804269d45a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L522)

  Формирует c2Poly и использует c2PolytoPolyManifold.

  **Форма вызова [`c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L522):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1932) · [Адаптер LMX: geo.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-508)

  Источник: [cute_c2.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1931) · [Адаптер LMX: geo.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-508) · [cute_c2.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-318) · [Адаптер LMX: geo.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_05fcbf54452de098).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L70)

  **Форма вызова [`c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L70):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoCapsule(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1435) · [Адаптер LMX: geo.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-63)

  Источник: [cute_c2.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-291) · [Адаптер LMX: geo.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_52b77997513b0e97).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L535)

  **Форма вызова [`c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L535):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1852) · [Адаптер LMX: geo.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-527)

  Источник: [cute_c2.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-316) · [Адаптер LMX: geo.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-527)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_576e713c2fcbef54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L552)

  **Форма вызова [`c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L552):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1453) · [Адаптер LMX: geo.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-540)

  Источник: [cute_c2.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-294) · [Адаптер LMX: geo.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-540)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1b96a912e50f5a2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L570)

  **Форма вызова [`c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L570):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2052) · [Адаптер LMX: geo.lm2:557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-557)

  Источник: [cute_c2.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-319) · [Адаптер LMX: geo.lm2:557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-557)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_e243a2dbb850e17d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L583)

  **Форма вызова [`c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L583):**

  ```lm2
  geo\collision\cute_c2\c2CircletoAABB(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1367) · [Адаптер LMX: geo.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-575)

  Источник: [cute_c2.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-287) · [Адаптер LMX: geo.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-575)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1894ad112fcaaf21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L597)

  **Форма вызова [`c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L597):**

  ```lm2
  geo\collision\cute_c2\c2CircletoAABBManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1708) · [Адаптер LMX: geo.lm2:588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-588)

  Источник: [cute_c2.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-312) · [Адаптер LMX: geo.lm2:588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-588)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be428887cfa981cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L611)

  См.: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html.

  **Форма вызова [`c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L611):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCapsule(input_A input_B)
  ```

  <a id="worked-capi_c819d89ca70b8a41"></a>
  **Пример на LMX · `c2CircletoCapsule`**

  Сверим ответ `c2CircletoCapsule` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := geo\collision\cute_c2\c2CircletoCapsule(A B)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [cute_c2.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1402) · [Адаптер LMX: geo.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-602)

  Источник: [cute_c2.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1401) · [Адаптер LMX: geo.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-602) · [cute_c2.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-288) · [Адаптер LMX: geo.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-602)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c819d89ca70b8a41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L625)

  **Форма вызова [`c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L625):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCapsuleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1765) · [Адаптер LMX: geo.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-616)

  Источник: [cute_c2.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-313) · [Адаптер LMX: geo.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-616)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_9906dc148100cb9c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L95)

  boolean обнаружение столкновений, эти версии работают быстрее, чем версии коллектора, но дают только результат YES/нет результата.

  **Форма вызова [`c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L95):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCircle(input_A input_B)
  ```

  **Реализация в заголовке:** [cute_c2.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1358) · [Адаптер LMX: geo.lm2:87](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-87)

  Источник: [cute_c2.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-284) · [Адаптер LMX: geo.lm2:87](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-87) · [cute_c2.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-286) · [Адаптер LMX: geo.lm2:87](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-87)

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
          geo\collision\cute_c2\c2Circle: a b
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

- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L641)

  создание многообразия. Эти function (обычно) медленнее, чем boolean версии, но вычисляют одну или две точки, представляющие плоскость контакта. Эта информация обычно необходима для разрешения и предотвращения столкновений фигур. Если конфликта не произошло, элемент счетчика структуры коллектора устанавливается на 0.

  **Форма вызова [`c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L641):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCircleManifold(input_A input_B input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1691) · [Адаптер LMX: geo.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-630)

  Источник: [cute_c2.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-306) · [Адаптер LMX: geo.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-630) · [cute_c2.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-311) · [Адаптер LMX: geo.lm2:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-630)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_61ba49f01970b4b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L658)

  **Форма вызова [`c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L658):**

  ```lm2
  geo\collision\cute_c2\c2CircletoPoly(input_A input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1441) · [Адаптер LMX: geo.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-646)

  Источник: [cute_c2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-646)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7919335e68a0564b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L676)

  **Форма вызова [`c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L676):**

  ```lm2
  geo\collision\cute_c2\c2CircletoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1879) · [Адаптер LMX: geo.lm2:663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-663)

  Источник: [cute_c2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-317) · [Адаптер LMX: geo.lm2:663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-663)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4448a7849196aca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1083)

  Вычисляет двумерную выпуклую оболочку. Ничего не будет делать, если подано менее двух вертов. Если указано более C2_MAX_POLYGON_VERTS, дополнительные параметры игнорируются.

  **Форма вызова [`c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1083):**

  ```lm2
  geo\collision\cute_c2\c2Hull(input_verts input_count)
  ```

  **Реализация в заголовке:** [cute_c2.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1195) · [Адаптер LMX: geo.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1074)

  Источник: [cute_c2.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-415) · [Адаптер LMX: geo.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1074) · [cute_c2.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-417) · [Адаптер LMX: geo.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1074)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3e522ed6e3d77237).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1179)

  запускает c2Hull и c2Norms, предполагает, что для p->verts и p->count установлены действительные значения

  **Форма вызова [`c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1179):**

  ```lm2
  geo\collision\cute_c2\c2MakePoly(input_p)
  ```

  **Реализация в заголовке:** [cute_c2.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1261) · [Адаптер LMX: geo.lm2:1174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1174)

  Источник: [cute_c2.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-420) · [Адаптер LMX: geo.lm2:1174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1174) · [cute_c2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-421) · [Адаптер LMX: geo.lm2:1174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1174)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_0905d734027bce8c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1126)

  **Форма вызова [`c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1126):**

  ```lm2
  geo\collision\cute_c2\c2PolytoPoly(input_A input_ax input_B input_bx)
  ```

  **Реализация в заголовке:** [cute_c2.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1459) · [Адаптер LMX: geo.lm2:1111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1111)

  Источник: [cute_c2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-295) · [Адаптер LMX: geo.lm2:1111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1111)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a3a0c33938ca43e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1151)

  Полный обзор алгоритма см. в лекции Дирка Грегориуса 2013 GDC  по теореме о разделяющей оси. Краткое описание: Испытание A на гранях B, испытание B на гранях A. Определить опорную и инцидентную формы (обозначенные r и i соответственно). Определить опорную грань как ось минимального проникновения. Найти падающую грань, которая наиболее антинормальна. Обрезать инцидентную грань по боковым плоскостям эталонной грани. Сохранять все точки позади эталонной грани.

  **Форма вызова [`c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1151):**

  ```lm2
  geo\collision\cute_c2\c2PolytoPolyManifold(input_A input_ax input_B input_bx input_m)
  ```

  **Реализация в заголовке:** [cute_c2.h:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2195) · [Адаптер LMX: geo.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1131)

  Источник: [cute_c2.h:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2187) · [Адаптер LMX: geo.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1131) · [cute_c2.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-320) · [Адаптер LMX: geo.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a31968e15b3df06d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L690)

  **Форма вызова [`c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L690):**

  ```lm2
  geo\collision\cute_c2\c2RaytoAABB(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1502) · [Адаптер LMX: geo.lm2:681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-681)

  Источник: [cute_c2.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-302) · [Адаптер LMX: geo.lm2:681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-681)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_47d8caef8e09a0e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L704)

  **Форма вызова [`c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L704):**

  ```lm2
  geo\collision\cute_c2\c2RaytoCapsule(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1581) · [Адаптер LMX: geo.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-695)

  Источник: [cute_c2.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-695)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_22e87aaee1258a76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L720)

  Вывод операций с лучами помещается в структуру c2Raycast, которая представляет местоположение попадания луча. параметр out не содержит значимой информации, если эти функции возвращают 0

  **Форма вызова [`c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L720):**

  ```lm2
  geo\collision\cute_c2\c2RaytoCircle(input_A input_B input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1465) · [Адаптер LMX: geo.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-709)

  Источник: [cute_c2.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-297) · [Адаптер LMX: geo.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-709) · [cute_c2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-301) · [Адаптер LMX: geo.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-709)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_6e06e5206151a291).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L757)

  **Форма вызова [`c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L757):**

  ```lm2
  geo\collision\cute_c2\c2RaytoPoly(input_A input_B input_bx_ptr input_out)
  ```

  **Реализация в заголовке:** [cute_c2.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1654) · [Адаптер LMX: geo.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-744)

  Источник: [cute_c2.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-304) · [Адаптер LMX: geo.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-744)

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

[`c2CircletoCircle`](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c7c06695b6a0cf60) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L56) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L70)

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

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L391)

  **Форма вызова [`c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L391):**

  ```lm2
  geo\collision\cute_c2\c2Dot(input_a input_b)
  ```

  <a id="worked-capi_88ea02d6ebf2df28"></a>
  **Пример на LMX · `c2Dot`**

  Измерим отклонение результата `c2Dot` от опорного значения `reference`.

  ```lm2
  float: observed := geo\collision\cute_c2\c2Dot(a b), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-464) · [Адаптер LMX: geo.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-379)

  Источник: [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-464) · [Адаптер LMX: geo.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_88ea02d6ebf2df28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1582)

  **Форма вызова [`ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1582):**

  ```lm2
  geo\collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
  ```

  **Реализация в заголовке:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-116) · [Адаптер LMX: geo.lm2:1572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1572)

  Источник: [quat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-44) · [Адаптер LMX: geo.lm2:1572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1572)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_93240ac296a61c3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:44 (libccd: ccdQuatSetAngleAxis)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-44) · [Адаптер LMX: geo.lm2:1572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1572)

- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1716)

  Перекрестное произведение: d = a x b.

  **Форма вызова [`ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1716):**

  ```lm2
  geo\collision\libccd\ccdVec3Cross(input_d input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-329) · [Адаптер LMX: geo.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1705)

  Источник: [vec3.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-177) · [Адаптер LMX: geo.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1705) · [vec3.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-180) · [Адаптер LMX: geo.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1705)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c4ca968e6236c1df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:180 (libccd: ccdVec3Cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-180) · [Адаптер LMX: geo.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1705)

- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1830)

  Скалярное произведение двух векторов.

  **Форма вызова [`ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1830):**

  ```lm2
  geo\collision\libccd\ccdVec3Dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-319) · [Адаптер LMX: geo.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1812)

  Источник: [vec3.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-172) · [Адаптер LMX: geo.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1812) · [vec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-175) · [Адаптер LMX: geo.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1812)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_9ba547e077fffd17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:175 (libccd: ccdVec3Dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-175) · [Адаптер LMX: geo.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1812)

- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1762)

  Возвращает расстояние^2 от точки P до сегмента ab. Если свидетель не NULL, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

  **Форма вызова [`ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1762):**

  ```lm2
  geo\collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
  ```

  **Реализация C:** [vec3.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-130)

  Источник: [vec3.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-183) · [Адаптер LMX: geo.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1751) · [vec3.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-188) · [Адаптер LMX: geo.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1751)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_3a8687f038a297c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:188 (libccd: ccdVec3PointSegmentDist2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-188) · [Адаптер LMX: geo.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1751)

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
          geo\collision\libccd\ccd_vec3_t: a b point nearest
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

- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1746)

  Возвращает расстояние^2 точки P от треугольника, образованного тройкой a, b, c. Если указан вектор-свидетель, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

  **Форма вызова [`ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1746):**

  ```lm2
  geo\collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
  ```

  **Реализация C:** [vec3.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-137)

  Источник: [vec3.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-193) · [Адаптер LMX: geo.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734) · [vec3.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-198) · [Адаптер LMX: geo.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ebb5b32ca7e38679).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:198 (libccd: ccdVec3PointTriDist2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-198) · [Адаптер LMX: geo.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734)

<a id="purpose-support"></a>
## Контексты и настройки вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Векторы, преобразования или кватернионы вспомогательной арифметики. В `ccdVec3*` изменяемый первый аргумент получает результат. |
| `dest`, `src`, `out` | Явные назначение/источник копирования и место результата. |
| `x`, `y`, `z`, `radians` | Координаты компонентов и угол поворота в радианах. |
| `s`, `k`, `val`, `lo`, `hi` | Скалярный множитель, значение заполнения либо границы ограничения. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L286)

  **Форма вызова [`c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L286):**

  ```lm2
  geo\collision\cute_c2\c2Absv(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-474) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  Источник: [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-474) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b9a7de0b6dac141a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L351)

  **Форма вызова [`c2Add`](../../docs/core_catalog/bindings/geo.lm2#L351):**

  ```lm2
  geo\collision\cute_c2\c2Add(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-462) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  Источник: [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-462) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ca799efe0a30c69f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1094)

  **Форма вызова [`c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1094):**

  ```lm2
  geo\collision\cute_c2\c2BBVerts(input_out input_bb)
  ```

  **Реализация в заголовке:** [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-521) · [Адаптер LMX: geo.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1088)

  Источник: [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-521) · [Адаптер LMX: geo.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1088)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1b7869f7eba89ded).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L291)

  **Форма вызова [`c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L291):**

  ```lm2
  geo\collision\cute_c2\c2CCW90(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-469) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  Источник: [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-469) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be2125befcecddff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L322)

  **Форма вызова [`c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L322):**

  ```lm2
  geo\collision\cute_c2\c2Clampv(input_a input_lo input_hi)
  ```

  **Реализация в заголовке:** [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-473) · [Адаптер LMX: geo.lm2:315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-315)

  Источник: [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-473) · [Адаптер LMX: geo.lm2:315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-315)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_bbeb0aef16e7b22b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L385)

  **Форма вызова [`c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L385):**

  ```lm2
  geo\collision\cute_c2\c2Det2(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-470) · [Адаптер LMX: geo.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-379)

  Источник: [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-470) · [Адаптер LMX: geo.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7ac7997858a16472).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L780)

  **Форма вызова [`c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L780):**

  ```lm2
  geo\collision\cute_c2\c2Dist(input_h input_p)
  ```

  **Реализация в заголовке:** [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-515) · [Адаптер LMX: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-773)

  Источник: [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-515) · [Адаптер LMX: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-773)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_12ddcb4e56d43fc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L869)

  **Форма вызова [`c2Div`](../../docs/core_catalog/bindings/geo.lm2#L869):**

  ```lm2
  geo\collision\cute_c2\c2Div(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-467) · [Адаптер LMX: geo.lm2:862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-862)

  Источник: [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-467) · [Адаптер LMX: geo.lm2:862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-862)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c81faf46273d02a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L331)

  **Форма вызова [`c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L331):**

  ```lm2
  geo\collision\cute_c2\c2Hmax(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-476) · [Адаптер LMX: geo.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-326)

  Источник: [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-476) · [Адаптер LMX: geo.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b2f7e81014b74b83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L336)

  **Форма вызова [`c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L336):**

  ```lm2
  geo\collision\cute_c2\c2Hmin(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-475) · [Адаптер LMX: geo.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-326)

  Источник: [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-475) · [Адаптер LMX: geo.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c6cde31c783ab631).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L341)

  **Форма вызова [`c2Len`](../../docs/core_catalog/bindings/geo.lm2#L341):**

  ```lm2
  geo\collision\cute_c2\c2Len(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-477) · [Адаптер LMX: geo.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-326)

  Источник: [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-477) · [Адаптер LMX: geo.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_5ba1c9535dcd7c18).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L843)

  **Форма вызова [`c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L843):**

  ```lm2
  geo\collision\cute_c2\c2Lerp(input_a input_b input_t)
  ```

  **Реализация в заголовке:** [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-481) · [Адаптер LMX: geo.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-835)

  Источник: [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-481) · [Адаптер LMX: geo.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-835)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_49359d19b3e9c8d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L357)

  **Форма вызова [`c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L357):**

  ```lm2
  geo\collision\cute_c2\c2Maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-472) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  Источник: [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-472) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_870fb96f32e3cd08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L363)

  **Форма вызова [`c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L363):**

  ```lm2
  geo\collision\cute_c2\c2Minv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-471) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  Источник: [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-471) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cdc81af6b117d57a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L213)

  **Форма вызова [`c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L213):**

  ```lm2
  geo\collision\cute_c2\c2Mulmm(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-502) · [Адаптер LMX: geo.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-207)

  Источник: [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-502) · [Адаптер LMX: geo.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-207)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b0e6e39224bd9ad0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L219)

  **Форма вызова [`c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L219):**

  ```lm2
  geo\collision\cute_c2\c2MulmmT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-207)

  Источник: [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-207)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_17a42b77ed2e75aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L792)

  **Форма вызова [`c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L792):**

  ```lm2
  geo\collision\cute_c2\c2Mulmv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-500) · [Адаптер LMX: geo.lm2:785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-785)

  Источник: [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-500) · [Адаптер LMX: geo.lm2:785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-785)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_306c0ae98c8c896a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L798)

  **Форма вызова [`c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L798):**

  ```lm2
  geo\collision\cute_c2\c2MulmvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-501) · [Адаптер LMX: geo.lm2:785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-785)

  Источник: [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-501) · [Адаптер LMX: geo.lm2:785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-785)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cc3917f65799ab84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L243)

  **Форма вызова [`c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L243):**

  ```lm2
  geo\collision\cute_c2\c2Mulrr(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-236)

  Источник: [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-236)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3bea752901c588eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L250)

  **Форма вызова [`c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L250):**

  ```lm2
  geo\collision\cute_c2\c2MulrrT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-498) · [Адаптер LMX: geo.lm2:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-236)

  Источник: [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-498) · [Адаптер LMX: geo.lm2:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-236)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_641d7d6099c28a85).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L811)

  **Форма вызова [`c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L811):**

  ```lm2
  geo\collision\cute_c2\c2Mulrv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-495) · [Адаптер LMX: geo.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-803)

  Источник: [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-495) · [Адаптер LMX: geo.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-803)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_316a29dcf84e3ee7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L818)

  **Форма вызова [`c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L818):**

  ```lm2
  geo\collision\cute_c2\c2MulrvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-803)

  Источник: [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-803)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3eaeb4232e4f10c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L875)

  **Форма вызова [`c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L875):**

  ```lm2
  geo\collision\cute_c2\c2Mulvs(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-465) · [Адаптер LMX: geo.lm2:862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-862)

  Источник: [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-465) · [Адаптер LMX: geo.lm2:862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-862)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_131a5aea0bf81ac8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L369)

  **Форма вызова [`c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L369):**

  ```lm2
  geo\collision\cute_c2\c2Mulvv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-466) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  Источник: [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-466) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_0ea98f9859ae4f14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L899)

  **Форма вызова [`c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L899):**

  ```lm2
  geo\collision\cute_c2\c2Mulxh(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-517) · [Адаптер LMX: geo.lm2:891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-891)

  Источник: [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-517) · [Адаптер LMX: geo.lm2:891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-891)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f865084132de49d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L906)

  **Форма вызова [`c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L906):**

  ```lm2
  geo\collision\cute_c2\c2MulxhT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-518) · [Адаптер LMX: geo.lm2:891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-891)

  Источник: [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-518) · [Адаптер LMX: geo.lm2:891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-891)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_26270bc9116224df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L919)

  **Форма вызова [`c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L919):**

  ```lm2
  geo\collision\cute_c2\c2Mulxv(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-507) · [Адаптер LMX: geo.lm2:911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-911)

  Источник: [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-507) · [Адаптер LMX: geo.lm2:911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-911)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be6ea5534d175035).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L926)

  **Форма вызова [`c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L926):**

  ```lm2
  geo\collision\cute_c2\c2MulxvT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-911)

  Источник: [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-911)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cd7217af35070468).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L415)

  **Форма вызова [`c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L415):**

  ```lm2
  geo\collision\cute_c2\c2Mulxx(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-509) · [Адаптер LMX: geo.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-408)

  Источник: [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-509) · [Адаптер LMX: geo.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-408)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f3fdfcd919f841f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L422)

  **Форма вызова [`c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L422):**

  ```lm2
  geo\collision\cute_c2\c2MulxxT(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-510) · [Адаптер LMX: geo.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-408)

  Источник: [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-510) · [Адаптер LMX: geo.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-408)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_5b04858576c94dd6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L296)

  **Форма вызова [`c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L296):**

  ```lm2
  geo\collision\cute_c2\c2Neg(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-480) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  Источник: [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-480) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_d3e4b43f5bf1ba24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L301)

  **Форма вызова [`c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L301):**

  ```lm2
  geo\collision\cute_c2\c2Norm(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-478) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  Источник: [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-478) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1179e64d6de84967).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1106)

  **Форма вызова [`c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1106):**

  ```lm2
  geo\collision\cute_c2\c2Norms(input_verts input_norms input_count)
  ```

  **Реализация в заголовке:** [cute_c2.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1250) · [Адаптер LMX: geo.lm2:1099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1099)

  Источник: [cute_c2.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-418) · [Адаптер LMX: geo.lm2:1099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1099)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3cca7066ae2f56b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L190)

  полупространственные операции

  **Форма вызова [`c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L190):**

  ```lm2
  geo\collision\cute_c2\c2Origin(input_h)
  ```

  **Реализация в заголовке:** [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-184)

  Источник: [cute_c2.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-513) · [Адаптер LMX: geo.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-184) · [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1d00b18f9f17d0a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L831)

  **Форма вызова [`c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L831):**

  ```lm2
  geo\collision\cute_c2\c2Parallel(input_a input_b input_kTol)
  ```

  **Реализация в заголовке:** [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-482) · [Адаптер LMX: geo.lm2:823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-823)

  Источник: [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-482) · [Адаптер LMX: geo.lm2:823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-823)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a050842712e1f701).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L433)

  ротация

  **Форма вызова [`c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L433):**

  ```lm2
  geo\collision\cute_c2\c2Rot(input_radians)
  ```

  **Реализация в заголовке:** [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-427)

  Источник: [cute_c2.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-490) · [Адаптер LMX: geo.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-427) · [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-427)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c8d948d0d4b2b826).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1160)

  **Форма вызова [`c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1160):**

  ```lm2
  geo\collision\cute_c2\c2RotIdentity()
  ```

  **Реализация в заголовке:** [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-492) · [Адаптер LMX: geo.lm2:1155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1155)

  Источник: [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-492) · [Адаптер LMX: geo.lm2:1155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1155)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_63e02f002374c80d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L259)

  **Форма вызова [`c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L259):**

  ```lm2
  geo\collision\cute_c2\c2RotX(input_r)
  ```

  **Реализация в заголовке:** [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-254)

  Источник: [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-254)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_d7e47d1318d6199b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L264)

  **Форма вызова [`c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L264):**

  ```lm2
  geo\collision\cute_c2\c2RotY(input_r)
  ```

  **Реализация в заголовке:** [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-494) · [Адаптер LMX: geo.lm2:254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-254)

  Источник: [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-494) · [Адаптер LMX: geo.lm2:254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-254)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ffd0c710f631085c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L306)

  **Форма вызова [`c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L306):**

  ```lm2
  geo\collision\cute_c2\c2SafeNorm(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-479) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  Источник: [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-479) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_521b2a5c55901219).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1055)

  **Форма вызова [`c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1055):**

  ```lm2
  geo\collision\cute_c2\c2SinCos(input_radians input_s input_c)
  ```

  **Реализация в заголовке:** [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-447) · [Адаптер LMX: geo.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1048)

  Источник: [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-447) · [Адаптер LMX: geo.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1048)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_208a01a5937e2dae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L311)

  **Форма вызова [`c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L311):**

  ```lm2
  geo\collision\cute_c2\c2Skew(input_a)
  ```

  **Реализация в заголовке:** [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-468) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  Источник: [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-468) · [Адаптер LMX: geo.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ca6aa26a754ed7ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L375)

  **Форма вызова [`c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L375):**

  ```lm2
  geo\collision\cute_c2\c2Sub(input_a input_b)
  ```

  **Реализация в заголовке:** [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-463) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  Источник: [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-463) · [Адаптер LMX: geo.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2b4562bc06015fea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L957)

  Это расширенная function, предназначенная для людей, которые знают, что делают.

  **Форма вызова [`c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L957):**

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

  **Реализация в заголовке:** [cute_c2.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1088) · [Адаптер LMX: geo.lm2:931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-931)

  Источник: [cute_c2.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-370) · [Адаптер LMX: geo.lm2:931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-931) · [cute_c2.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-399) · [Адаптер LMX: geo.lm2:931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-931)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4702357cd5335eb2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L446)

  Остальные function в части, содержащей только заголовок, предназначены для внутреннего использования и используют личные соглашения об именах автора. Рекомендуется использовать собственную математическую библиотеку вместо встроенной в cute_c2, но для тех, кому интересно или интересно попробовать ее, вот подробности:

  **Форма вызова [`c2V`](../../docs/core_catalog/bindings/geo.lm2#L446):**

  ```lm2
  geo\collision\cute_c2\c2V(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function Mul используются для выполнения умножения. x означает преобразование, v означает вектор, s означает скаляр, r означает вращение, h означает полупространство, а T означает транспонирование. Например, c2MulxvT означает «умножить преобразование на вектор и транспонировать преобразование».

  векторные операции

  </details>

  **Реализация в заголовке:** [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-461) · [Адаптер LMX: geo.lm2:437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-437)

  Источник: [cute_c2.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-450) · [Адаптер LMX: geo.lm2:437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-437) · [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-461) · [Адаптер LMX: geo.lm2:437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-437)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c53f564f8928f7a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1169)

  трансформировать операции

  **Форма вызова [`c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1169):**

  ```lm2
  geo\collision\cute_c2\c2xIdentity()
  ```

  **Реализация в заголовке:** [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-506) · [Адаптер LMX: geo.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1163)

  Источник: [cute_c2.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-505) · [Адаптер LMX: geo.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1163) · [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-506) · [Адаптер LMX: geo.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1163)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_114e3c20083ecd0c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1404)

  Возвращает true, если a и b равны. *

  **Форма вызова [`ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1404):**

  ```lm2
  geo\collision\libccd\ccdEq(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-221) · [Адаптер LMX: geo.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1397)

  Источник: [vec3.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-109) · [Адаптер LMX: geo.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1397) · [vec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1397)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_18caf5ebfbf9e9b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:110 (libccd: ccdEq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1397)

- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1459)

  Первое направление по умолчанию.

  **Форма вызова [`ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1459):**

  ```lm2
  geo\collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
  ```

  **Реализация C:** [ccd.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-86)

  Источник: [ccd.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-72) · [Адаптер LMX: geo.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1449) · [ccd.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1449)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_918d28002d0c9ea3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:75 (libccd: ccdFirstDirDefault)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1449)

- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1414)

  Возвращает true, если val равно нулю. *

  **Форма вызова [`ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1414):**

  ```lm2
  geo\collision\libccd\ccdIsZero(input_val)
  ```

  **Реализация в заголовке:** [vec3.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-216) · [Адаптер LMX: geo.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1408)

  Источник: [vec3.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1408) · [vec3.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-108) · [Адаптер LMX: geo.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1408)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ffea12cdf4f1104c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:108 (libccd: ccdIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-108) · [Адаптер LMX: geo.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1408)

- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1519)

  Вычисляет проникновение obj2 в obj1. Возвращаются глубина проникновения, направление и положение, т. е. если obj2 перемещается по вычисленной глубине в результирующем направлении, obj1 и obj2 будут иметь соприкасающийся контакт. Позиция — это точка в глобальных координатах, где должна иметь место сила.

  **Форма вызова [`ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1519):**

  ```lm2
  geo\collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используется алгоритм уточнения портала Минковского (MPR, он же XenoCollide, см. Game Programming Gem 7).

  Возвращает 0, если obj1 и obj2 пересекаются, в противном случае возвращается -1.

  </details>

  **Реализация C:** [mpr.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-117)

  Источник: [ccd.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-134) · [Адаптер LMX: geo.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1488) · [ccd.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1488)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_4c3090e68d08eb34).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:146 (libccd: ccdMPRPenetration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1488)

- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1605)

  **Форма вызова [`ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1605):**

  ```lm2
  geo\collision\libccd\ccdQuatCopy(input_dest input_src)
  ```

  **Реализация в заголовке:** [quat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-100) · [Адаптер LMX: geo.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)

  Источник: [quat.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-40) · [Адаптер LMX: geo.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_2c9f763769c345de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:40 (libccd: ccdQuatCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-40) · [Адаптер LMX: geo.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)

- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1774)

  Инвертирует кватернион. В случае успеха возвращает 0.

  **Форма вызова [`ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1774):**

  ```lm2
  geo\collision\libccd\ccdQuatInvert(input_q)
  ```

  **Реализация в заголовке:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-179) · [Адаптер LMX: geo.lm2:1767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1767)

  Источник: [quat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-60) · [Адаптер LMX: geo.lm2:1767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1767) · [quat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-64) · [Адаптер LMX: geo.lm2:1767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1767)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_7b9683dbd9ca0f47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:64 (libccd: ccdQuatInvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-64) · [Адаптер LMX: geo.lm2:1767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1767)

- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1594)

  **Форма вызова [`ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1594):**

  ```lm2
  geo\collision\libccd\ccdQuatInvert2(input_dest input_src)
  ```

  **Реализация в заголовке:** [quat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-194) · [Адаптер LMX: geo.lm2:1587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1587)

  Источник: [quat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-65) · [Адаптер LMX: geo.lm2:1587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1587)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_054c48d1ee8a64c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:65 (libccd: ccdQuatInvert2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-65) · [Адаптер LMX: geo.lm2:1587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1587)

- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1801)

  **Форма вызова [`ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1801):**

  ```lm2
  geo\collision\libccd\ccdQuatLen(input_q)
  ```

  **Реализация в заголовке:** [quat.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-87) · [Адаптер LMX: geo.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1796)

  Источник: [quat.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-37) · [Адаптер LMX: geo.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1796)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c79d0e55fd6915da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:37 (libccd: ccdQuatLen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-37) · [Адаптер LMX: geo.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1796)

- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1807)

  * INLINES ***

  **Форма вызова [`ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1807):**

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

  **Реализация в заголовке:** [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1796)

  Источник: [quat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-74) · [Адаптер LMX: geo.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1796) · [quat.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-36) · [Адаптер LMX: geo.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1796)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_e203008ee5d99d0c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:36 (libccd: ccdQuatLen2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-36) · [Адаптер LMX: geo.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1796)

- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1618)

  q = q * q2

  **Форма вызова [`ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1618):**

  ```lm2
  geo\collision\libccd\ccdQuatMul(input_q input_q2)
  ```

  **Реализация в заголовке:** [quat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-151) · [Адаптер LMX: geo.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1609)

  Источник: [quat.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-49) · [Адаптер LMX: geo.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1609) · [quat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-52) · [Адаптер LMX: geo.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1609)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_f253d37051c5c50e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:52 (libccd: ccdQuatMul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-52) · [Адаптер LMX: geo.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1609)

- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1633)

  д = а * б

  **Форма вызова [`ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1633):**

  ```lm2
  geo\collision\libccd\ccdQuatMul2(input_q input_a input_b)
  ```

  **Реализация в заголовке:** [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-158) · [Адаптер LMX: geo.lm2:1623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1623)

  Источник: [quat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-54) · [Адаптер LMX: geo.lm2:1623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1623) · [quat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-57) · [Адаптер LMX: geo.lm2:1623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1623)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_42616380d128f77b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:57 (libccd: ccdQuatMul2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-57) · [Адаптер LMX: geo.lm2:1623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1623)

- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1780)

  **Форма вызова [`ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1780):**

  ```lm2
  geo\collision\libccd\ccdQuatNormalize(input_q)
  ```

  **Реализация в заголовке:** [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1767)

  Источник: [quat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-42) · [Адаптер LMX: geo.lm2:1767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1767)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_042eaebb961b52b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:42 (libccd: ccdQuatNormalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-42) · [Адаптер LMX: geo.lm2:1767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1767)

- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1673)

  Поворот вектора v на кватернион q.

  **Форма вызова [`ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1673):**

  ```lm2
  geo\collision\libccd\ccdQuatRotVec(input_v input_q)
  ```

  **Реализация в заголовке:** [quat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-200) · [Адаптер LMX: geo.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1665)

  Источник: [quat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-68) · [Адаптер LMX: geo.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1665) · [quat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-71) · [Адаптер LMX: geo.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1665)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_8bc38776e0e76ce2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:71 (libccd: ccdQuatRotVec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-71) · [Адаптер LMX: geo.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1665)

- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1551)

  **Форма вызова [`ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1551):**

  ```lm2
  geo\collision\libccd\ccdQuatScale(input_q input_k)
  ```

  **Реализация в заголовке:** [quat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1543)

  Источник: [quat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-47) · [Адаптер LMX: geo.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1543)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ff68009124284565).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:47 (libccd: ccdQuatScale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-47) · [Адаптер LMX: geo.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1543)

- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1567)

  **Форма вызова [`ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1567):**

  ```lm2
  geo\collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
  ```

  **Реализация в заголовке:** [quat.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-92) · [Адаптер LMX: geo.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1556)

  Источник: [quat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-39) · [Адаптер LMX: geo.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1556)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_41007660bc3a0e29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:39 (libccd: ccdQuatSet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-39) · [Адаптер LMX: geo.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1556)

- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1420)

  Возвращает знак значения.

  **Форма вызова [`ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1420):**

  ```lm2
  geo\collision\libccd\ccdSign(input_val)
  ```

  **Реализация в заголовке:** [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-206) · [Адаптер LMX: geo.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1408)

  Источник: [vec3.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-105) · [Адаптер LMX: geo.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1408) · [vec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1408)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_2c82d3cdedfa1202).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:106 (libccd: ccdSign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1408)

- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1686)

  Добавляет координаты вектора w к вектору v. v = v + w

  **Форма вызова [`ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1686):**

  ```lm2
  geo\collision\libccd\ccdVec3Add(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-299) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

  Источник: [vec3.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-151) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678) · [vec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_65a3968744a01d79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:154 (libccd: ccdVec3Add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1693)

  v = ш

  **Форма вызова [`ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1693):**

  ```lm2
  geo\collision\libccd\ccdVec3Copy(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-281) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

  Источник: [vec3.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-141) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678) · [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_61e04c44a0b49cee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:144 (libccd: ccdVec3Copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1821)

  Возвращает расстояние между a и b.

  **Форма вызова [`ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1821):**

  ```lm2
  geo\collision\libccd\ccdVec3Dist2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-267) · [Адаптер LMX: geo.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1812)

  Источник: [vec3.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-133) · [Адаптер LMX: geo.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1812) · [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-136) · [Адаптер LMX: geo.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1812)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_327f50326bad13d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:136 (libccd: ccdVec3Dist2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-136) · [Адаптер LMX: geo.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1812)

- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1843)

  Возвращает true, если a и b равны.

  **Форма вызова [`ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1843):**

  ```lm2
  geo\collision\libccd\ccdVec3Eq(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-255) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  Источник: [vec3.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-123) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834) · [vec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-126) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_9fc95c637d97b8f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:126 (libccd: ccdVec3Eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-126) · [Адаптер LMX: geo.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1853)

  Возвращает квадрат длины вектора.

  **Форма вызова [`ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1853):**

  ```lm2
  geo\collision\libccd\ccdVec3Len2(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-262) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

  Источник: [vec3.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-128) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847) · [vec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_5109b193bd6148bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:131 (libccd: ccdVec3Len2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1791)

  Нормализует заданный вектор к единичной длине.

  **Форма вызова [`ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1791):**

  ```lm2
  geo\collision\libccd\ccdVec3Normalize(input_d)
  ```

  **Реализация в заголовке:** [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-313) · [Адаптер LMX: geo.lm2:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1785)

  Источник: [vec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-166) · [Адаптер LMX: geo.lm2:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1785) · [vec3.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-169) · [Адаптер LMX: geo.lm2:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1785)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_37658ec0b8f4e19a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:169 (libccd: ccdVec3Normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-169) · [Адаптер LMX: geo.lm2:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1785)

- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1646)

  д = д*к;

  **Форма вызова [`ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1646):**

  ```lm2
  geo\collision\libccd\ccdVec3Scale(input_d input_k)
  ```

  **Реализация в заголовке:** [vec3.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-306) · [Адаптер LMX: geo.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1638)

  Источник: [vec3.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-161) · [Адаптер LMX: geo.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1638) · [vec3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-164) · [Адаптер LMX: geo.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1638)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_01c6a315019a2b31).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:164 (libccd: ccdVec3Scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-164) · [Адаптер LMX: geo.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1638)

- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1660)

  **Форма вызова [`ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1660):**

  ```lm2
  geo\collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
  ```

  **Реализация в заголовке:** [vec3.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-274) · [Адаптер LMX: geo.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1651)

  Источник: [vec3.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-139) · [Адаптер LMX: geo.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1651)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_114136701cd97310).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:139 (libccd: ccdVec3Set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-139) · [Адаптер LMX: geo.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1651)

- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1700)

  Вычитает координаты вектора w из вектора v. v = v - w

  **Форма вызова [`ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1700):**

  ```lm2
  geo\collision\libccd\ccdVec3Sub(input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-286) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

  Источник: [vec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678) · [vec3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-149) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_4bbf79f8cdcee0c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:149 (libccd: ccdVec3Sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-149) · [Адаптер LMX: geo.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1678)

- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1729)

  д = v - ш

  **Форма вызова [`ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1729):**

  ```lm2
  geo\collision\libccd\ccdVec3Sub2(input_d input_v input_w)
  ```

  **Реализация в заголовке:** [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1720)

  Источник: [vec3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-156) · [Адаптер LMX: geo.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1720) · [vec3.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-159) · [Адаптер LMX: geo.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1720)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_f885b45c72994398).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:159 (libccd: ccdVec3Sub2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-159) · [Адаптер LMX: geo.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1720)

- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1858)

  **Форма вызова [`ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1858):**

  ```lm2
  geo\collision\libccd\ccdVec3X(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-240) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

  Источник: [vec3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-119) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_d58b5c578838b73b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:119 (libccd: ccdVec3X)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-119) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1863)

  **Форма вызова [`ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1863):**

  ```lm2
  geo\collision\libccd\ccdVec3Y(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-245) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

  Источник: [vec3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-120) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_a95d6466c4e2de16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:120 (libccd: ccdVec3Y)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-120) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1868)

  **Форма вызова [`ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1868):**

  ```lm2
  geo\collision\libccd\ccdVec3Z(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-250) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

  Источник: [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-121) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c6ff774bbae17ca2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:121 (libccd: ccdVec3Z)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-121) · [Адаптер LMX: geo.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1847)

[Все группы операторов](../operators.ru.md)
