# Камеры и проекции — 1

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Матрица вида задаёт положение камеры, матрица проекции — преобразование её пространства в clip space. Суффиксы `lh` и `rh` выбирают левую и правую системы координат; `zo` и `no` — диапазон глубины `[0, 1]` или `[-1, 1]`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8587) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-projection"></a>
## Камеры и проекции

Матрицы вида и проекции, преобразование между экранными и пространственными координатами.


<a id="family-perspective"></a>
### Перспективная проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `fovy`, `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |
| `proj`, `deltaFar` | Готовая матрица проекции и изменение расстояния до дальней плоскости в `persp_move_far`. |
| `invMat`, `corners`, `planes`, `splitDist`, `farDist` | Обратная матрица для построения восьми углов frustum; `planes` хранит шесть плоскостей. Расстояния задают сечение frustum. |
| `dest` | Матрица или массив результата; `glms_*` возвращает соответствующую структуру значением. |

- [`math\linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20345)

  проверьте, пересекается ли AABB с усеченными плоскостями

  **Форма вызова [`glm_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20345):**

  ```lm2
  math\linear\cglm\aabb_frustum(input_box input_planes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это может быть полезно для отсеивания усеченной пирамиды с использованием AABB.

  OPTIMIZATION HINT:
  , если порядок плоскостей аналогичен LEFT, RIGHT, BOTTOM, TOP, NEAR, FAR
  , тогда этот method должен работать еще быстрее, потому что он будет использовать только две плоскости, если object не находится внутри двух плоскостей, к счастью, cglm извлекает плоскости в этом порядке! просто передай то, что у тебя есть!

  </details>

  **Реализация в заголовке:** [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:20337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20337)

  Источник: [box.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:20337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20337) · [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:20337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20337)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8f3ad8110823e84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L13051)

  настроить матрицу перспективной проекции

  **Форма вызова [`glm_frustum`](../../docs/core_catalog/bindings/math.lm2#L13051):**

  ```lm2
  math\linear\cglm\frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [cam.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac22bf1b147665fe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22501)

  находит ограничивающую рамку усеченной пирамиды относительно заданной матрицы, например. Посмотреть коврик

  **Форма вызова [`glm_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22501):**

  ```lm2
  math\linear\cglm\frustum_box(input_corners input_m input_box)
  ```

  **Реализация в заголовке:** [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:22492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22492)

  Источник: [frustum.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:22492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22492) · [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:22492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22492)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5f52dd163d0b847).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22520)

  находит усеченный центр обзора

  **Форма вызова [`glm_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22520):**

  ```lm2
  math\linear\cglm\frustum_center(input_corners input_dest)
  ```

  **Реализация в заголовке:** [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-160) · [Адаптер LMX: math.lm2:22513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22513)

  Источник: [frustum.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:22513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22513) · [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-160) · [Адаптер LMX: math.lm2:22513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22513)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b35fa9020eaebc03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18022)

  извлекает углы усеченного конуса просмотра, используя координаты пространства отсечения

  **Форма вызова [`glm_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18022):**

  ```lm2
  math\linear\cglm\frustum_corners(input_invMat input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пространство углов:
  1- if m = invViewProj: Мировое пространство 2- if m = invMVP: Пространство object

  Вероятно, вы хотите извлечь углы в мировом пространстве, поэтому используйте invViewProj Computing invViewProj:
  glm_mat4_mul(proj, view, viewProj);
  ...
  glm_mat4_inv(viewProj, invViewProj);

  . Если у вас есть ближняя координата по index i, вы можете получить ее дальнюю координату с помощью i + 4.

  Найдите координаты центра:
  for (j = 0; j < 4; j++) { glm_vec3_center(углы[i], углы[i + 4], centerCorners[i]); }

  </details>

  **Реализация в заголовке:** [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:18015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18015)

  Источник: [frustum.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:18015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18015) · [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:18015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18015)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_040d92d452dccbe4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22479)

  находит углы плоскостей, которые находятся между ближней и дальней плоскостями (параллельно)

  **Форма вызова [`glm_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22479):**

  ```lm2
  math\linear\cglm\frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это будет полезно, если вы хотите разделить усеченную пирамиду, например. CSM/PSSM. Это позволит найти углы плоскостей, но вам понадобится еще одна плоскость.
  На самом деле он у вас есть, он близко, далеко или создан ранее с помощью этой функции ;)

  </details>

  **Реализация в заголовке:** [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:22469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22469)

  Источник: [frustum.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-209) · [Адаптер LMX: math.lm2:22469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22469) · [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:22469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22469)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8bc8345847424a56).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13063)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13063):**

  ```lm2
  math\linear\cglm\frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [persp_lh_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d5e6e87827a2946).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13075)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13075):**

  ```lm2
  math\linear\cglm\frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [persp_lh_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_732973e5b9786f0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18004)

  выдержки просмотра усеченных плоскостей

  **Форма вызова [`glm_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18004):**

  ```lm2
  math\linear\cglm\frustum_planes(input_m input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пространство самолетов:
  1- if m = proj: Пространство просмотра 2- if m = viewProj: Мировое пространство 3- if m = MVP: Пространство object

  Вероятно, вы хотите извлечь самолеты в мировое пространство, поэтому используйте viewProj в качестве m Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);

  Порядок извлеченных плоскостей: [левая, правая, нижняя, верхняя, ближняя, дальняя]

  </details>

  **Реализация в заголовке:** [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17997)

  Источник: [frustum.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17997) · [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17997)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_843dd914354301dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13087)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13087):**

  ```lm2
  math\linear\cglm\frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [persp_rh_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ea71e90f9c76050).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13099)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13099):**

  ```lm2
  math\linear\cglm\frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [persp_rh_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccc8316aa183c9ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16718)

  Расширить дальнее расстояние матрицы перспективной проекции

  **Форма вызова [`glm_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16718):**

  ```lm2
  math\linear\cglm\persp_move_far(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-314) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  Источник: [cam.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-314) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_341aa9f3bead5391).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16726)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16726):**

  ```lm2
  math\linear\cglm\persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-213) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  Источник: [persp_lh_no.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-213) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_82337247923c953a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16734)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью левой системы координат и пространства отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16734):**

  ```lm2
  math\linear\cglm\persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  Источник: [persp_lh_zo.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_786df3d8fe20b7d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16742)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16742):**

  ```lm2
  math\linear\cglm\persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-213) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  Источник: [persp_rh_no.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-213) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57858236b6d9a642).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16750)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glm_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16750):**

  ```lm2
  math\linear\cglm\persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  Источник: [persp_rh_zo.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-199) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7523249a534f1ad7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L13385)

  настроить матрицу перспективной проекции

  **Форма вызова [`glm_perspective`](../../docs/core_catalog/bindings/math.lm2#L13385):**

  ```lm2
  math\linear\cglm\perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-270) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  Источник: [cam.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-259) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366) · [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-270) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6545221e52f076ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13732)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла

  **Форма вызова [`glm_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13732):**

  ```lm2
  math\linear\cglm\perspective_default(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-335) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [cam.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-326) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-335) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21958ac5cf7302d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13739)

  настроить матрицу проекции бесконечной перспективы со значениями ближнего и угла по умолчанию

  **Форма вызова [`glm_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13739):**

  ```lm2
  math\linear\cglm\perspective_default_infinite(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-356) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [cam.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-347) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-356) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c2881cd2f356dcf3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13747)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и углового значения по умолчанию с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13747):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_lh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [persp_lh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3665eea07e42a83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13755)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и углового значения по умолчанию с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13755):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_lh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-203) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [persp_lh_zo.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-193) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-203) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d9b45be416e5240).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13763)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и угла по умолчанию с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13763):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_rh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [persp_rh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4417c4fae0e99283).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13771)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и угла по умолчанию с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13771):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_rh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [persp_rh_zo.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e58f8b0028d1679).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13779)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13779):**

  ```lm2
  math\linear\cglm\perspective_default_lh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [persp_lh_no.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-155) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9388c568f9f8abc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13787)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13787):**

  ```lm2
  math\linear\cglm\perspective_default_lh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [persp_lh_zo.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d72d757134efc03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13795)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13795):**

  ```lm2
  math\linear\cglm\perspective_default_rh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [persp_rh_no.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-155) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d204f949635a30b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13803)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13803):**

  ```lm2
  math\linear\cglm\perspective_default_rh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [persp_rh_zo.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aecd997912fb65e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13447)

  настроить матрицу перспективной проекции с бесконечной дальней плоскостью

  **Форма вызова [`glm_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13447):**

  ```lm2
  math\linear\cglm\perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  Источник: [cam.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430) · [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5405e15cb64c37c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13456)

  настройте матрицу проекции бесконечной перспективы с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13456):**

  ```lm2
  math\linear\cglm\perspective_infinite_lh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  Источник: [persp_lh_no.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430) · [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73e65ac9733866a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13465)

  настройте матрицу проекции бесконечной перспективы с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13465):**

  ```lm2
  math\linear\cglm\perspective_infinite_lh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  Источник: [persp_lh_zo.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430) · [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ed40277063ad9c7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13474)

  настройте матрицу проекции бесконечной перспективы с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13474):**

  ```lm2
  math\linear\cglm\perspective_infinite_rh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  Источник: [persp_rh_no.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430) · [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d143fea10dad88c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13483)

  настройте матрицу проекции бесконечной перспективы с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13483):**

  ```lm2
  math\linear\cglm\perspective_infinite_rh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  Источник: [persp_rh_zo.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430) · [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_94365d9f6fb7a044).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13395)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13395):**

  ```lm2
  math\linear\cglm\perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  Источник: [persp_lh_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366) · [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_49aa166c871b6e60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13405)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13405):**

  ```lm2
  math\linear\cglm\perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  Источник: [persp_lh_zo.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366) · [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_054e053bec04ce21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13845)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glm_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13845):**

  ```lm2
  math\linear\cglm\perspective_resize(input_aspect input_proj)
  ```

  <a id="worked-capi_6d0eec64aebcedf7"></a>
  **Пример на LMX · `glm_perspective_resize`**

  Посчитаем вызовы `perspective_resize` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math\linear\cglm\perspective_resize(aspect proj)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-378) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  Источник: [cam.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-368) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-378) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d0eec64aebcedf7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13853)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13853):**

  ```lm2
  math\linear\cglm\perspective_resize_lh_no(input_aspect input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  Источник: [persp_lh_no.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89609f84d9c19df9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13861)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glm_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13861):**

  ```lm2
  math\linear\cglm\perspective_resize_lh_zo(input_aspect input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  Источник: [persp_lh_zo.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-207) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1034e9245063997).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13869)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13869):**

  ```lm2
  math\linear\cglm\perspective_resize_rh_no(input_aspect input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  Источник: [persp_rh_no.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7da8acd62cad6f02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13877)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glm_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13877):**

  ```lm2
  math\linear\cglm\perspective_resize_rh_zo(input_aspect input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  Источник: [persp_rh_zo.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-181) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83613593b4780730).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13415)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13415):**

  ```lm2
  math\linear\cglm\perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  Источник: [persp_rh_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366) · [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ee546d476f0ac13).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13425)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13425):**

  ```lm2
  math\linear\cglm\perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  Источник: [persp_rh_zo.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366) · [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca180f438d646ab3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20356)

  **Форма вызова [`glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20356):**

  ```lm2
  math\linear\cglm\glmc_aabb_frustum(input_box input_planes)
  ```

  **Реализация C:** [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-40)

  Источник: [box.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:20349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20349) · [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-40)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d1434935fdf4747).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L13110)

  **Форма вызова [`glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L13110):**

  ```lm2
  math\linear\cglm\glmc_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-13)

  Источник: [cam.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21e5d6fb9cc03775).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22508)

  **Форма вызова [`glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22508):**

  ```lm2
  math\linear\cglm\glmc_frustum_box(input_corners input_m input_box)
  ```

  **Реализация C:** [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-31)

  Источник: [frustum.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:22492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22492) · [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb193ae2c8ca590b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22526)

  **Форма вызова [`glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22526):**

  ```lm2
  math\linear\cglm\glmc_frustum_center(input_corners input_dest)
  ```

  **Реализация C:** [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-25)

  Источник: [frustum.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:22513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22513) · [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20b00c93d452ec63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18028)

  **Форма вызова [`glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18028):**

  ```lm2
  math\linear\cglm\glmc_frustum_corners(input_invMat input_dest)
  ```

  **Реализация C:** [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-19)

  Источник: [frustum.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:18015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18015) · [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d1eb8a94189b646).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22487)

  **Форма вызова [`glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22487):**

  ```lm2
  math\linear\cglm\glmc_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  **Реализация C:** [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-37)

  Источник: [frustum.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:22469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22469) · [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3aedad845427f083).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13121)

  **Форма вызова [`glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13121):**

  ```lm2
  math\linear\cglm\glmc_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-13)

  Источник: [persp_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_565b94abe1ee9203).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13132)

  **Форма вызова [`glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13132):**

  ```lm2
  math\linear\cglm\glmc_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-13)

  Источник: [persp_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e0bfbd2524e42bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18010)

  **Форма вызова [`glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18010):**

  ```lm2
  math\linear\cglm\glmc_frustum_planes(input_m input_dest)
  ```

  **Реализация C:** [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-13)

  Источник: [frustum.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17997) · [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b0fe8249d8d779f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13143)

  **Форма вызова [`glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13143):**

  ```lm2
  math\linear\cglm\glmc_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-13)

  Источник: [persp_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9352ce7355b11ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13154)

  **Форма вызова [`glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13154):**

  ```lm2
  math\linear\cglm\glmc_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-13)

  Источник: [persp_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74a6f118eb73ad78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16687)

  **Форма вызова [`glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16687):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far(input_proj input_deltaFar)
  ```

  **Реализация C:** [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-73)

  Источник: [cam.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-60) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c7f3dc456ca6798).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16693)

  **Форма вызова [`glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16693):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  **Реализация C:** [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-45)

  Источник: [persp_lh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43bb165b36a58555).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16699)

  **Форма вызова [`glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16699):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  **Реализация C:** [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-45)

  Источник: [persp_lh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af974bfdf6ab58fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16705)

  **Форма вызова [`glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16705):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  **Реализация C:** [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-45)

  Источник: [persp_rh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5e80dd7424d2beb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16711)

  **Форма вызова [`glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16711):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  **Реализация C:** [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-45)

  Источник: [persp_rh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:16681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16681) · [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5f3c11f75926e3c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L13375)

  **Форма вызова [`glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L13375):**

  ```lm2
  math\linear\cglm\glmc_perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-61)

  Источник: [cam.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13366) · [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8d19838f95bdd8a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13684)

  **Форма вызова [`glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13684):**

  ```lm2
  math\linear\cglm\glmc_perspective_default(input_aspect input_dest)
  ```

  **Реализация C:** [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-79)

  Источник: [cam.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c075122a5ff90537).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13690)

  **Форма вызова [`glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13690):**

  ```lm2
  math\linear\cglm\glmc_perspective_default_infinite(input_aspect input_dest)
  ```

  **Реализация C:** [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-85)

  Источник: [cam.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a836ccf83eaf6ae7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13438)

  **Форма вызова [`glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13438):**

  ```lm2
  math\linear\cglm\glmc_perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация C:** [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-67)

  Источник: [cam.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:13430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13430) · [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23a5f3376205c037).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13335)

  **Форма вызова [`glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13335):**

  ```lm2
  math\linear\cglm\glmc_perspective_lh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **Реализация C:** [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-25)

  Источник: [persp_lh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:13326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13326) · [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c939b1fffdb1da6c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13344)

  **Форма вызова [`glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13344):**

  ```lm2
  math\linear\cglm\glmc_perspective_lh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **Реализация C:** [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-25)

  Источник: [persp_lh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:13326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13326) · [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d9a3cf530912be4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13813)

  **Форма вызова [`glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13813):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize(input_aspect input_proj)
  ```

  **Реализация C:** [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-91)

  Источник: [cam.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6551063848a7864a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13819)

  **Форма вызова [`glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13819):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_lh_no(input_aspect input_proj)
  ```

  **Реализация C:** [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-39)

  Источник: [persp_lh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23dc688da3bf2d85).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13825)

  **Форма вызова [`glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13825):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_lh_zo(input_aspect input_proj)
  ```

  **Реализация C:** [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-39)

  Источник: [persp_lh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2b8ae8269146b1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13831)

  **Форма вызова [`glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13831):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_rh_no(input_aspect input_proj)
  ```

  **Реализация C:** [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-39)

  Источник: [persp_rh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4091aee1139b1845).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13837)

  **Форма вызова [`glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13837):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_rh_zo(input_aspect input_proj)
  ```

  **Реализация C:** [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-39)

  Источник: [persp_rh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13807) · [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da1fdcdfca82ffd8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13353)

  **Форма вызова [`glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13353):**

  ```lm2
  math\linear\cglm\glmc_perspective_rh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **Реализация C:** [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-25)

  Источник: [persp_rh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:13326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13326) · [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_586cc202f9483802).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13362)

  **Форма вызова [`glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13362):**

  ```lm2
  math\linear\cglm\glmc_perspective_rh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **Реализация C:** [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-25)

  Источник: [persp_rh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:13326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13326) · [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5907e27f721f8ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21986)

  **Форма вызова [`glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21986):**

  ```lm2
  math\linear\cglm\glms_aabb_frustum(input_box input_planes)
  ```

  **Реализация в заголовке:** [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:21979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21979)

  Источник: [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:21979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21979) · [box.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:21979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21979)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9b1b178308c52be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9142)

  настроить матрицу перспективной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9142):**

  ```lm2
  math\linear\cglm\glms_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  Источник: [cam.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-87) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130) · [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70ef43710c4afb94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23089)

  находит ограничивающую рамку усеченной пирамиды относительно заданной матрицы, например. Посмотреть коврик

  **Форма вызова [`glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23089):**

  ```lm2
  math\linear\cglm\glms_frustum_box(input_corners input_m input_box)
  ```

  **Реализация в заголовке:** [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:23080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23080)

  Источник: [frustum.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:23080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23080) · [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:23080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23080)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5e8369de12f5563).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L28431)

  находит усеченный центр обзора

  **Результат:** просмотреть центр пирамиды

  **Форма вызова [`glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L28431):**

  ```lm2
  math\linear\cglm\glms_frustum_center(input_corners)
  ```

  **Реализация в заголовке:** [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:28424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28424)

  Источник: [frustum.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:28424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28424) · [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:28424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28424)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c13fd489f70fa7ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19018)

  извлекает углы усеченного конуса просмотра, используя координаты пространства отсечения

  **Форма вызова [`glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19018):**

  ```lm2
  math\linear\cglm\glms_frustum_corners(input_invMat input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пространство углов:
  1- if m = invViewProj: Мировое пространство 2- if m = invMVP: Пространство object

  Вероятно, вы хотите извлечь углы в мировом пространстве, поэтому используйте invViewProj Computing invViewProj:
  glm_mat4_mul(proj, view, viewProj);
  ...
  glm_mat4_inv(viewProj, invViewProj);

  . Если у вас есть ближняя координата по index i, вы можете получить ее дальнюю координату с помощью i + 4.

  Найдите координаты центра:
  for (j = 0; j < 4; j++) { glm_vec3_center(углы[i], углы[i + 4], centerCorners[i]); }

  </details>

  **Реализация в заголовке:** [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:19011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19011)

  Источник: [frustum.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:19011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19011) · [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:19011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19011)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a883246a5ceed9e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23075)

  находит углы плоскостей, которые находятся между ближней и дальней плоскостями (параллельно)

  **Форма вызова [`glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23075):**

  ```lm2
  math\linear\cglm\glms_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это будет полезно, если вы хотите разделить усеченную пирамиду, например. CSM/PSSM. Это позволит найти углы плоскостей, но вам понадобится еще одна плоскость.
  На самом деле он у вас есть, он близко, далеко или создан ранее с помощью этой функции ;)

  </details>

  **Реализация в заголовке:** [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:23065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23065)

  Источник: [frustum.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:23065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23065) · [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:23065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23065)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5fb8b52c6b80ec4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9154)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9154):**

  ```lm2
  math\linear\cglm\glms_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  Источник: [persp_lh_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130) · [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0703fb1afd4bef5d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9166)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9166):**

  ```lm2
  math\linear\cglm\glms_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  Источник: [persp_lh_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130) · [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb19ab6edb74ad22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19006)

  выдержки просмотра усеченных плоскостей

  **Форма вызова [`glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19006):**

  ```lm2
  math\linear\cglm\glms_frustum_planes(input_m input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пространство самолетов:
  1- if m = proj: Пространство просмотра 2- if m = viewProj: Мировое пространство 3- if m = MVP: Пространство object

  Вероятно, вы хотите извлечь самолеты в мировое пространство, поэтому используйте viewProj в качестве m Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);

  Порядок извлеченных плоскостей: [левая, правая, нижняя, верхняя, ближняя, дальняя]

  </details>

  **Реализация в заголовке:** [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:18999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18999)

  Источник: [frustum.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:18999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18999) · [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:18999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18999)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7718980b9df1594).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9178)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9178):**

  ```lm2
  math\linear\cglm\glms_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  Источник: [persp_rh_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130) · [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a3d00913285be91b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9190)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9190):**

  ```lm2
  math\linear\cglm\glms_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  Источник: [persp_rh_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130) · [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d48281b6565743f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |
| `dest` | Матрица вида 4 × 4; `glms_*` возвращает её значением. |

- [`math\linear\look`](../../docs/core_catalog/bindings/math.lm2#L21447)

  настроить матрицу просмотра

  **Форма вызова [`glm_look`](../../docs/core_catalog/bindings/math.lm2#L21447):**

  ```lm2
  math\linear\cglm\look(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-422) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  Источник: [cam.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-406) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-422) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_143b6e3b871d6874).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21238)

  настроить матрицу просмотра

  **Форма вызова [`glm_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21238):**

  ```lm2
  math\linear\cglm\look_anyup(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-442) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  Источник: [cam.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-442) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c24f6d3f84eb2e76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L21246)

  настроить матрицу вида с левой системой координат

  **Форма вызова [`glm_look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L21246):**

  ```lm2
  math\linear\cglm\look_anyup_lh(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  Источник: [view_lh.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f0bfdf25e20b6b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21254)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21254):**

  ```lm2
  math\linear\cglm\look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  Источник: [view_lh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09a766f66a79c2e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21262)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21262):**

  ```lm2
  math\linear\cglm\look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  Источник: [view_lh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1db759747636a7f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L21270)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L21270):**

  ```lm2
  math\linear\cglm\look_anyup_rh(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  Источник: [view_rh.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea568fd1da798fc4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21278)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21278):**

  ```lm2
  math\linear\cglm\look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  Источник: [view_rh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e578a5e77699de8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21286)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21286):**

  ```lm2
  math\linear\cglm\look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  Источник: [view_rh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c68e72dab62c27f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L21456)

  настроить матрицу вида с левой системой координат

  **Форма вызова [`glm_look_lh`](../../docs/core_catalog/bindings/math.lm2#L21456):**

  ```lm2
  math\linear\cglm\look_lh(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  Источник: [view_lh.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5c63caa89b960aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21465)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21465):**

  ```lm2
  math\linear\cglm\look_lh_no(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  Источник: [view_lh_no.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_781bfdfa89f2c657).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21474)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21474):**

  ```lm2
  math\linear\cglm\look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  Источник: [view_lh_zo.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_802a759ec5efc149).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L21483)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh`](../../docs/core_catalog/bindings/math.lm2#L21483):**

  ```lm2
  math\linear\cglm\look_rh(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  Источник: [view_rh.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_837a7a3aec28d131).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21492)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21492):**

  ```lm2
  math\linear\cglm\look_rh_no(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  Источник: [view_rh_no.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2408e30269957c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21501)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21501):**

  ```lm2
  math\linear\cglm\look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  Источник: [view_rh_zo.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_653f8af12894127f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L21340)

  настроить матрицу просмотра

  **Форма вызова [`glm_lookat`](../../docs/core_catalog/bindings/math.lm2#L21340):**

  ```lm2
  math\linear\cglm\lookat(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-398) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  Источник: [cam.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-385) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-398) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73e353c65a8ffad8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L21349)

  настроить матрицу просмотра (LH)

  **Форма вызова [`glm_lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L21349):**

  ```lm2
  math\linear\cglm\lookat_lh(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  Источник: [view_lh.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_588a485cda61ad51).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21358)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21358):**

  ```lm2
  math\linear\cglm\lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  Источник: [view_lh_no.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d121436b3fddbc2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21367)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21367):**

  ```lm2
  math\linear\cglm\lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  Источник: [view_lh_zo.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb4e7fa9a291053e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L21376)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L21376):**

  ```lm2
  math\linear\cglm\lookat_rh(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  Источник: [view_rh.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18d43807e6bf64ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21385)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21385):**

  ```lm2
  math\linear\cglm\lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  Источник: [view_rh_no.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba07661e487cf470).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21394)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21394):**

  ```lm2
  math\linear\cglm\lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  Источник: [view_rh_zo.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b204c305db6f0a0a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L21406)

  **Форма вызова [`glmc_look`](../../docs/core_catalog/bindings/math.lm2#L21406):**

  ```lm2
  math\linear\cglm\glmc_look(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-103)

  Источник: [cam.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6968ac60d5b0b277).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21202)

  **Форма вызова [`glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21202):**

  ```lm2
  math\linear\cglm\glmc_look_anyup(input_eye input_dir input_dest)
  ```

  **Реализация C:** [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-109)

  Источник: [cam.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_600e6c49981e119b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21209)

  **Форма вызова [`glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21209):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  **Реализация C:** [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-25)

  Источник: [view_lh_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cca73733ddac50e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21216)

  **Форма вызова [`glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21216):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  **Реализация C:** [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-25)

  Источник: [view_lh_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_367446c17ecc476b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21223)

  **Форма вызова [`glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21223):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  **Реализация C:** [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-25)

  Источник: [view_rh_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f6bd05e51de4292).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21230)

  **Форма вызова [`glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21230):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  **Реализация C:** [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-25)

  Источник: [view_rh_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:21195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21195) · [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f78ab03131db3966).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21414)

  **Форма вызова [`glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21414):**

  ```lm2
  math\linear\cglm\glmc_look_lh_no(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-19)

  Источник: [view_lh_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da0f9b97139da85c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21422)

  **Форма вызова [`glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21422):**

  ```lm2
  math\linear\cglm\glmc_look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-19)

  Источник: [view_lh_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72722057c5b7d249).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21430)

  **Форма вызова [`glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21430):**

  ```lm2
  math\linear\cglm\glmc_look_rh_no(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-19)

  Источник: [view_rh_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd36f3e349ed7d1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21438)

  **Форма вызова [`glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21438):**

  ```lm2
  math\linear\cglm\glmc_look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-19)

  Источник: [view_rh_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:21398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21398) · [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_634c47414b38d259).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L21299)

  **Форма вызова [`glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L21299):**

  ```lm2
  math\linear\cglm\glmc_lookat(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-97)

  Источник: [cam.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-76) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_44c30dcec7fa4334).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21307)

  **Форма вызова [`glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21307):**

  ```lm2
  math\linear\cglm\glmc_lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-13)

  Источник: [view_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f49562e06c2c4fe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21315)

  **Форма вызова [`glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21315):**

  ```lm2
  math\linear\cglm\glmc_lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-13)

  Источник: [view_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5289f6191f985b67).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21323)

  **Форма вызова [`glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21323):**

  ```lm2
  math\linear\cglm\glmc_lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-13)

  Источник: [view_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db91dabb6efacddc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21331)

  **Форма вызова [`glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21331):**

  ```lm2
  math\linear\cglm\glmc_lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-13)

  Источник: [view_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21291) · [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3dbb93641c527afc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L26818)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_look`](../../docs/core_catalog/bindings/math.lm2#L26818):**

  ```lm2
  math\linear\cglm\glms_look(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-387) · [Адаптер LMX: math.lm2:26809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26809)

  Источник: [cam.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:26809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26809) · [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-387) · [Адаптер LMX: math.lm2:26809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26809)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07414bc65cd43974).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L26773)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L26773):**

  ```lm2
  math\linear\cglm\glms_look_anyup(input_eye input_dir)
  ```

  <a id="worked-capi_496b58c06f33d745"></a>
  **Пример на LMX · `glms_look_anyup`**

  Соберём входные данные для `glms_look_anyup` в одном описании метода.

  ```lm2
  ReadGlmsLookAnyup:
      eye :math\linear\cglm\vec3s
      dir :math\linear\cglm\vec3s
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_look_anyup(eye dir)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-411) · [Адаптер LMX: math.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26765)

  Источник: [cam.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-399) · [Адаптер LMX: math.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26765) · [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-411) · [Адаптер LMX: math.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26765)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_496b58c06f33d745).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26781)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26781):**

  ```lm2
  math\linear\cglm\glms_look_anyup_lh_no(input_eye input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26765)

  Источник: [view_lh_no.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26765) · [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26765)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7f81fefb2b08de83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |
| `dest` | Матрица или массив результата; `glms_*` возвращает соответствующую структуру значением. |

- [`math\linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L13221)

  настроить матрицу ортогональной проекции

  **Форма вызова [`glm_ortho`](../../docs/core_catalog/bindings/math.lm2#L13221):**

  ```lm2
  math\linear\cglm\ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [cam.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b39551fd5d29e222).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20238)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20238):**

  ```lm2
  math\linear\cglm\ortho_aabb(input_box input_dest)
  ```

  <a id="worked-capi_dd6c4c6d3981d09f"></a>
  **Пример на LMX · `glm_ortho_aabb`**

  Посчитаем вызовы `ortho_aabb` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math\linear\cglm\ortho_aabb(box dest)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-160) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  Источник: [cam.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-160) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd6c4c6d3981d09f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20246)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20246):**

  ```lm2
  math\linear\cglm\ortho_aabb_lh_no(input_box input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  Источник: [ortho_lh_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5b660e4528b0ac3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20254)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20254):**

  ```lm2
  math\linear\cglm\ortho_aabb_lh_zo(input_box input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  Источник: [ortho_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4354c1ea6db8bec1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20116)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20116):**

  ```lm2
  math\linear\cglm\ortho_aabb_p(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [cam.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-172) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_362a3f5cf47f9eaa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20125)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20125):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [ortho_lh_no.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7abc0eb6f8d9fb2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20134)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20134):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2289b34170d58b99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20143)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20143):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [ortho_rh_no.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d144793966157c1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20152)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20152):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [ortho_rh_zo.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9de26043316ed8d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20160)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20160):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [cam.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6455a65d31d421de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20169)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20169):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [ortho_lh_no.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b91b78e35cc0f73).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20178)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20178):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [ortho_lh_zo.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_332e344bc3bd6db9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20187)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20187):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [ortho_rh_no.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c0591b5b1a14e2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20196)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20196):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  Источник: [ortho_rh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c2a12d64802b6907).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20262)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20262):**

  ```lm2
  math\linear\cglm\ortho_aabb_rh_no(input_box input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  Источник: [ortho_rh_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6002f4ffd13a935).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20270)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20270):**

  ```lm2
  math\linear\cglm\ortho_aabb_rh_zo(input_box input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  Источник: [ortho_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dfea6b562c78cb49).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13697)

  настроить матрицу ортогональной проекции единицы

  **Форма вызова [`glm_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13697):**

  ```lm2
  math\linear\cglm\ortho_default(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [cam.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_398c3c0a19c42acb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13704)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13704):**

  ```lm2
  math\linear\cglm\ortho_default_lh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [ortho_lh_no.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0030ee2354a3908).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13711)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13711):**

  ```lm2
  math\linear\cglm\ortho_default_lh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [ortho_lh_zo.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6caf355f8b303a9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13718)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13718):**

  ```lm2
  math\linear\cglm\ortho_default_rh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [ortho_rh_no.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb38259a4baf81b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13725)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13725):**

  ```lm2
  math\linear\cglm\ortho_default_rh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  Источник: [ortho_rh_zo.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18157cec2885afea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13531)

  настроить матрицу ортогональной проекции с заданным размером CUBE

  **Форма вызова [`glm_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13531):**

  ```lm2
  math\linear\cglm\ortho_default_s(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  Источник: [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fcf1c674d7643860).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13540)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13540):**

  ```lm2
  math\linear\cglm\ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  Источник: [ortho_lh_no.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee0b53723ba8be75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13549)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13549):**

  ```lm2
  math\linear\cglm\ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-156) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  Источник: [ortho_lh_zo.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-156) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e36aa5ac0949e0f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13558)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13558):**

  ```lm2
  math\linear\cglm\ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  Источник: [ortho_rh_no.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3942e680a2a82936).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13567)

  настроить матрицу ортогональной проекции заданного размера CUBE с правой системой координат и пространством отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13567):**

  ```lm2
  math\linear\cglm\ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-160) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  Источник: [ortho_rh_zo.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-160) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7865244db599d184).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13233)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13233):**

  ```lm2
  math\linear\cglm\ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [ortho_lh_no.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d1e64bdacfd85349).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13245)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13245):**

  ```lm2
  math\linear\cglm\ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [ortho_lh_zo.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d20aa1234c0e7c36).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13257)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13257):**

  ```lm2
  math\linear\cglm\ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [ortho_rh_no.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63e8c639f9c78759).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13269)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13269):**

  ```lm2
  math\linear\cglm\ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  Источник: [ortho_rh_zo.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c1d03ef3b0252b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L13165)

  **Форма вызова [`glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L13165):**

  ```lm2
  math\linear\cglm\glmc_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-22)

  Источник: [cam.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5661efce0a541f12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20207)

  **Форма вызова [`glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20207):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb(input_box input_dest)
  ```

  **Реализация C:** [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-31)

  Источник: [cam.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99fa5debef67fb7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20213)

  **Форма вызова [`glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20213):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_lh_no(input_box input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-25)

  Источник: [ortho_lh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10e0b028afc7c95f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20219)

  **Форма вызова [`glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20219):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_lh_zo(input_box input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-25)

  Источник: [ortho_lh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0de83c181141776d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20045)

  **Форма вызова [`glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20045):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p(input_box input_padding input_dest)
  ```

  **Реализация C:** [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-37)

  Источник: [cam.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a4031173da9ebb4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20052)

  **Форма вызова [`glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20052):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-31)

  Источник: [ortho_lh_no.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46f7dd0b8921425b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20059)

  **Форма вызова [`glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20059):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-31)

  Источник: [ortho_lh_zo.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76eca5cd1f2fc542).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20066)

  **Форма вызова [`glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20066):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-31)

  Источник: [ortho_rh_no.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_848377dbb7783d7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20073)

  **Форма вызова [`glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20073):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-31)

  Источник: [ortho_rh_zo.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5d1c41b4bc51b16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20080)

  **Форма вызова [`glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20080):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz(input_box input_padding input_dest)
  ```

  **Реализация C:** [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-43)

  Источник: [cam.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9895cedc6e4a39b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20087)

  **Форма вызова [`glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20087):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-37)

  Источник: [ortho_lh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8859388d32f78d58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20094)

  **Форма вызова [`glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20094):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-37)

  Источник: [ortho_lh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d871ae2ba476223c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20101)

  **Форма вызова [`glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20101):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-37)

  Источник: [ortho_rh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6fb27d5fd368371a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20108)

  **Форма вызова [`glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20108):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-37)

  Источник: [ortho_rh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:20037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20037) · [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6effd72bdbdc149).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20225)

  **Форма вызова [`glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20225):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_rh_no(input_box input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-25)

  Источник: [ortho_rh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0aa1247ddbac458f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20231)

  **Форма вызова [`glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20231):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_rh_zo(input_box input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-25)

  Источник: [ortho_rh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:20201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20201) · [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_155349e974cc0eb6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13654)

  **Форма вызова [`glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13654):**

  ```lm2
  math\linear\cglm\glmc_ortho_default(input_aspect input_dest)
  ```

  **Реализация C:** [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-49)

  Источник: [cam.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e21b9a85d921a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13660)

  **Форма вызова [`glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13660):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_lh_no(input_aspect input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-43)

  Источник: [ortho_lh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fba5ab4663cc4efb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13666)

  **Форма вызова [`glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13666):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_lh_zo(input_aspect input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-43)

  Источник: [ortho_lh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d031319db660fdfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13672)

  **Форма вызова [`glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13672):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_rh_no(input_aspect input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-43)

  Источник: [ortho_rh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a1a1ca4d0b3fef3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13678)

  **Форма вызова [`glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13678):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_rh_zo(input_aspect input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-43)

  Источник: [ortho_rh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13648) · [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58b9c77814fbbfd9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13495)

  **Форма вызова [`glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13495):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s(input_aspect input_size input_dest)
  ```

  **Реализация C:** [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-55)

  Источник: [cam.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a3fc657ece46677).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13502)

  **Форма вызова [`glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13502):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-49)

  Источник: [ortho_lh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ff6e62a7d268c0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13509)

  **Форма вызова [`glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13509):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-49)

  Источник: [ortho_lh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c45bc05c0b5f5ee8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13516)

  **Форма вызова [`glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13516):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-49)

  Источник: [ortho_rh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b02f84a54d9389a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13523)

  **Форма вызова [`glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13523):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-49)

  Источник: [ortho_rh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:13488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13488) · [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1eec311aef6ee01).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13176)

  **Форма вызова [`glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13176):**

  ```lm2
  math\linear\cglm\glmc_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-13)

  Источник: [ortho_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5cadf38f3ab236f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13187)

  **Форма вызова [`glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13187):**

  ```lm2
  math\linear\cglm\glmc_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-13)

  Источник: [ortho_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f829ca7f5194739d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13198)

  **Форма вызова [`glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13198):**

  ```lm2
  math\linear\cglm\glmc_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-13)

  Источник: [ortho_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fc2c14391ee74ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13209)

  **Форма вызова [`glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13209):**

  ```lm2
  math\linear\cglm\glmc_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-13)

  Источник: [ortho_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13039) · [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf4fd96372c3436).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math\linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12450)

  возвращает соотношение сторон перспективной проекции

  **Форма вызова [`glm_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12450):**

  ```lm2
  math\linear\cglm\persp_aspect(input_proj)
  ```

  **Реализация в заголовке:** [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0369d40ebb0d315e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12456)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12456):**

  ```lm2
  math\linear\cglm\persp_aspect_lh_no(input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-438) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp_lh_no.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-438) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_485817b3aa1cd6b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12462)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12462):**

  ```lm2
  math\linear\cglm\persp_aspect_lh_zo(input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-431) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp_lh_zo.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-423) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-431) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_210cfbe50f1085d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12468)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12468):**

  ```lm2
  math\linear\cglm\persp_aspect_rh_no(input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-438) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp_rh_no.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-438) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4f48a03e3a691572).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12474)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12474):**

  ```lm2
  math\linear\cglm\persp_aspect_rh_zo(input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-433) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp_rh_zo.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-425) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-433) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85224c115c413598).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17388)

  разлагает усеченные значения перспективной проекции.

  **Форма вызова [`glm_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17388):**

  ```lm2
  math\linear\cglm\persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-463) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  Источник: [cam.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-450) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-463) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_375428a1a55411f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16967)

  разлагает далеко значение перспективной проекции.

  **Форма вызова [`glm_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16967):**

  ```lm2
  math\linear\cglm\persp_decomp_far(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-577) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  Источник: [cam.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-569) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-577) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd28a26fb552c99c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16974)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16974):**

  ```lm2
  math\linear\cglm\persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-372) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  Источник: [persp_lh_no.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-362) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-372) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_809bb97a291834de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16982)

  разлагает дальнее значение перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16982):**

  ```lm2
  math\linear\cglm\persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-365) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  Источник: [persp_lh_zo.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-355) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-365) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ced23dc5159e2ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16989)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16989):**

  ```lm2
  math\linear\cglm\persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-372) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  Источник: [persp_rh_no.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-362) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-372) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_742becf391f2261a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16997)

  разлагает дальнее значение перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16997):**

  ```lm2
  math\linear\cglm\persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  Источник: [persp_rh_zo.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-357) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b582a6b3686268c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17401)

  разлагает значения усеченной пирамиды перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17401):**

  ```lm2
  math\linear\cglm\persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  Источник: [persp_lh_no.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac9cd5869eb054e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17414)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17414):**

  ```lm2
  math\linear\cglm\persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  Источник: [persp_lh_zo.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-224) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f44a5b57f8ee4c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17038)

  разлагается вблизи значения перспективной проекции.

  **Форма вызова [`glm_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17038):**

  ```lm2
  math\linear\cglm\persp_decomp_near(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-597) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  Источник: [cam.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-589) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-597) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8920397baa7eca7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17045)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17045):**

  ```lm2
  math\linear\cglm\persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  Источник: [persp_lh_no.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76989286f05c7ca7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17053)

  разлагает ближайшее значение перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17053):**

  ```lm2
  math\linear\cglm\persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-379) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  Источник: [persp_lh_zo.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-369) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-379) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_922e119386ef4fad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17060)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17060):**

  ```lm2
  math\linear\cglm\persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  Источник: [persp_rh_no.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf8030afa76202cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17068)

  разлагает ближайшее значение перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17068):**

  ```lm2
  math\linear\cglm\persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-381) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  Источник: [persp_rh_zo.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-381) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5187fb000d2bb2c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17427)

  разлагает значения усеченной пирамиды перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17427):**

  ```lm2
  math\linear\cglm\persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  Источник: [persp_rh_no.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ee70d3c6c1ac3e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17440)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17440):**

  ```lm2
  math\linear\cglm\persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  Источник: [persp_rh_zo.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-224) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62951facf50a1a72).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17116)

  разлагает левые и правые значения перспективной проекции. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17116):**

  ```lm2
  math\linear\cglm\persp_decomp_x(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-509) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  Источник: [cam.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-499) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-509) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f59c698f52d76d37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17125)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17125):**

  ```lm2
  math\linear\cglm\persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  Источник: [persp_lh_no.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d74dff2aca5b2223).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17133)

  разлагает левые и правые значения перспективной проекции (ZO). x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17133):**

  ```lm2
  math\linear\cglm\persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  Источник: [persp_lh_zo.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f9728b1acac1658).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17142)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17142):**

  ```lm2
  math\linear\cglm\persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  Источник: [persp_rh_no.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b69424bfd742bcdb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17150)

  разлагает левые и правые значения перспективной проекции (ZO). x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17150):**

  ```lm2
  math\linear\cglm\persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  Источник: [persp_rh_zo.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e40fa2e0a4374f6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17280)

  разлагает верхние и нижние значения перспективной проекции. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17280):**

  ```lm2
  math\linear\cglm\persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-533) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  Источник: [cam.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-523) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-533) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b053727468b81b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17289)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17289):**

  ```lm2
  math\linear\cglm\persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  Источник: [persp_lh_no.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a26a4420a5d79d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17298)

  разлагает верхние и нижние значения перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17298):**

  ```lm2
  math\linear\cglm\persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-318) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  Источник: [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-318) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2264562e13001527).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17307)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17307):**

  ```lm2
  math\linear\cglm\persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  Источник: [persp_rh_no.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b79daab582a304d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17316)

  разлагает верхние и нижние значения перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17316):**

  ```lm2
  math\linear\cglm\persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  Источник: [persp_rh_zo.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e6c05be71ac3a5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17197)

  разлагает ближние и дальние значения перспективной проекции. z означает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17197):**

  ```lm2
  math\linear\cglm\persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-557) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  Источник: [cam.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-547) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-557) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01f4877c4b967757).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17206)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17206):**

  ```lm2
  math\linear\cglm\persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-350) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  Источник: [persp_lh_no.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-338) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-350) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ba10b23158103b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17215)

  разлагает ближние и дальние значения перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17215):**

  ```lm2
  math\linear\cglm\persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-343) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  Источник: [persp_lh_zo.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-331) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-343) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b964ce83fafe020).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17224)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17224):**

  ```lm2
  math\linear\cglm\persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-350) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  Источник: [persp_rh_no.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-338) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-350) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2bc57f4d11723206).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17233)

  разлагает ближние и дальние значения перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17233):**

  ```lm2
  math\linear\cglm\persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-345) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  Источник: [persp_rh_zo.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-345) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_073ccc7a9c527c90).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16792)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16792):**

  ```lm2
  math\linear\cglm\persp_decompv(input_proj input_dest)
  ```

  **Реализация в заголовке:** [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-487) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  Источник: [cam.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-478) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-487) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5492bf7b5717afdd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16800)

  разлагает значения усеченной пирамиды перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16800):**

  ```lm2
  math\linear\cglm\persp_decompv_lh_no(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  Источник: [persp_lh_no.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-270) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ae1dcc7e21b95ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16808)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16808):**

  ```lm2
  math\linear\cglm\persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  Источник: [persp_lh_zo.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_398ae00b3a4633a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16816)

  разлагает значения усеченной пирамиды перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16816):**

  ```lm2
  math\linear\cglm\persp_decompv_rh_no(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  Источник: [persp_rh_no.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-270) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eeabcc36ea8c5b8a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16824)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16824):**

  ```lm2
  math\linear\cglm\persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  Источник: [persp_rh_zo.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99f1ee088b44d589).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12480)

  возвращает угол field зрения по оси Y (в радианах)

  **Форма вызова [`glm_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12480):**

  ```lm2
  math\linear\cglm\persp_fovy(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f24841ef5aaf1b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12487)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12487):**

  ```lm2
  math\linear\cglm\persp_fovy_lh_no(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-426) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp_lh_no.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-415) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-426) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_386d98dda3b42c53).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12494)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12494):**

  ```lm2
  math\linear\cglm\persp_fovy_lh_zo(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-419) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp_lh_zo.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-408) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-419) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2d24c4abe3000bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12501)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12501):**

  ```lm2
  math\linear\cglm\persp_fovy_rh_no(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-426) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp_rh_no.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-415) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-426) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6c328f50e3318fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12508)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12508):**

  ```lm2
  math\linear\cglm\persp_fovy_rh_zo(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-421) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  Источник: [persp_rh_zo.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-421) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74f34930d9aae3f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17570)

  возвращает размеры ближней и дальней плоскостей перспективной проекции

  **Форма вызова [`glm_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17570):**

  ```lm2
  math\linear\cglm\persp_sizes(input_proj input_fovy input_dest)
  ```

  <a id="worked-capi_c714d345ca6470db"></a>
  **Пример на LMX · `glm_persp_sizes`**

  Посчитаем вызовы `persp_sizes` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math\linear\cglm\persp_sizes(proj fovy dest)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-618) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  Источник: [cam.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-609) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-618) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c714d345ca6470db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17579)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17579):**

  ```lm2
  math\linear\cglm\persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-401) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  Источник: [persp_lh_no.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-390) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-401) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c6632b28d3138d4b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17588)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17588):**

  ```lm2
  math\linear\cglm\persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-394) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  Источник: [persp_lh_zo.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-383) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-394) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85b979a5cdb27c17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17597)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17597):**

  ```lm2
  math\linear\cglm\persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-401) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  Источник: [persp_rh_no.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-390) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-401) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c19e6f1dfbff8ca7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17606)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17606):**

  ```lm2
  math\linear\cglm\persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-396) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  Источник: [persp_rh_zo.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-385) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-396) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6c8e025850d8495).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12399)

  **Форма вызова [`glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12399):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect(input_proj)
  ```

  **Реализация C:** [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-175)

  Источник: [cam.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa7ad9cee9b78bcc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12404)

  **Форма вызова [`glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12404):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_lh_no(input_proj)
  ```

  **Реализация C:** [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-114)

  Источник: [persp_lh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5ca87aa9e75aca9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12409)

  **Форма вызова [`glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12409):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_lh_zo(input_proj)
  ```

  **Реализация C:** [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-114)

  Источник: [persp_lh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee80db376f5c22e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12414)

  **Форма вызова [`glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12414):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_rh_no(input_proj)
  ```

  **Реализация C:** [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-114)

  Источник: [persp_rh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62ddf01de14f30e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12419)

  **Форма вызова [`glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12419):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_rh_zo(input_proj)
  ```

  **Реализация C:** [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-114)

  Источник: [persp_rh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f3d0dc8df28942f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17332)

  **Форма вызова [`glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17332):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-115)

  Источник: [cam.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6cb8d53e5a06e3a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16936)

  **Форма вызова [`glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16936):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far(input_proj input_farZ)
  ```

  **Реализация C:** [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-157)

  Источник: [cam.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b192a63460cdabe6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16942)

  **Форма вызова [`glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16942):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Реализация C:** [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-90)

  Источник: [persp_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b2735501018fcfd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16948)

  **Форма вызова [`glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16948):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Реализация C:** [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-90)

  Источник: [persp_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af08a9f8fddc6822).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16954)

  **Форма вызова [`glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16954):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Реализация C:** [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-90)

  Источник: [persp_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87f2a9faa1c3b698).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16960)

  **Форма вызова [`glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16960):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Реализация C:** [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-90)

  Источник: [persp_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:16930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16930) · [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee943502e2167a17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17343)

  **Форма вызова [`glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17343):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-51)

  Источник: [persp_lh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58d785af761b6ee1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17354)

  **Форма вызова [`glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17354):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-51)

  Источник: [persp_lh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58263120bfdcdeb9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17007)

  **Форма вызова [`glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17007):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near(input_proj input_nearZ)
  ```

  **Реализация C:** [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-163)

  Источник: [cam.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96f0ae5df0396c7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17013)

  **Форма вызова [`glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17013):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Реализация C:** [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-96)

  Источник: [persp_lh_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6417a1a299655a5d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17019)

  **Форма вызова [`glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17019):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Реализация C:** [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-96)

  Источник: [persp_lh_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_797536470fae2a0e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17025)

  **Форма вызова [`glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17025):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Реализация C:** [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-96)

  Источник: [persp_rh_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a07f1b5bb09b2f37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17031)

  **Форма вызова [`glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17031):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Реализация C:** [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-96)

  Источник: [persp_rh_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:17001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17001) · [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a6caad036a6391f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17365)

  **Форма вызова [`glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17365):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-51)

  Источник: [persp_rh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d83be62c5e94f65).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17376)

  **Форма вызова [`glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17376):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-51)

  Источник: [persp_rh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:17321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17321) · [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33d8efaaba85e9a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17080)

  **Форма вызова [`glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17080):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x(input_proj input_left input_right)
  ```

  **Реализация C:** [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-133)

  Источник: [cam.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d3d1aa3769bb286f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17087)

  **Форма вызова [`glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17087):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Реализация C:** [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-66)

  Источник: [persp_lh_no.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_268cf4ae4a00572d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17094)

  **Форма вызова [`glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17094):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Реализация C:** [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-66)

  Источник: [persp_lh_zo.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2c25b736358b783).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17101)

  **Форма вызова [`glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17101):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Реализация C:** [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-66)

  Источник: [persp_rh_no.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f4ea809623282189).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17108)

  **Форма вызова [`glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17108):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Реализация C:** [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-66)

  Источник: [persp_rh_zo.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:17073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17073) · [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cba00fcb1c58fada).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17244)

  **Форма вызова [`glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17244):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Реализация C:** [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-141)

  Источник: [cam.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-141)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06f06110195b8425).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17251)

  **Форма вызова [`glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17251):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Реализация C:** [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-74)

  Источник: [persp_lh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9abdb0fa3b82985a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17258)

  **Форма вызова [`glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17258):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Реализация C:** [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-74)

  Источник: [persp_lh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8e05ab67a344204).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17265)

  **Форма вызова [`glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17265):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Реализация C:** [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-74)

  Источник: [persp_rh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28d50dabc324742c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17272)

  **Форма вызова [`glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17272):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Реализация C:** [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-74)

  Источник: [persp_rh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:17237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17237) · [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_407a303446be4c44).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17161)

  **Форма вызова [`glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17161):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-149)

  Источник: [cam.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3f6597dfdec7c87b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17168)

  **Форма вызова [`glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17168):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-82)

  Источник: [persp_lh_no.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_106087bb9c42b7ee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17175)

  **Форма вызова [`glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17175):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-82)

  Источник: [persp_lh_zo.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5421415b49d247c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17182)

  **Форма вызова [`glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17182):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-82)

  Источник: [persp_rh_no.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c9af5c2f93812d34).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17189)

  **Форма вызова [`glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17189):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-82)

  Источник: [persp_rh_zo.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17154) · [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_605a0f13b7b9ee60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16761)

  **Форма вызова [`glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16761):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv(input_proj input_dest)
  ```

  **Реализация C:** [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-127)

  Источник: [cam.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20e203d607945ee2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16767)

  **Форма вызова [`glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16767):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_lh_no(input_proj input_dest)
  ```

  **Реализация C:** [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-60)

  Источник: [persp_lh_no.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_749e96f47b54a78a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16773)

  **Форма вызова [`glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16773):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Реализация C:** [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-60)

  Источник: [persp_lh_zo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c41b8b0210d4db6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16779)

  **Форма вызова [`glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16779):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_rh_no(input_proj input_dest)
  ```

  **Реализация C:** [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-60)

  Источник: [persp_rh_no.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b440d91077eaee9f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16785)

  **Форма вызова [`glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16785):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Реализация C:** [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-60)

  Источник: [persp_rh_zo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:16755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16755) · [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b314382b0a4938b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12424)

  **Форма вызова [`glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12424):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy(input_proj)
  ```

  **Реализация C:** [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-169)

  Источник: [cam.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13d0411901241939).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12429)

  **Форма вызова [`glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12429):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_lh_no(input_proj)
  ```

  **Реализация C:** [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-108)

  Источник: [persp_lh_no.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c7c3e9b277062d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12434)

  **Форма вызова [`glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12434):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_lh_zo(input_proj)
  ```

  **Реализация C:** [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-108)

  Источник: [persp_lh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e923376086f04ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12439)

  **Форма вызова [`glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12439):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_rh_no(input_proj)
  ```

  **Реализация C:** [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-108)

  Источник: [persp_rh_no.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_75380f36c7e3cee9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12444)

  **Форма вызова [`glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12444):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_rh_zo(input_proj)
  ```

  **Реализация C:** [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-108)

  Источник: [persp_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:12394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12394) · [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a51c4eacd46db29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17534)

  **Форма вызова [`glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17534):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-181)

  Источник: [cam.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4cf1e9c6c56ba2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17541)

  **Форма вызова [`glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17541):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-102)

  Источник: [persp_lh_no.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df693b61582f5025).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17548)

  **Форма вызова [`glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17548):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-102)

  Источник: [persp_lh_zo.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f05a1a27100ec86b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17555)

  **Форма вызова [`glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17555):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-102)

  Источник: [persp_rh_no.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4bf6ecc81d0e47f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17562)

  **Форма вызова [`glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17562):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-102)

  Источник: [persp_rh_zo.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17526) · [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b076ed879eb2320).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Преобразованные координаты; `glms_*` возвращает их значением. |

- [`math\linear\project`](../../docs/core_catalog/bindings/math.lm2#L21003)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project`](../../docs/core_catalog/bindings/math.lm2#L21003):**

  ```lm2
  math\linear\cglm\project(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960)

  Источник: [project.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-95) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960) · [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_183565c8c63aed11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L21012)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project_no`](../../docs/core_catalog/bindings/math.lm2#L21012):**

  ```lm2
  math\linear\cglm\project_no(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960)

  Источник: [project_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960) · [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_230a55218a272d8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L20882)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z`](../../docs/core_catalog/bindings/math.lm2#L20882):**

  ```lm2
  math\linear\cglm\project_z(input_v input_m)
  ```

  <a id="worked-capi_e7b934b3f2519d6d"></a>
  **Пример на LMX · `glm_project_z`**

  Измерим отклонение результата `project_z` от опорного значения `reference`.

  ```lm2
  float: observed := math\linear\cglm\project_z(v m), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873)

  Источник: [project.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873) · [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7b934b3f2519d6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20890)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20890):**

  ```lm2
  math\linear\cglm\project_z_no(input_v input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873)

  Источник: [project_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873) · [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a1cb0e02f1ff8b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20898)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20898):**

  ```lm2
  math\linear\cglm\project_z_zo(input_v input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873)

  Источник: [project_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873) · [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:20873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20873)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66e1f3583cc16c29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L21021)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project_zo`](../../docs/core_catalog/bindings/math.lm2#L21021):**

  ```lm2
  math\linear\cglm\project_zo(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960)

  Источник: [project_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960) · [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2aab7c6d9b0e6c78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L21030)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unproject`](../../docs/core_catalog/bindings/math.lm2#L21030):**

  ```lm2
  math\linear\cglm\unproject(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это то же самое, что и glm_unprojecti, за исключением того, что эта function получает для вас обратную матрицу.

  [1] пробел:
  1- if m = proj: Пространство просмотра 2- if m = viewProj: Мировое пространство 3- if m = MVP: Пространство object

  Вероятно, вы захотите отобразить координаты в пространстве object, поэтому используйте MVP в качестве m.

  Вычисление viewProj и MVP:
  glm_mat4_mul(proj, просмотр, модель viewProj);
  glm_mat4_mul(viewProj, , MVP);

  </details>

  **Реализация в заголовке:** [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960)

  Источник: [project.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960) · [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f01cfecb13423a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20938)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20938):**

  ```lm2
  math\linear\cglm\unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если у вас нет (и вы не хотите иметь) обратную матрицу, используйте версию glm_unproject. Вы можете использовать существующую обратную матрицу где-то еще, поэтому glm_unprojecti существует для экономии затрат на инверсию.

  [1] пробел:
  1- if m = invProj: Пространство просмотра 2- if m = invViewProj: Мировое пространство 3- if m = invMVP: Пространство object

  Вероятно, вы захотите отобразить координаты в пространстве object, поэтому используйте invMVP в качестве m.

  Computing viewProj:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Реализация в заголовке:** [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903)

  Источник: [project.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903) · [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_160fee9353bf789c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20947)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20947):**

  ```lm2
  math\linear\cglm\unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если у вас нет (и вы не хотите иметь) обратную матрицу, используйте версию glm_unproject. Вы можете использовать существующую обратную матрицу где-то еще, поэтому glm_unprojecti существует для экономии затрат на инверсию.

  [1] пробел:
  1- if m = invProj: Пространство просмотра 2- if m = invViewProj: Мировое пространство 3- if m = invMVP: Пространство object

  Вероятно, вы захотите отобразить координаты в пространстве object, поэтому используйте invMVP в качестве m.

  Computing viewProj:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Реализация в заголовке:** [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903)

  Источник: [project_no.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903) · [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9338f4e61c9e9b47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20956)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20956):**

  ```lm2
  math\linear\cglm\unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если у вас нет (и вы не хотите иметь) обратную матрицу, используйте версию glm_unproject. Вы можете использовать существующую обратную матрицу где-то еще, поэтому glm_unprojecti существует для экономии затрат на инверсию.

  [1] пробел:
  1- if m = invProj: Пространство просмотра 2- if m = invViewProj: Мировое пространство 3- if m = invMVP: Пространство object

  Вероятно, вы захотите отобразить координаты в пространстве object, поэтому используйте invMVP в качестве m.

  Computing viewProj:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903)

  Источник: [project_zo.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903) · [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c967b46159212d03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L20970)

  **Форма вызова [`glmc_project`](../../docs/core_catalog/bindings/math.lm2#L20970):**

  ```lm2
  math\linear\cglm\glmc_project(input_pos input_m input_vp input_dest)
  ```

  **Реализация C:** [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-25)

  Источник: [project.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960) · [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e99ecb9f11f4c07).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L20978)

  **Форма вызова [`glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L20978):**

  ```lm2
  math\linear\cglm\glmc_project_no(input_pos input_m input_vp input_dest)
  ```

  **Реализация C:** [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-19)

  Источник: [project_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960) · [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62b54576825777f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L20857)

  **Форма вызова [`glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L20857):**

  ```lm2
  math\linear\cglm\glmc_project_z(input_pos input_m)
  ```

  **Реализация C:** [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-31)

  Источник: [project.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:20850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20850) · [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7a1c175459340c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20863)

  **Форма вызова [`glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20863):**

  ```lm2
  math\linear\cglm\glmc_project_z_no(input_pos input_m)
  ```

  **Реализация C:** [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-25)

  Источник: [project_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:20850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20850) · [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b7eb401ce302191).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20869)

  **Форма вызова [`glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20869):**

  ```lm2
  math\linear\cglm\glmc_project_z_zo(input_pos input_m)
  ```

  **Реализация C:** [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-25)

  Источник: [project_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:20850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20850) · [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97bef63ec98e47b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L20986)

  **Форма вызова [`glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L20986):**

  ```lm2
  math\linear\cglm\glmc_project_zo(input_pos input_m input_vp input_dest)
  ```

  **Реализация C:** [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-19)

  Источник: [project_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960) · [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_688c8668beb3df89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L20994)

  **Форма вызова [`glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L20994):**

  ```lm2
  math\linear\cglm\glmc_unproject(input_pos input_m input_vp input_dest)
  ```

  **Реализация C:** [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-19)

  Источник: [project.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:20960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20960) · [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74480b0dd0f85e38).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20913)

  **Форма вызова [`glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20913):**

  ```lm2
  math\linear\cglm\glmc_unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  **Реализация C:** [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-13)

  Источник: [project.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903) · [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc471cf25e5e9877).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20921)

  **Форма вызова [`glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20921):**

  ```lm2
  math\linear\cglm\glmc_unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  **Реализация C:** [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-13)

  Источник: [project_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903) · [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_123af4bd2580fe54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20929)

  **Форма вызова [`glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20929):**

  ```lm2
  math\linear\cglm\glmc_unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  **Реализация C:** [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-13)

  Источник: [project_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:20903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20903) · [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b73cd4f5f9408a63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
