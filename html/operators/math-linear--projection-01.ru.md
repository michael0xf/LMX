# Камеры и проекции — 1

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Матрица вида задаёт положение камеры, матрица проекции — преобразование её пространства в clip space. Суффиксы `lh` и `rh` выбирают левую и правую системы координат; `zo` и `no` — диапазон глубины `[0, 1]` или `[-1, 1]`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math.linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20344)

  проверьте, пересекается ли AABB с усеченными плоскостями

  **Форма вызова [`glm_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20344):**

  ```lm2
  math.linear\cglm\aabb_frustum(input_box input_planes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это может быть полезно для отсеивания усеченной пирамиды с использованием AABB.

  OPTIMIZATION HINT:
  , если порядок плоскостей аналогичен LEFT, RIGHT, BOTTOM, TOP, NEAR, FAR
  , тогда этот method должен работать еще быстрее, потому что он будет использовать только две плоскости, если object не находится внутри двух плоскостей, к счастью, cglm извлекает плоскости в этом порядке! просто передай то, что у тебя есть!

  </details>

  **Реализация в заголовке:** [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-136) · [LMX adapter: math.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20336)

  Источник: [box.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-120) · [LMX adapter: math.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20336) · [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-136) · [LMX adapter: math.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20336)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8f3ad8110823e84).

  <a id="reading-method-capi_d8f3ad8110823e84"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L13050)

  настроить матрицу перспективной проекции

  **Форма вызова [`glm_frustum`](../../docs/core_catalog/bindings/math.lm2#L13050):**

  ```lm2
  math.linear\cglm\frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-107) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [cam.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-94) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-107) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac22bf1b147665fe).

  <a id="reading-method-capi_ac22bf1b147665fe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22500)

  находит ограничивающую рамку усеченной пирамиды относительно заданной матрицы, например. Посмотреть коврик

  **Форма вызова [`glm_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22500):**

  ```lm2
  math.linear\cglm\frustum_box(input_corners input_m input_box)
  ```

  **Реализация в заголовке:** [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-185) · [LMX adapter: math.lm2:22491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22491)

  Источник: [frustum.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-176) · [LMX adapter: math.lm2:22491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22491) · [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-185) · [LMX adapter: math.lm2:22491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22491)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5f52dd163d0b847).

  <a id="reading-method-capi_d5f52dd163d0b847"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22519)

  находит усеченный центр обзора

  **Форма вызова [`glm_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22519):**

  ```lm2
  math.linear\cglm\frustum_center(input_corners input_dest)
  ```

  **Реализация в заголовке:** [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-160) · [LMX adapter: math.lm2:22512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22512)

  Источник: [frustum.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-152) · [LMX adapter: math.lm2:22512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22512) · [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-160) · [LMX adapter: math.lm2:22512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b35fa9020eaebc03).

  <a id="reading-method-capi_b35fa9020eaebc03"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18021)

  извлекает углы усеченного конуса просмотра, используя координаты пространства отсечения

  **Форма вызова [`glm_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18021):**

  ```lm2
  math.linear\cglm\frustum_corners(input_invMat input_dest)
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

  **Реализация в заголовке:** [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-117) · [LMX adapter: math.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18014)

  Источник: [frustum.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-92) · [LMX adapter: math.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18014) · [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-117) · [LMX adapter: math.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18014)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_040d92d452dccbe4).

  <a id="reading-method-capi_040d92d452dccbe4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22478)

  находит углы плоскостей, которые находятся между ближней и дальней плоскостями (параллельно)

  **Форма вызова [`glm_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22478):**

  ```lm2
  math.linear\cglm\frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это будет полезно, если вы хотите разделить усеченную пирамиду, например. CSM/PSSM. Это позволит найти углы плоскостей, но вам понадобится еще одна плоскость.
  На самом деле он у вас есть, он близко, далеко или создан ранее с помощью этой функции ;)

  </details>

  **Реализация в заголовке:** [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-223) · [LMX adapter: math.lm2:22468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22468)

  Источник: [frustum.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-209) · [LMX adapter: math.lm2:22468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22468) · [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-223) · [LMX adapter: math.lm2:22468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22468)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8bc8345847424a56).

  <a id="reading-method-capi_8bc8345847424a56"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13062)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13062):**

  ```lm2
  math.linear\cglm\frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-72) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [persp_lh_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-57) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-72) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d5e6e87827a2946).

  <a id="reading-method-capi_4d5e6e87827a2946"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13074)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13074):**

  ```lm2
  math.linear\cglm\frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-71) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [persp_lh_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-57) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-71) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_732973e5b9786f0b).

  <a id="reading-method-capi_732973e5b9786f0b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18003)

  выдержки просмотра усеченных плоскостей

  **Форма вызова [`glm_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18003):**

  ```lm2
  math.linear\cglm\frustum_planes(input_m input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пространство самолетов:
  1- if m = proj: Пространство просмотра 2- if m = viewProj: Мировое пространство 3- if m = MVP: Пространство object

  Вероятно, вы хотите извлечь самолеты в мировое пространство, поэтому используйте viewProj в качестве m Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);

  Порядок извлеченных плоскостей: [левая, правая, нижняя, верхняя, ближняя, дальняя]

  </details>

  **Реализация в заголовке:** [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-72) · [LMX adapter: math.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17996)

  Источник: [frustum.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-53) · [LMX adapter: math.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17996) · [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=ru#line-72) · [LMX adapter: math.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17996)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_843dd914354301dd).

  <a id="reading-method-capi_843dd914354301dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13086)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13086):**

  ```lm2
  math.linear\cglm\frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-72) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [persp_rh_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-57) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-72) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ea71e90f9c76050).

  <a id="reading-method-capi_6ea71e90f9c76050"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13098)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13098):**

  ```lm2
  math.linear\cglm\frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-71) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [persp_rh_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-57) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-71) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccc8316aa183c9ff).

  <a id="reading-method-capi_ccc8316aa183c9ff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16717)

  Расширить дальнее расстояние матрицы перспективной проекции

  **Форма вызова [`glm_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16717):**

  ```lm2
  math.linear\cglm\persp_move_far(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-314) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  Источник: [cam.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-304) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-314) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_341aa9f3bead5391).

  <a id="reading-method-capi_341aa9f3bead5391"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16725)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16725):**

  ```lm2
  math.linear\cglm\persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-213) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  Источник: [persp_lh_no.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-201) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-213) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_82337247923c953a).

  <a id="reading-method-capi_82337247923c953a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16733)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью левой системы координат и пространства отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16733):**

  ```lm2
  math.linear\cglm\persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-165) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  Источник: [persp_lh_zo.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-153) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-165) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_786df3d8fe20b7d8).

  <a id="reading-method-capi_786df3d8fe20b7d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16741)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16741):**

  ```lm2
  math.linear\cglm\persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-213) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  Источник: [persp_rh_no.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-201) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-213) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57858236b6d9a642).

  <a id="reading-method-capi_57858236b6d9a642"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16749)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glm_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16749):**

  ```lm2
  math.linear\cglm\persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-210) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  Источник: [persp_rh_zo.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-199) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-210) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7523249a534f1ad7).

  <a id="reading-method-capi_7523249a534f1ad7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L13384)

  настроить матрицу перспективной проекции

  **Форма вызова [`glm_perspective`](../../docs/core_catalog/bindings/math.lm2#L13384):**

  ```lm2
  math.linear\cglm\perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-270) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  Источник: [cam.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-259) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365) · [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-270) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6545221e52f076ab).

  <a id="reading-method-capi_6545221e52f076ab"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13731)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла

  **Форма вызова [`glm_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13731):**

  ```lm2
  math.linear\cglm\perspective_default(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-335) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [cam.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-326) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-335) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21958ac5cf7302d2).

  <a id="reading-method-capi_21958ac5cf7302d2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13738)

  настроить матрицу проекции бесконечной перспективы со значениями ближнего и угла по умолчанию

  **Форма вызова [`glm_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13738):**

  ```lm2
  math.linear\cglm\perspective_default_infinite(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-356) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [cam.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-347) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-356) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c2881cd2f356dcf3).

  <a id="reading-method-capi_c2881cd2f356dcf3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13746)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и углового значения по умолчанию с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13746):**

  ```lm2
  math.linear\cglm\perspective_default_infinite_lh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [persp_lh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-169) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3665eea07e42a83).

  <a id="reading-method-capi_f3665eea07e42a83"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13754)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и углового значения по умолчанию с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13754):**

  ```lm2
  math.linear\cglm\perspective_default_infinite_lh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-203) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [persp_lh_zo.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-193) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-203) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d9b45be416e5240).

  <a id="reading-method-capi_0d9b45be416e5240"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13762)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и угла по умолчанию с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13762):**

  ```lm2
  math.linear\cglm\perspective_default_infinite_rh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [persp_rh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-169) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4417c4fae0e99283).

  <a id="reading-method-capi_4417c4fae0e99283"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13770)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и угла по умолчанию с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13770):**

  ```lm2
  math.linear\cglm\perspective_default_infinite_rh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-177) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [persp_rh_zo.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-167) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-177) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e58f8b0028d1679).

  <a id="reading-method-capi_3e58f8b0028d1679"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13778)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13778):**

  ```lm2
  math.linear\cglm\perspective_default_lh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-165) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [persp_lh_no.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-155) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-165) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9388c568f9f8abc).

  <a id="reading-method-capi_e9388c568f9f8abc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13786)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13786):**

  ```lm2
  math.linear\cglm\perspective_default_lh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-189) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [persp_lh_zo.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-189) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d72d757134efc03).

  <a id="reading-method-capi_1d72d757134efc03"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13794)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13794):**

  ```lm2
  math.linear\cglm\perspective_default_rh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-165) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [persp_rh_no.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-155) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-165) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d204f949635a30b).

  <a id="reading-method-capi_1d204f949635a30b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13802)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13802):**

  ```lm2
  math.linear\cglm\perspective_default_rh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-163) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [persp_rh_zo.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-153) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-163) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aecd997912fb65e2).

  <a id="reading-method-capi_aecd997912fb65e2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13446)

  настроить матрицу перспективной проекции с бесконечной дальней плоскостью

  **Форма вызова [`glm_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13446):**

  ```lm2
  math.linear\cglm\perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-292) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  Источник: [cam.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-282) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429) · [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-292) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5405e15cb64c37c0).

  <a id="reading-method-capi_5405e15cb64c37c0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13455)

  настройте матрицу проекции бесконечной перспективы с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13455):**

  ```lm2
  math.linear\cglm\perspective_infinite_lh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-138) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  Источник: [persp_lh_no.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-126) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429) · [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-138) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73e65ac9733866a5).

  <a id="reading-method-capi_73e65ac9733866a5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13464)

  настройте матрицу проекции бесконечной перспективы с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13464):**

  ```lm2
  math.linear\cglm\perspective_infinite_lh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-136) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  Источник: [persp_lh_zo.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-124) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429) · [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-136) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ed40277063ad9c7).

  <a id="reading-method-capi_5ed40277063ad9c7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13473)

  настройте матрицу проекции бесконечной перспективы с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13473):**

  ```lm2
  math.linear\cglm\perspective_infinite_rh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-138) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  Источник: [persp_rh_no.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-126) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429) · [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-138) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d143fea10dad88c).

  <a id="reading-method-capi_9d143fea10dad88c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13482)

  настройте матрицу проекции бесконечной перспективы с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13482):**

  ```lm2
  math.linear\cglm\perspective_infinite_rh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-136) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  Источник: [persp_rh_zo.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-124) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429) · [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-136) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_94365d9f6fb7a044).

  <a id="reading-method-capi_94365d9f6fb7a044"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13394)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13394):**

  ```lm2
  math.linear\cglm\perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-107) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  Источник: [persp_lh_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-94) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365) · [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-107) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_49aa166c871b6e60).

  <a id="reading-method-capi_49aa166c871b6e60"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13404)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13404):**

  ```lm2
  math.linear\cglm\perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-105) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  Источник: [persp_lh_zo.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-93) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365) · [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-105) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_054e053bec04ce21).

  <a id="reading-method-capi_054e053bec04ce21"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13844)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glm_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13844):**

  ```lm2
  math.linear\cglm\perspective_resize(input_aspect input_proj)
  ```

  <a id="worked-capi_6d0eec64aebcedf7"></a>
  **Пример на LMX · `glm_perspective_resize`**

  Посчитаем вызовы `perspective_resize` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math.linear\cglm\perspective_resize(aspect proj)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-378) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  Источник: [cam.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-368) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-378) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d0eec64aebcedf7).

  <a id="reading-method-capi_6d0eec64aebcedf7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13852)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13852):**

  ```lm2
  math.linear\cglm\perspective_resize_lh_no(input_aspect input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-194) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  Источник: [persp_lh_no.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-183) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-194) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89609f84d9c19df9).

  <a id="reading-method-capi_89609f84d9c19df9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13860)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glm_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13860):**

  ```lm2
  math.linear\cglm\perspective_resize_lh_zo(input_aspect input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-217) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  Источник: [persp_lh_zo.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-207) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-217) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1034e9245063997).

  <a id="reading-method-capi_f1034e9245063997"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13868)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13868):**

  ```lm2
  math.linear\cglm\perspective_resize_rh_no(input_aspect input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-194) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  Источник: [persp_rh_no.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-183) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-194) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7da8acd62cad6f02).

  <a id="reading-method-capi_7da8acd62cad6f02"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13876)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glm_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13876):**

  ```lm2
  math.linear\cglm\perspective_resize_rh_zo(input_aspect input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-192) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  Источник: [persp_rh_zo.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-181) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-192) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83613593b4780730).

  <a id="reading-method-capi_83613593b4780730"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13414)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13414):**

  ```lm2
  math.linear\cglm\perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-107) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  Источник: [persp_rh_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-94) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365) · [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-107) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ee546d476f0ac13).

  <a id="reading-method-capi_3ee546d476f0ac13"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13424)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13424):**

  ```lm2
  math.linear\cglm\perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-105) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  Источник: [persp_rh_zo.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-93) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365) · [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-105) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca180f438d646ab3).

  <a id="reading-method-capi_ca180f438d646ab3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20355)

  **Форма вызова [`glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20355):**

  ```lm2
  math.linear\cglm\glmc_aabb_frustum(input_box input_planes)
  ```

  **Реализация C:** [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-40)

  Источник: [box.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-37) · [LMX adapter: math.lm2:20348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20348) · [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-40)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d1434935fdf4747).

  <a id="reading-method-capi_1d1434935fdf4747"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L13109)

  **Форма вызова [`glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L13109):**

  ```lm2
  math.linear\cglm\glmc_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-13)

  Источник: [cam.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21e5d6fb9cc03775).

  <a id="reading-method-capi_21e5d6fb9cc03775"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22507)

  **Форма вызова [`glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22507):**

  ```lm2
  math.linear\cglm\glmc_frustum_box(input_corners input_m input_box)
  ```

  **Реализация C:** [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-31)

  Источник: [frustum.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-30) · [LMX adapter: math.lm2:22491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22491) · [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb193ae2c8ca590b).

  <a id="reading-method-capi_eb193ae2c8ca590b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22525)

  **Форма вызова [`glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22525):**

  ```lm2
  math.linear\cglm\glmc_frustum_center(input_corners input_dest)
  ```

  **Реализация C:** [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-25)

  Источник: [frustum.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-26) · [LMX adapter: math.lm2:22512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22512) · [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20b00c93d452ec63).

  <a id="reading-method-capi_20b00c93d452ec63"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18027)

  **Форма вызова [`glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18027):**

  ```lm2
  math.linear\cglm\glmc_frustum_corners(input_invMat input_dest)
  ```

  **Реализация C:** [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-19)

  Источник: [frustum.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-22) · [LMX adapter: math.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18014) · [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d1eb8a94189b646).

  <a id="reading-method-capi_8d1eb8a94189b646"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22486)

  **Форма вызова [`glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22486):**

  ```lm2
  math.linear\cglm\glmc_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  **Реализация C:** [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-37)

  Источник: [frustum.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-34) · [LMX adapter: math.lm2:22468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22468) · [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3aedad845427f083).

  <a id="reading-method-capi_3aedad845427f083"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13120)

  **Форма вызова [`glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13120):**

  ```lm2
  math.linear\cglm\glmc_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-13)

  Источник: [persp_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_565b94abe1ee9203).

  <a id="reading-method-capi_565b94abe1ee9203"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13131)

  **Форма вызова [`glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13131):**

  ```lm2
  math.linear\cglm\glmc_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-13)

  Источник: [persp_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e0bfbd2524e42bd).

  <a id="reading-method-capi_7e0bfbd2524e42bd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18009)

  **Форма вызова [`glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18009):**

  ```lm2
  math.linear\cglm\glmc_frustum_planes(input_m input_dest)
  ```

  **Реализация C:** [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-13)

  Источник: [frustum.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=ru#line-18) · [LMX adapter: math.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17996) · [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b0fe8249d8d779f).

  <a id="reading-method-capi_8b0fe8249d8d779f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13142)

  **Форма вызова [`glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13142):**

  ```lm2
  math.linear\cglm\glmc_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-13)

  Источник: [persp_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9352ce7355b11ec).

  <a id="reading-method-capi_e9352ce7355b11ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13153)

  **Форма вызова [`glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13153):**

  ```lm2
  math.linear\cglm\glmc_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-13)

  Источник: [persp_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74a6f118eb73ad78).

  <a id="reading-method-capi_74a6f118eb73ad78"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16686)

  **Форма вызова [`glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16686):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far(input_proj input_deltaFar)
  ```

  **Реализация C:** [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-73)

  Источник: [cam.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-60) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c7f3dc456ca6798).

  <a id="reading-method-capi_4c7f3dc456ca6798"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16692)

  **Форма вызова [`glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16692):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  **Реализация C:** [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-45)

  Источник: [persp_lh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-37) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43bb165b36a58555).

  <a id="reading-method-capi_43bb165b36a58555"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16698)

  **Форма вызова [`glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16698):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  **Реализация C:** [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-45)

  Источник: [persp_lh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-37) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af974bfdf6ab58fb).

  <a id="reading-method-capi_af974bfdf6ab58fb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16704)

  **Форма вызова [`glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16704):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  **Реализация C:** [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-45)

  Источник: [persp_rh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-37) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5e80dd7424d2beb).

  <a id="reading-method-capi_c5e80dd7424d2beb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16710)

  **Форма вызова [`glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16710):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  **Реализация C:** [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-45)

  Источник: [persp_rh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-37) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16680) · [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5f3c11f75926e3c).

  <a id="reading-method-capi_d5f3c11f75926e3c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L13374)

  **Форма вызова [`glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L13374):**

  ```lm2
  math.linear\cglm\glmc_perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-61)

  Источник: [cam.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-52) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13365) · [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8d19838f95bdd8a).

  <a id="reading-method-capi_d8d19838f95bdd8a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13683)

  **Форма вызова [`glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13683):**

  ```lm2
  math.linear\cglm\glmc_perspective_default(input_aspect input_dest)
  ```

  **Реализация C:** [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-79)

  Источник: [cam.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-64) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c075122a5ff90537).

  <a id="reading-method-capi_c075122a5ff90537"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13689)

  **Форма вызова [`glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13689):**

  ```lm2
  math.linear\cglm\glmc_perspective_default_infinite(input_aspect input_dest)
  ```

  **Реализация C:** [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-85)

  Источник: [cam.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-68) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a836ccf83eaf6ae7).

  <a id="reading-method-capi_a836ccf83eaf6ae7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13437)

  **Форма вызова [`glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13437):**

  ```lm2
  math.linear\cglm\glmc_perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Реализация C:** [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-67)

  Источник: [cam.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-56) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13429) · [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23a5f3376205c037).

  <a id="reading-method-capi_23a5f3376205c037"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13334)

  **Форма вызова [`glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13334):**

  ```lm2
  math.linear\cglm\glmc_perspective_lh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **Реализация C:** [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-25)

  Источник: [persp_lh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-25) · [LMX adapter: math.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13325) · [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c939b1fffdb1da6c).

  <a id="reading-method-capi_c939b1fffdb1da6c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13343)

  **Форма вызова [`glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13343):**

  ```lm2
  math.linear\cglm\glmc_perspective_lh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **Реализация C:** [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-25)

  Источник: [persp_lh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-25) · [LMX adapter: math.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13325) · [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d9a3cf530912be4).

  <a id="reading-method-capi_8d9a3cf530912be4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13812)

  **Форма вызова [`glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13812):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize(input_aspect input_proj)
  ```

  **Реализация C:** [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-91)

  Источник: [cam.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-72) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6551063848a7864a).

  <a id="reading-method-capi_6551063848a7864a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13818)

  **Форма вызова [`glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13818):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize_lh_no(input_aspect input_proj)
  ```

  **Реализация C:** [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-39)

  Источник: [persp_lh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-33) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23dc688da3bf2d85).

  <a id="reading-method-capi_23dc688da3bf2d85"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13824)

  **Форма вызова [`glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13824):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize_lh_zo(input_aspect input_proj)
  ```

  **Реализация C:** [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-39)

  Источник: [persp_lh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-33) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2b8ae8269146b1f).

  <a id="reading-method-capi_f2b8ae8269146b1f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13830)

  **Форма вызова [`glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13830):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize_rh_no(input_aspect input_proj)
  ```

  **Реализация C:** [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-39)

  Источник: [persp_rh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-33) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4091aee1139b1845).

  <a id="reading-method-capi_4091aee1139b1845"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13836)

  **Форма вызова [`glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13836):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize_rh_zo(input_aspect input_proj)
  ```

  **Реализация C:** [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-39)

  Источник: [persp_rh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-33) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13806) · [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da1fdcdfca82ffd8).

  <a id="reading-method-capi_da1fdcdfca82ffd8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13352)

  **Форма вызова [`glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13352):**

  ```lm2
  math.linear\cglm\glmc_perspective_rh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **Реализация C:** [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-25)

  Источник: [persp_rh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-25) · [LMX adapter: math.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13325) · [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_586cc202f9483802).

  <a id="reading-method-capi_586cc202f9483802"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13361)

  **Форма вызова [`glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13361):**

  ```lm2
  math.linear\cglm\glmc_perspective_rh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **Реализация C:** [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-25)

  Источник: [persp_rh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-25) · [LMX adapter: math.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13325) · [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5907e27f721f8ca).

  <a id="reading-method-capi_d5907e27f721f8ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21985)

  **Форма вызова [`glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21985):**

  ```lm2
  math.linear\cglm\glms_aabb_frustum(input_box input_planes)
  ```

  **Реализация в заголовке:** [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-124) · [LMX adapter: math.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21978)

  Источник: [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-124) · [LMX adapter: math.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21978) · [box.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-119) · [LMX adapter: math.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21978)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9b1b178308c52be).

  <a id="reading-method-capi_e9b1b178308c52be"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9141)

  настроить матрицу перспективной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9141):**

  ```lm2
  math.linear\cglm\glms_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-100) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [cam.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-87) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-100) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70ef43710c4afb94).

  <a id="reading-method-capi_70ef43710c4afb94"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23088)

  находит ограничивающую рамку усеченной пирамиды относительно заданной матрицы, например. Посмотреть коврик

  **Форма вызова [`glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23088):**

  ```lm2
  math.linear\cglm\glms_frustum_box(input_corners input_m input_box)
  ```

  **Реализация в заголовке:** [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-120) · [LMX adapter: math.lm2:23079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23079)

  Источник: [frustum.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-111) · [LMX adapter: math.lm2:23079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23079) · [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-120) · [LMX adapter: math.lm2:23079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23079)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5e8369de12f5563).

  <a id="reading-method-capi_b5e8369de12f5563"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L28430)

  находит усеченный центр обзора

  **Результат:** просмотреть центр пирамиды

  **Форма вызова [`glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L28430):**

  ```lm2
  math.linear\cglm\glms_frustum_center(input_corners)
  ```

  **Реализация в заголовке:** [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-102) · [LMX adapter: math.lm2:28423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28423)

  Источник: [frustum.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-94) · [LMX adapter: math.lm2:28423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28423) · [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-102) · [LMX adapter: math.lm2:28423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c13fd489f70fa7ef).

  <a id="reading-method-capi_c13fd489f70fa7ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19017)

  извлекает углы усеченного конуса просмотра, используя координаты пространства отсечения

  **Форма вызова [`glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19017):**

  ```lm2
  math.linear\cglm\glms_frustum_corners(input_invMat input_dest)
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

  **Реализация в заголовке:** [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-88) · [LMX adapter: math.lm2:19010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19010)

  Источник: [frustum.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-63) · [LMX adapter: math.lm2:19010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19010) · [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-88) · [LMX adapter: math.lm2:19010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a883246a5ceed9e).

  <a id="reading-method-capi_1a883246a5ceed9e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23074)

  находит углы плоскостей, которые находятся между ближней и дальней плоскостями (параллельно)

  **Форма вызова [`glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23074):**

  ```lm2
  math.linear\cglm\glms_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это будет полезно, если вы хотите разделить усеченную пирамиду, например. CSM/PSSM. Это позволит найти углы плоскостей, но вам понадобится еще одна плоскость.
  На самом деле он у вас есть, он близко, далеко или создан ранее с помощью этой функции ;)

  </details>

  **Реализация в заголовке:** [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-143) · [LMX adapter: math.lm2:23064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23064)

  Источник: [frustum.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-129) · [LMX adapter: math.lm2:23064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23064) · [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-143) · [LMX adapter: math.lm2:23064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23064)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5fb8b52c6b80ec4).

  <a id="reading-method-capi_c5fb8b52c6b80ec4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9153)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9153):**

  ```lm2
  math.linear\cglm\glms_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [persp_lh_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-44) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0703fb1afd4bef5d).

  <a id="reading-method-capi_0703fb1afd4bef5d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9165)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9165):**

  ```lm2
  math.linear\cglm\glms_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [persp_lh_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-44) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb19ab6edb74ad22).

  <a id="reading-method-capi_cb19ab6edb74ad22"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19005)

  выдержки просмотра усеченных плоскостей

  **Форма вызова [`glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19005):**

  ```lm2
  math.linear\cglm\glms_frustum_planes(input_m input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пространство самолетов:
  1- if m = proj: Пространство просмотра 2- if m = viewProj: Мировое пространство 3- if m = MVP: Пространство object

  Вероятно, вы хотите извлечь самолеты в мировое пространство, поэтому используйте viewProj в качестве m Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);

  Порядок извлеченных плоскостей: [левая, правая, нижняя, верхняя, ближняя, дальняя]

  </details>

  **Реализация в заголовке:** [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-57) · [LMX adapter: math.lm2:18998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18998)

  Источник: [frustum.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-38) · [LMX adapter: math.lm2:18998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18998) · [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=ru#line-57) · [LMX adapter: math.lm2:18998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18998)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7718980b9df1594).

  <a id="reading-method-capi_c7718980b9df1594"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9177)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9177):**

  ```lm2
  math.linear\cglm\glms_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [persp_rh_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-44) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a3d00913285be91b).

  <a id="reading-method-capi_a3d00913285be91b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9189)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9189):**

  ```lm2
  math.linear\cglm\glms_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [persp_rh_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-44) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d48281b6565743f).

  <a id="reading-method-capi_9d48281b6565743f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |
| `dest` | Матрица вида 4 × 4; `glms_*` возвращает её значением. |

- [`math.linear\look`](../../docs/core_catalog/bindings/math.lm2#L21446)

  настроить матрицу просмотра

  **Форма вызова [`glm_look`](../../docs/core_catalog/bindings/math.lm2#L21446):**

  ```lm2
  math.linear\cglm\look(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-422) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  Источник: [cam.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-406) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-422) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_143b6e3b871d6874).

  <a id="reading-method-capi_143b6e3b871d6874"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21237)

  настроить матрицу просмотра

  **Форма вызова [`glm_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21237):**

  ```lm2
  math.linear\cglm\look_anyup(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-442) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  Источник: [cam.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-430) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-442) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c24f6d3f84eb2e76).

  <a id="reading-method-capi_c24f6d3f84eb2e76"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L21245)

  настроить матрицу вида с левой системой координат

  **Форма вызова [`glm_look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L21245):**

  ```lm2
  math.linear\cglm\look_anyup_lh(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-93) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  Источник: [view_lh.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-81) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-93) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f0bfdf25e20b6b9).

  <a id="reading-method-capi_9f0bfdf25e20b6b9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21253)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21253):**

  ```lm2
  math.linear\cglm\look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  Источник: [view_lh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-58) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09a766f66a79c2e0).

  <a id="reading-method-capi_09a766f66a79c2e0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21261)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21261):**

  ```lm2
  math.linear\cglm\look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  Источник: [view_lh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-58) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1db759747636a7f8).

  <a id="reading-method-capi_1db759747636a7f8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L21269)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L21269):**

  ```lm2
  math.linear\cglm\look_anyup_rh(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-93) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  Источник: [view_rh.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-81) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-93) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea568fd1da798fc4).

  <a id="reading-method-capi_ea568fd1da798fc4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21277)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21277):**

  ```lm2
  math.linear\cglm\look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  Источник: [view_rh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-58) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e578a5e77699de8).

  <a id="reading-method-capi_9e578a5e77699de8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21285)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21285):**

  ```lm2
  math.linear\cglm\look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  Источник: [view_rh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-58) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c68e72dab62c27f5).

  <a id="reading-method-capi_c68e72dab62c27f5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L21455)

  настроить матрицу вида с левой системой координат

  **Форма вызова [`glm_look_lh`](../../docs/core_catalog/bindings/math.lm2#L21455):**

  ```lm2
  math.linear\cglm\look_lh(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-75) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  Источник: [view_lh.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-59) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-75) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5c63caa89b960aa).

  <a id="reading-method-capi_e5c63caa89b960aa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21464)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21464):**

  ```lm2
  math.linear\cglm\look_lh_no(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  Источник: [view_lh_no.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-38) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_781bfdfa89f2c657).

  <a id="reading-method-capi_781bfdfa89f2c657"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21473)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21473):**

  ```lm2
  math.linear\cglm\look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  Источник: [view_lh_zo.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-38) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_802a759ec5efc149).

  <a id="reading-method-capi_802a759ec5efc149"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L21482)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh`](../../docs/core_catalog/bindings/math.lm2#L21482):**

  ```lm2
  math.linear\cglm\look_rh(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-75) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  Источник: [view_rh.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-59) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-75) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_837a7a3aec28d131).

  <a id="reading-method-capi_837a7a3aec28d131"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21491)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21491):**

  ```lm2
  math.linear\cglm\look_rh_no(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  Источник: [view_rh_no.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-38) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2408e30269957c3).

  <a id="reading-method-capi_f2408e30269957c3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21500)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21500):**

  ```lm2
  math.linear\cglm\look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  Источник: [view_rh_zo.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-38) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_653f8af12894127f).

  <a id="reading-method-capi_653f8af12894127f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L21339)

  настроить матрицу просмотра

  **Форма вызова [`glm_lookat`](../../docs/core_catalog/bindings/math.lm2#L21339):**

  ```lm2
  math.linear\cglm\lookat(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-398) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  Источник: [cam.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-385) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-398) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73e353c65a8ffad8).

  <a id="reading-method-capi_73e353c65a8ffad8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L21348)

  настроить матрицу просмотра (LH)

  **Форма вызова [`glm_lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L21348):**

  ```lm2
  math.linear\cglm\lookat_lh(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  Источник: [view_lh.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_588a485cda61ad51).

  <a id="reading-method-capi_588a485cda61ad51"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21357)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21357):**

  ```lm2
  math.linear\cglm\lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  Источник: [view_lh_no.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d121436b3fddbc2).

  <a id="reading-method-capi_7d121436b3fddbc2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21366)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21366):**

  ```lm2
  math.linear\cglm\lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  Источник: [view_lh_zo.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb4e7fa9a291053e).

  <a id="reading-method-capi_cb4e7fa9a291053e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L21375)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L21375):**

  ```lm2
  math.linear\cglm\lookat_rh(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  Источник: [view_rh.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18d43807e6bf64ab).

  <a id="reading-method-capi_18d43807e6bf64ab"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21384)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21384):**

  ```lm2
  math.linear\cglm\lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  Источник: [view_rh_no.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba07661e487cf470).

  <a id="reading-method-capi_ba07661e487cf470"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21393)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21393):**

  ```lm2
  math.linear\cglm\lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  Источник: [view_rh_zo.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b204c305db6f0a0a).

  <a id="reading-method-capi_b204c305db6f0a0a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L21405)

  **Форма вызова [`glmc_look`](../../docs/core_catalog/bindings/math.lm2#L21405):**

  ```lm2
  math.linear\cglm\glmc_look(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-103)

  Источник: [cam.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-80) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6968ac60d5b0b277).

  <a id="reading-method-capi_6968ac60d5b0b277"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21201)

  **Форма вызова [`glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21201):**

  ```lm2
  math.linear\cglm\glmc_look_anyup(input_eye input_dir input_dest)
  ```

  **Реализация C:** [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-109)

  Источник: [cam.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-84) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_600e6c49981e119b).

  <a id="reading-method-capi_600e6c49981e119b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21208)

  **Форма вызова [`glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21208):**

  ```lm2
  math.linear\cglm\glmc_look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  **Реализация C:** [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-25)

  Источник: [view_lh_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=ru#line-26) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cca73733ddac50e9).

  <a id="reading-method-capi_cca73733ddac50e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21215)

  **Форма вызова [`glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21215):**

  ```lm2
  math.linear\cglm\glmc_look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  **Реализация C:** [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-25)

  Источник: [view_lh_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-26) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_367446c17ecc476b).

  <a id="reading-method-capi_367446c17ecc476b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21222)

  **Форма вызова [`glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21222):**

  ```lm2
  math.linear\cglm\glmc_look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  **Реализация C:** [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-25)

  Источник: [view_rh_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=ru#line-26) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f6bd05e51de4292).

  <a id="reading-method-capi_6f6bd05e51de4292"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21229)

  **Форма вызова [`glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21229):**

  ```lm2
  math.linear\cglm\glmc_look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  **Реализация C:** [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-25)

  Источник: [view_rh_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-26) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21194) · [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f78ab03131db3966).

  <a id="reading-method-capi_f78ab03131db3966"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21413)

  **Форма вызова [`glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21413):**

  ```lm2
  math.linear\cglm\glmc_look_lh_no(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-19)

  Источник: [view_lh_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=ru#line-22) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da0f9b97139da85c).

  <a id="reading-method-capi_da0f9b97139da85c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21421)

  **Форма вызова [`glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21421):**

  ```lm2
  math.linear\cglm\glmc_look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-19)

  Источник: [view_lh_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-22) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72722057c5b7d249).

  <a id="reading-method-capi_72722057c5b7d249"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21429)

  **Форма вызова [`glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21429):**

  ```lm2
  math.linear\cglm\glmc_look_rh_no(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-19)

  Источник: [view_rh_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=ru#line-22) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd36f3e349ed7d1d).

  <a id="reading-method-capi_bd36f3e349ed7d1d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21437)

  **Форма вызова [`glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21437):**

  ```lm2
  math.linear\cglm\glmc_look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  **Реализация C:** [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-19)

  Источник: [view_rh_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-22) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21397) · [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_634c47414b38d259).

  <a id="reading-method-capi_634c47414b38d259"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L21298)

  **Форма вызова [`glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L21298):**

  ```lm2
  math.linear\cglm\glmc_lookat(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-97)

  Источник: [cam.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-76) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_44c30dcec7fa4334).

  <a id="reading-method-capi_44c30dcec7fa4334"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21306)

  **Форма вызова [`glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21306):**

  ```lm2
  math.linear\cglm\glmc_lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-13)

  Источник: [view_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=ru#line-18) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f49562e06c2c4fe).

  <a id="reading-method-capi_0f49562e06c2c4fe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21314)

  **Форма вызова [`glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21314):**

  ```lm2
  math.linear\cglm\glmc_lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-13)

  Источник: [view_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-18) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5289f6191f985b67).

  <a id="reading-method-capi_5289f6191f985b67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21322)

  **Форма вызова [`glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21322):**

  ```lm2
  math.linear\cglm\glmc_lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-13)

  Источник: [view_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=ru#line-18) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db91dabb6efacddc).

  <a id="reading-method-capi_db91dabb6efacddc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21330)

  **Форма вызова [`glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21330):**

  ```lm2
  math.linear\cglm\glmc_lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  **Реализация C:** [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-13)

  Источник: [view_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-18) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21290) · [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3dbb93641c527afc).

  <a id="reading-method-capi_3dbb93641c527afc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L26817)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_look`](../../docs/core_catalog/bindings/math.lm2#L26817):**

  ```lm2
  math.linear\cglm\glms_look(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-387) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  Источник: [cam.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-371) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808) · [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-387) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07414bc65cd43974).

  <a id="reading-method-capi_07414bc65cd43974"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L26772)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L26772):**

  ```lm2
  math.linear\cglm\glms_look_anyup(input_eye input_dir)
  ```

  <a id="worked-capi_496b58c06f33d745"></a>
  **Пример на LMX · `glms_look_anyup`**

  Соберём входные данные для `glms_look_anyup` в одном описании метода.

  ```lm2
  ReadGlmsLookAnyup:
      eye :math.linear\cglm\vec3s
      dir :math.linear\cglm\vec3s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_look_anyup(eye dir)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-411) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  Источник: [cam.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-399) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764) · [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-411) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_496b58c06f33d745).

  <a id="reading-method-capi_496b58c06f33d745"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26780)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26780):**

  ```lm2
  math.linear\cglm\glms_look_anyup_lh_no(input_eye input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  Источник: [view_lh_no.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-69) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764) · [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7f81fefb2b08de83).

  <a id="reading-method-capi_7f81fefb2b08de83"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |
| `dest` | Матрица или массив результата; `glms_*` возвращает соответствующую структуру значением. |

- [`math.linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L13220)

  настроить матрицу ортогональной проекции

  **Форма вызова [`glm_ortho`](../../docs/core_catalog/bindings/math.lm2#L13220):**

  ```lm2
  math.linear\cglm\ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-135) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [cam.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-122) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-135) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b39551fd5d29e222).

  <a id="reading-method-capi_b39551fd5d29e222"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20237)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20237):**

  ```lm2
  math.linear\cglm\ortho_aabb(input_box input_dest)
  ```

  <a id="worked-capi_dd6c4c6d3981d09f"></a>
  **Пример на LMX · `glm_ortho_aabb`**

  Посчитаем вызовы `ortho_aabb` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math.linear\cglm\ortho_aabb(box dest)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-160) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  Источник: [cam.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-150) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-160) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd6c4c6d3981d09f).

  <a id="reading-method-capi_dd6c4c6d3981d09f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20245)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20245):**

  ```lm2
  math.linear\cglm\ortho_aabb_lh_no(input_box input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-83) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  Источник: [ortho_lh_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-71) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-83) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5b660e4528b0ac3).

  <a id="reading-method-capi_a5b660e4528b0ac3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20253)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20253):**

  ```lm2
  math.linear\cglm\ortho_aabb_lh_zo(input_box input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-81) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  Источник: [ortho_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-70) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-81) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4354c1ea6db8bec1).

  <a id="reading-method-capi_4354c1ea6db8bec1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20115)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20115):**

  ```lm2
  math.linear\cglm\ortho_aabb_p(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-183) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [cam.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-172) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-183) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_362a3f5cf47f9eaa).

  <a id="reading-method-capi_362a3f5cf47f9eaa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20124)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20124):**

  ```lm2
  math.linear\cglm\ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-103) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [ortho_lh_no.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-90) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-103) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7abc0eb6f8d9fb2).

  <a id="reading-method-capi_e7abc0eb6f8d9fb2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20133)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20133):**

  ```lm2
  math.linear\cglm\ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-100) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-88) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-100) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2289b34170d58b99).

  <a id="reading-method-capi_2289b34170d58b99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20142)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20142):**

  ```lm2
  math.linear\cglm\ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-103) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [ortho_rh_no.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-90) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-103) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d144793966157c1f).

  <a id="reading-method-capi_d144793966157c1f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20151)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20151):**

  ```lm2
  math.linear\cglm\ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-102) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [ortho_rh_zo.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-89) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-102) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9de26043316ed8d1).

  <a id="reading-method-capi_9de26043316ed8d1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20159)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20159):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-206) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [cam.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-195) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-206) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6455a65d31d421de).

  <a id="reading-method-capi_6455a65d31d421de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20168)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20168):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-123) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [ortho_lh_no.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-110) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-123) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b91b78e35cc0f73).

  <a id="reading-method-capi_0b91b78e35cc0f73"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20177)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20177):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-119) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [ortho_lh_zo.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-107) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-119) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_332e344bc3bd6db9).

  <a id="reading-method-capi_332e344bc3bd6db9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20186)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20186):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-123) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [ortho_rh_no.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-110) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-123) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c0591b5b1a14e2b).

  <a id="reading-method-capi_8c0591b5b1a14e2b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20195)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20195):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-122) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  Источник: [ortho_rh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-109) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-122) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c2a12d64802b6907).

  <a id="reading-method-capi_c2a12d64802b6907"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20261)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20261):**

  ```lm2
  math.linear\cglm\ortho_aabb_rh_no(input_box input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-83) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  Источник: [ortho_rh_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-71) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-83) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6002f4ffd13a935).

  <a id="reading-method-capi_d6002f4ffd13a935"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20269)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20269):**

  ```lm2
  math.linear\cglm\ortho_aabb_rh_zo(input_box input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-82) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  Источник: [ortho_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-70) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-82) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dfea6b562c78cb49).

  <a id="reading-method-capi_dfea6b562c78cb49"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13696)

  настроить матрицу ортогональной проекции единицы

  **Форма вызова [`glm_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13696):**

  ```lm2
  math.linear\cglm\ortho_default(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-226) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [cam.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-218) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-226) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_398c3c0a19c42acb).

  <a id="reading-method-capi_398c3c0a19c42acb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13703)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13703):**

  ```lm2
  math.linear\cglm\ortho_default_lh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-140) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [ortho_lh_no.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-130) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-140) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0030ee2354a3908).

  <a id="reading-method-capi_e0030ee2354a3908"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13710)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13710):**

  ```lm2
  math.linear\cglm\ortho_default_lh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-135) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [ortho_lh_zo.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-126) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-135) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6caf355f8b303a9a).

  <a id="reading-method-capi_6caf355f8b303a9a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13717)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13717):**

  ```lm2
  math.linear\cglm\ortho_default_rh_no(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-140) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [ortho_rh_no.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-130) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-140) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb38259a4baf81b2).

  <a id="reading-method-capi_bb38259a4baf81b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13724)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13724):**

  ```lm2
  math.linear\cglm\ortho_default_rh_zo(input_aspect input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-138) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  Источник: [ortho_rh_zo.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-129) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-138) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18157cec2885afea).

  <a id="reading-method-capi_18157cec2885afea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13530)

  настроить матрицу ортогональной проекции с заданным размером CUBE

  **Форма вызова [`glm_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13530):**

  ```lm2
  math.linear\cglm\ortho_default_s(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-247) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  Источник: [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-238) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-247) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fcf1c674d7643860).

  <a id="reading-method-capi_fcf1c674d7643860"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13539)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13539):**

  ```lm2
  math.linear\cglm\ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-162) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  Источник: [ortho_lh_no.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-151) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-162) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee0b53723ba8be75).

  <a id="reading-method-capi_ee0b53723ba8be75"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13548)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13548):**

  ```lm2
  math.linear\cglm\ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-156) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  Источник: [ortho_lh_zo.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-146) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-156) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e36aa5ac0949e0f0).

  <a id="reading-method-capi_e36aa5ac0949e0f0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13557)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13557):**

  ```lm2
  math.linear\cglm\ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-162) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  Источник: [ortho_rh_no.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-151) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-162) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3942e680a2a82936).

  <a id="reading-method-capi_3942e680a2a82936"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13566)

  настроить матрицу ортогональной проекции заданного размера CUBE с правой системой координат и пространством отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13566):**

  ```lm2
  math.linear\cglm\ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-160) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  Источник: [ortho_rh_zo.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-149) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-160) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7865244db599d184).

  <a id="reading-method-capi_7865244db599d184"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13232)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13232):**

  ```lm2
  math.linear\cglm\ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-50) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [ortho_lh_no.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-35) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-50) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d1e64bdacfd85349).

  <a id="reading-method-capi_d1e64bdacfd85349"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13244)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13244):**

  ```lm2
  math.linear\cglm\ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-49) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [ortho_lh_zo.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-35) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-49) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d20aa1234c0e7c36).

  <a id="reading-method-capi_d20aa1234c0e7c36"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13256)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13256):**

  ```lm2
  math.linear\cglm\ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-50) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [ortho_rh_no.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-35) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-50) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63e8c639f9c78759).

  <a id="reading-method-capi_63e8c639f9c78759"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13268)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13268):**

  ```lm2
  math.linear\cglm\ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-49) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  Источник: [ortho_rh_zo.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-35) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-49) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c1d03ef3b0252b2).

  <a id="reading-method-capi_1c1d03ef3b0252b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L13164)

  **Форма вызова [`glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L13164):**

  ```lm2
  math.linear\cglm\glmc_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-22)

  Источник: [cam.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-25) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5661efce0a541f12).

  <a id="reading-method-capi_5661efce0a541f12"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20206)

  **Форма вызова [`glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20206):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb(input_box input_dest)
  ```

  **Реализация C:** [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-31)

  Источник: [cam.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-32) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99fa5debef67fb7d).

  <a id="reading-method-capi_99fa5debef67fb7d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20212)

  **Форма вызова [`glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20212):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_lh_no(input_box input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-25)

  Источник: [ortho_lh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-25) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10e0b028afc7c95f).

  <a id="reading-method-capi_10e0b028afc7c95f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20218)

  **Форма вызова [`glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20218):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_lh_zo(input_box input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-25)

  Источник: [ortho_lh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-25) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0de83c181141776d).

  <a id="reading-method-capi_0de83c181141776d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20044)

  **Форма вызова [`glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20044):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p(input_box input_padding input_dest)
  ```

  **Реализация C:** [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-37)

  Источник: [cam.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-36) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a4031173da9ebb4).

  <a id="reading-method-capi_0a4031173da9ebb4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20051)

  **Форма вызова [`glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20051):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-31)

  Источник: [ortho_lh_no.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-29) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46f7dd0b8921425b).

  <a id="reading-method-capi_46f7dd0b8921425b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20058)

  **Форма вызова [`glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20058):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-31)

  Источник: [ortho_lh_zo.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-29) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76eca5cd1f2fc542).

  <a id="reading-method-capi_76eca5cd1f2fc542"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20065)

  **Форма вызова [`glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20065):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-31)

  Источник: [ortho_rh_no.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-29) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_848377dbb7783d7d).

  <a id="reading-method-capi_848377dbb7783d7d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20072)

  **Форма вызова [`glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20072):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-31)

  Источник: [ortho_rh_zo.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-29) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5d1c41b4bc51b16).

  <a id="reading-method-capi_e5d1c41b4bc51b16"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20079)

  **Форма вызова [`glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20079):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz(input_box input_padding input_dest)
  ```

  **Реализация C:** [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-43)

  Источник: [cam.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-40) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9895cedc6e4a39b).

  <a id="reading-method-capi_e9895cedc6e4a39b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20086)

  **Форма вызова [`glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20086):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-37)

  Источник: [ortho_lh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-33) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8859388d32f78d58).

  <a id="reading-method-capi_8859388d32f78d58"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20093)

  **Форма вызова [`glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20093):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-37)

  Источник: [ortho_lh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-33) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d871ae2ba476223c).

  <a id="reading-method-capi_d871ae2ba476223c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20100)

  **Форма вызова [`glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20100):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-37)

  Источник: [ortho_rh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-33) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6fb27d5fd368371a).

  <a id="reading-method-capi_6fb27d5fd368371a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20107)

  **Форма вызова [`glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20107):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-37)

  Источник: [ortho_rh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-33) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20036) · [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6effd72bdbdc149).

  <a id="reading-method-capi_d6effd72bdbdc149"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20224)

  **Форма вызова [`glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20224):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_rh_no(input_box input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-25)

  Источник: [ortho_rh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-25) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0aa1247ddbac458f).

  <a id="reading-method-capi_0aa1247ddbac458f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20230)

  **Форма вызова [`glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20230):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_rh_zo(input_box input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-25)

  Источник: [ortho_rh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-25) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20200) · [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_155349e974cc0eb6).

  <a id="reading-method-capi_155349e974cc0eb6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13653)

  **Форма вызова [`glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13653):**

  ```lm2
  math.linear\cglm\glmc_ortho_default(input_aspect input_dest)
  ```

  **Реализация C:** [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-49)

  Источник: [cam.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-44) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e21b9a85d921a6).

  <a id="reading-method-capi_a0e21b9a85d921a6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13659)

  **Форма вызова [`glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13659):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_lh_no(input_aspect input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-43)

  Источник: [ortho_lh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-37) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fba5ab4663cc4efb).

  <a id="reading-method-capi_fba5ab4663cc4efb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13665)

  **Форма вызова [`glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13665):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_lh_zo(input_aspect input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-43)

  Источник: [ortho_lh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-37) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d031319db660fdfe).

  <a id="reading-method-capi_d031319db660fdfe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13671)

  **Форма вызова [`glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13671):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_rh_no(input_aspect input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-43)

  Источник: [ortho_rh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-37) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a1a1ca4d0b3fef3).

  <a id="reading-method-capi_6a1a1ca4d0b3fef3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13677)

  **Форма вызова [`glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13677):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_rh_zo(input_aspect input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-43)

  Источник: [ortho_rh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-37) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13647) · [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58b9c77814fbbfd9).

  <a id="reading-method-capi_58b9c77814fbbfd9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13494)

  **Форма вызова [`glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13494):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s(input_aspect input_size input_dest)
  ```

  **Реализация C:** [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-55)

  Источник: [cam.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-48) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a3fc657ece46677).

  <a id="reading-method-capi_5a3fc657ece46677"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13501)

  **Форма вызова [`glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13501):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-49)

  Источник: [ortho_lh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-41) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ff6e62a7d268c0b).

  <a id="reading-method-capi_7ff6e62a7d268c0b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13508)

  **Форма вызова [`glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13508):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-49)

  Источник: [ortho_lh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-41) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c45bc05c0b5f5ee8).

  <a id="reading-method-capi_c45bc05c0b5f5ee8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13515)

  **Форма вызова [`glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13515):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-49)

  Источник: [ortho_rh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-41) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b02f84a54d9389a).

  <a id="reading-method-capi_0b02f84a54d9389a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13522)

  **Форма вызова [`glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13522):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-49)

  Источник: [ortho_rh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-41) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13487) · [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1eec311aef6ee01).

  <a id="reading-method-capi_c1eec311aef6ee01"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13175)

  **Форма вызова [`glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13175):**

  ```lm2
  math.linear\cglm\glmc_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-13)

  Источник: [ortho_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5cadf38f3ab236f2).

  <a id="reading-method-capi_5cadf38f3ab236f2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13186)

  **Форма вызова [`glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13186):**

  ```lm2
  math.linear\cglm\glmc_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-13)

  Источник: [ortho_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f829ca7f5194739d).

  <a id="reading-method-capi_f829ca7f5194739d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13197)

  **Форма вызова [`glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13197):**

  ```lm2
  math.linear\cglm\glmc_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-13)

  Источник: [ortho_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fc2c14391ee74ba).

  <a id="reading-method-capi_4fc2c14391ee74ba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13208)

  **Форма вызова [`glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13208):**

  ```lm2
  math.linear\cglm\glmc_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Реализация C:** [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-13)

  Источник: [ortho_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13038) · [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf4fd96372c3436).

  <a id="reading-method-capi_9bf4fd96372c3436"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math.linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12449)

  возвращает соотношение сторон перспективной проекции

  **Форма вызова [`glm_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12449):**

  ```lm2
  math.linear\cglm\persp_aspect(input_proj)
  ```

  **Реализация в заголовке:** [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-44) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-37) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-44) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0369d40ebb0d315e).

  <a id="reading-method-capi_0369d40ebb0d315e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12455)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12455):**

  ```lm2
  math.linear\cglm\persp_aspect_lh_no(input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-438) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp_lh_no.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-430) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-438) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_485817b3aa1cd6b7).

  <a id="reading-method-capi_485817b3aa1cd6b7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12461)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12461):**

  ```lm2
  math.linear\cglm\persp_aspect_lh_zo(input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-431) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp_lh_zo.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-423) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-431) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_210cfbe50f1085d0).

  <a id="reading-method-capi_210cfbe50f1085d0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12467)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12467):**

  ```lm2
  math.linear\cglm\persp_aspect_rh_no(input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-438) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp_rh_no.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-430) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-438) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4f48a03e3a691572).

  <a id="reading-method-capi_4f48a03e3a691572"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12473)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12473):**

  ```lm2
  math.linear\cglm\persp_aspect_rh_zo(input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-433) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp_rh_zo.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-425) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-433) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85224c115c413598).

  <a id="reading-method-capi_85224c115c413598"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17387)

  разлагает усеченные значения перспективной проекции.

  **Форма вызова [`glm_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17387):**

  ```lm2
  math.linear\cglm\persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-463) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  Источник: [cam.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-450) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-463) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_375428a1a55411f3).

  <a id="reading-method-capi_375428a1a55411f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16966)

  разлагает далеко значение перспективной проекции.

  **Форма вызова [`glm_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16966):**

  ```lm2
  math.linear\cglm\persp_decomp_far(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-577) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  Источник: [cam.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-569) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-577) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd28a26fb552c99c).

  <a id="reading-method-capi_fd28a26fb552c99c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16973)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16973):**

  ```lm2
  math.linear\cglm\persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-372) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  Источник: [persp_lh_no.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-362) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-372) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_809bb97a291834de).

  <a id="reading-method-capi_809bb97a291834de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16981)

  разлагает дальнее значение перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16981):**

  ```lm2
  math.linear\cglm\persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-365) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  Источник: [persp_lh_zo.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-355) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-365) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ced23dc5159e2ec).

  <a id="reading-method-capi_2ced23dc5159e2ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16988)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16988):**

  ```lm2
  math.linear\cglm\persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-372) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  Источник: [persp_rh_no.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-362) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-372) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_742becf391f2261a).

  <a id="reading-method-capi_742becf391f2261a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16996)

  разлагает дальнее значение перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16996):**

  ```lm2
  math.linear\cglm\persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-367) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  Источник: [persp_rh_zo.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-357) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-367) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b582a6b3686268c).

  <a id="reading-method-capi_5b582a6b3686268c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17400)

  разлагает значения усеченной пирамиды перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17400):**

  ```lm2
  math.linear\cglm\persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-242) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  Источник: [persp_lh_no.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-227) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-242) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac9cd5869eb054e3).

  <a id="reading-method-capi_ac9cd5869eb054e3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17413)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17413):**

  ```lm2
  math.linear\cglm\persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-239) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  Источник: [persp_lh_zo.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-224) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-239) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f44a5b57f8ee4c8).

  <a id="reading-method-capi_9f44a5b57f8ee4c8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17037)

  разлагается вблизи значения перспективной проекции.

  **Форма вызова [`glm_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17037):**

  ```lm2
  math.linear\cglm\persp_decomp_near(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-597) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  Источник: [cam.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-589) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-597) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8920397baa7eca7d).

  <a id="reading-method-capi_8920397baa7eca7d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17044)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17044):**

  ```lm2
  math.linear\cglm\persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-386) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  Источник: [persp_lh_no.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-376) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-386) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76989286f05c7ca7).

  <a id="reading-method-capi_76989286f05c7ca7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17052)

  разлагает ближайшее значение перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17052):**

  ```lm2
  math.linear\cglm\persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-379) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  Источник: [persp_lh_zo.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-369) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-379) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_922e119386ef4fad).

  <a id="reading-method-capi_922e119386ef4fad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17059)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17059):**

  ```lm2
  math.linear\cglm\persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-386) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  Источник: [persp_rh_no.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-376) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-386) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf8030afa76202cf).

  <a id="reading-method-capi_bf8030afa76202cf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17067)

  разлагает ближайшее значение перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17067):**

  ```lm2
  math.linear\cglm\persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-381) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  Источник: [persp_rh_zo.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-371) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-381) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5187fb000d2bb2c4).

  <a id="reading-method-capi_5187fb000d2bb2c4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17426)

  разлагает значения усеченной пирамиды перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17426):**

  ```lm2
  math.linear\cglm\persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-242) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  Источник: [persp_rh_no.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-227) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-242) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ee70d3c6c1ac3e9).

  <a id="reading-method-capi_7ee70d3c6c1ac3e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17439)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17439):**

  ```lm2
  math.linear\cglm\persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-239) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  Источник: [persp_rh_zo.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-224) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-239) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62951facf50a1a72).

  <a id="reading-method-capi_62951facf50a1a72"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17115)

  разлагает левые и правые значения перспективной проекции. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17115):**

  ```lm2
  math.linear\cglm\persp_decomp_x(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-509) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  Источник: [cam.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-499) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-509) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f59c698f52d76d37).

  <a id="reading-method-capi_f59c698f52d76d37"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17124)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17124):**

  ```lm2
  math.linear\cglm\persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-298) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  Источник: [persp_lh_no.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-286) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-298) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d74dff2aca5b2223).

  <a id="reading-method-capi_d74dff2aca5b2223"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17132)

  разлагает левые и правые значения перспективной проекции (ZO). x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17132):**

  ```lm2
  math.linear\cglm\persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-293) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  Источник: [persp_lh_zo.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-283) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-293) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f9728b1acac1658).

  <a id="reading-method-capi_8f9728b1acac1658"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17141)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17141):**

  ```lm2
  math.linear\cglm\persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-298) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  Источник: [persp_rh_no.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-286) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-298) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b69424bfd742bcdb).

  <a id="reading-method-capi_b69424bfd742bcdb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17149)

  разлагает левые и правые значения перспективной проекции (ZO). x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17149):**

  ```lm2
  math.linear\cglm\persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-293) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  Источник: [persp_rh_zo.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-283) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-293) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e40fa2e0a4374f6f).

  <a id="reading-method-capi_e40fa2e0a4374f6f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17279)

  разлагает верхние и нижние значения перспективной проекции. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17279):**

  ```lm2
  math.linear\cglm\persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-533) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  Источник: [cam.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-523) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-533) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b053727468b81b9).

  <a id="reading-method-capi_1b053727468b81b9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17288)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17288):**

  ```lm2
  math.linear\cglm\persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-324) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  Источник: [persp_lh_no.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-312) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-324) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a26a4420a5d79d8).

  <a id="reading-method-capi_5a26a4420a5d79d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17297)

  разлагает верхние и нижние значения перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17297):**

  ```lm2
  math.linear\cglm\persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-318) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  Источник: [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-306) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-318) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2264562e13001527).

  <a id="reading-method-capi_2264562e13001527"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17306)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17306):**

  ```lm2
  math.linear\cglm\persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-324) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  Источник: [persp_rh_no.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-312) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-324) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b79daab582a304d).

  <a id="reading-method-capi_0b79daab582a304d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17315)

  разлагает верхние и нижние значения перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17315):**

  ```lm2
  math.linear\cglm\persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-319) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  Источник: [persp_rh_zo.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-307) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-319) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e6c05be71ac3a5c).

  <a id="reading-method-capi_2e6c05be71ac3a5c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17196)

  разлагает ближние и дальние значения перспективной проекции. z означает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17196):**

  ```lm2
  math.linear\cglm\persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-557) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  Источник: [cam.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-547) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-557) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01f4877c4b967757).

  <a id="reading-method-capi_01f4877c4b967757"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17205)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17205):**

  ```lm2
  math.linear\cglm\persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-350) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  Источник: [persp_lh_no.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-338) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-350) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ba10b23158103b9).

  <a id="reading-method-capi_3ba10b23158103b9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17214)

  разлагает ближние и дальние значения перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17214):**

  ```lm2
  math.linear\cglm\persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-343) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  Источник: [persp_lh_zo.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-331) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-343) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b964ce83fafe020).

  <a id="reading-method-capi_7b964ce83fafe020"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17223)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17223):**

  ```lm2
  math.linear\cglm\persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-350) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  Источник: [persp_rh_no.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-338) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-350) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2bc57f4d11723206).

  <a id="reading-method-capi_2bc57f4d11723206"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17232)

  разлагает ближние и дальние значения перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17232):**

  ```lm2
  math.linear\cglm\persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-345) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  Источник: [persp_rh_zo.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-333) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-345) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_073ccc7a9c527c90).

  <a id="reading-method-capi_073ccc7a9c527c90"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16791)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16791):**

  ```lm2
  math.linear\cglm\persp_decompv(input_proj input_dest)
  ```

  **Реализация в заголовке:** [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-487) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  Источник: [cam.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-478) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-487) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5492bf7b5717afdd).

  <a id="reading-method-capi_5492bf7b5717afdd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16799)

  разлагает значения усеченной пирамиды перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16799):**

  ```lm2
  math.linear\cglm\persp_decompv_lh_no(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-281) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  Источник: [persp_lh_no.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-270) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-281) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ae1dcc7e21b95ad).

  <a id="reading-method-capi_2ae1dcc7e21b95ad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16807)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16807):**

  ```lm2
  math.linear\cglm\persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-278) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  Источник: [persp_lh_zo.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-267) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-278) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_398ae00b3a4633a8).

  <a id="reading-method-capi_398ae00b3a4633a8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16815)

  разлагает значения усеченной пирамиды перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16815):**

  ```lm2
  math.linear\cglm\persp_decompv_rh_no(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-281) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  Источник: [persp_rh_no.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-270) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-281) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eeabcc36ea8c5b8a).

  <a id="reading-method-capi_eeabcc36ea8c5b8a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16823)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16823):**

  ```lm2
  math.linear\cglm\persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-278) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  Источник: [persp_rh_zo.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-267) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-278) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99f1ee088b44d589).

  <a id="reading-method-capi_99f1ee088b44d589"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12479)

  возвращает угол field зрения по оси Y (в радианах)

  **Форма вызова [`glm_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12479):**

  ```lm2
  math.linear\cglm\persp_fovy(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-33) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-23) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=ru#line-33) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f24841ef5aaf1b9).

  <a id="reading-method-capi_8f24841ef5aaf1b9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12486)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12486):**

  ```lm2
  math.linear\cglm\persp_fovy_lh_no(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-426) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp_lh_no.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-415) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-426) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_386d98dda3b42c53).

  <a id="reading-method-capi_386d98dda3b42c53"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12493)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12493):**

  ```lm2
  math.linear\cglm\persp_fovy_lh_zo(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-419) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp_lh_zo.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-408) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-419) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2d24c4abe3000bf).

  <a id="reading-method-capi_f2d24c4abe3000bf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12500)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12500):**

  ```lm2
  math.linear\cglm\persp_fovy_rh_no(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-426) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp_rh_no.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-415) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-426) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6c328f50e3318fa).

  <a id="reading-method-capi_b6c328f50e3318fa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12507)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12507):**

  ```lm2
  math.linear\cglm\persp_fovy_rh_zo(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-421) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  Источник: [persp_rh_zo.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-410) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-421) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74f34930d9aae3f3).

  <a id="reading-method-capi_74f34930d9aae3f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17569)

  возвращает размеры ближней и дальней плоскостей перспективной проекции

  **Форма вызова [`glm_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17569):**

  ```lm2
  math.linear\cglm\persp_sizes(input_proj input_fovy input_dest)
  ```

  <a id="worked-capi_c714d345ca6470db"></a>
  **Пример на LMX · `glm_persp_sizes`**

  Посчитаем вызовы `persp_sizes` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math.linear\cglm\persp_sizes(proj fovy dest)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-618) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  Источник: [cam.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-609) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=ru#line-618) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c714d345ca6470db).

  <a id="reading-method-capi_c714d345ca6470db"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17578)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17578):**

  ```lm2
  math.linear\cglm\persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-401) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  Источник: [persp_lh_no.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-390) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-401) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c6632b28d3138d4b).

  <a id="reading-method-capi_c6632b28d3138d4b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17587)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17587):**

  ```lm2
  math.linear\cglm\persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-394) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  Источник: [persp_lh_zo.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-383) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-394) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85b979a5cdb27c17).

  <a id="reading-method-capi_85b979a5cdb27c17"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17596)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17596):**

  ```lm2
  math.linear\cglm\persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-401) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  Источник: [persp_rh_no.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-390) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-401) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c19e6f1dfbff8ca7).

  <a id="reading-method-capi_c19e6f1dfbff8ca7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17605)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17605):**

  ```lm2
  math.linear\cglm\persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-396) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  Источник: [persp_rh_zo.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-385) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-396) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6c8e025850d8495).

  <a id="reading-method-capi_e6c8e025850d8495"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12398)

  **Форма вызова [`glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12398):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect(input_proj)
  ```

  **Реализация C:** [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-175)

  Источник: [cam.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-132) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa7ad9cee9b78bcc).

  <a id="reading-method-capi_aa7ad9cee9b78bcc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12403)

  **Форма вызова [`glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12403):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect_lh_no(input_proj)
  ```

  **Реализация C:** [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-114)

  Источник: [persp_lh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-86) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5ca87aa9e75aca9).

  <a id="reading-method-capi_e5ca87aa9e75aca9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12408)

  **Форма вызова [`glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12408):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect_lh_zo(input_proj)
  ```

  **Реализация C:** [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-114)

  Источник: [persp_lh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-86) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee80db376f5c22e6).

  <a id="reading-method-capi_ee80db376f5c22e6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12413)

  **Форма вызова [`glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12413):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect_rh_no(input_proj)
  ```

  **Реализация C:** [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-114)

  Источник: [persp_rh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-86) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62ddf01de14f30e5).

  <a id="reading-method-capi_62ddf01de14f30e5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12418)

  **Форма вызова [`glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12418):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect_rh_zo(input_proj)
  ```

  **Реализация C:** [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-114)

  Источник: [persp_rh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-86) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f3d0dc8df28942f).

  <a id="reading-method-capi_0f3d0dc8df28942f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17331)

  **Форма вызова [`glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17331):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-115)

  Источник: [cam.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-88) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6cb8d53e5a06e3a6).

  <a id="reading-method-capi_6cb8d53e5a06e3a6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16935)

  **Форма вызова [`glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16935):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far(input_proj input_farZ)
  ```

  **Реализация C:** [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-157)

  Источник: [cam.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-120) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b192a63460cdabe6).

  <a id="reading-method-capi_b192a63460cdabe6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16941)

  **Форма вызова [`glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16941):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Реализация C:** [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-90)

  Источник: [persp_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-70) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b2735501018fcfd).

  <a id="reading-method-capi_2b2735501018fcfd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16947)

  **Форма вызова [`glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16947):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Реализация C:** [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-90)

  Источник: [persp_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-70) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af08a9f8fddc6822).

  <a id="reading-method-capi_af08a9f8fddc6822"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16953)

  **Форма вызова [`glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16953):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Реализация C:** [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-90)

  Источник: [persp_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-70) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87f2a9faa1c3b698).

  <a id="reading-method-capi_87f2a9faa1c3b698"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16959)

  **Форма вызова [`glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16959):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Реализация C:** [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-90)

  Источник: [persp_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-70) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16929) · [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee943502e2167a17).

  <a id="reading-method-capi_ee943502e2167a17"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17342)

  **Форма вызова [`glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17342):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-51)

  Источник: [persp_lh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-41) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58d785af761b6ee1).

  <a id="reading-method-capi_58d785af761b6ee1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17353)

  **Форма вызова [`glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17353):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-51)

  Источник: [persp_lh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-41) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58263120bfdcdeb9).

  <a id="reading-method-capi_58263120bfdcdeb9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17006)

  **Форма вызова [`glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17006):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near(input_proj input_nearZ)
  ```

  **Реализация C:** [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-163)

  Источник: [cam.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-124) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96f0ae5df0396c7e).

  <a id="reading-method-capi_96f0ae5df0396c7e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17012)

  **Форма вызова [`glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17012):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Реализация C:** [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-96)

  Источник: [persp_lh_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-74) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6417a1a299655a5d).

  <a id="reading-method-capi_6417a1a299655a5d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17018)

  **Форма вызова [`glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17018):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Реализация C:** [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-96)

  Источник: [persp_lh_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-74) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_797536470fae2a0e).

  <a id="reading-method-capi_797536470fae2a0e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17024)

  **Форма вызова [`glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17024):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Реализация C:** [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-96)

  Источник: [persp_rh_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-74) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a07f1b5bb09b2f37).

  <a id="reading-method-capi_a07f1b5bb09b2f37"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17030)

  **Форма вызова [`glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17030):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Реализация C:** [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-96)

  Источник: [persp_rh_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-74) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17000) · [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a6caad036a6391f).

  <a id="reading-method-capi_9a6caad036a6391f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17364)

  **Форма вызова [`glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17364):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-51)

  Источник: [persp_rh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-41) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d83be62c5e94f65).

  <a id="reading-method-capi_4d83be62c5e94f65"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17375)

  **Форма вызова [`glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17375):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-51)

  Источник: [persp_rh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-41) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17320) · [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33d8efaaba85e9a7).

  <a id="reading-method-capi_33d8efaaba85e9a7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17079)

  **Форма вызова [`glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17079):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x(input_proj input_left input_right)
  ```

  **Реализация C:** [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-133)

  Источник: [cam.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-102) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d3d1aa3769bb286f).

  <a id="reading-method-capi_d3d1aa3769bb286f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17086)

  **Форма вызова [`glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17086):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Реализация C:** [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-66)

  Источник: [persp_lh_no.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-52) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_268cf4ae4a00572d).

  <a id="reading-method-capi_268cf4ae4a00572d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17093)

  **Форма вызова [`glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17093):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Реализация C:** [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-66)

  Источник: [persp_lh_zo.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-52) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2c25b736358b783).

  <a id="reading-method-capi_e2c25b736358b783"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17100)

  **Форма вызова [`glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17100):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Реализация C:** [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-66)

  Источник: [persp_rh_no.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-52) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f4ea809623282189).

  <a id="reading-method-capi_f4ea809623282189"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17107)

  **Форма вызова [`glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17107):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Реализация C:** [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-66)

  Источник: [persp_rh_zo.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-52) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17072) · [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cba00fcb1c58fada).

  <a id="reading-method-capi_cba00fcb1c58fada"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17243)

  **Форма вызова [`glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17243):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Реализация C:** [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-141)

  Источник: [cam.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-108) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-141)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06f06110195b8425).

  <a id="reading-method-capi_06f06110195b8425"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17250)

  **Форма вызова [`glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17250):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Реализация C:** [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-74)

  Источник: [persp_lh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-58) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9abdb0fa3b82985a).

  <a id="reading-method-capi_9abdb0fa3b82985a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17257)

  **Форма вызова [`glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17257):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Реализация C:** [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-74)

  Источник: [persp_lh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-58) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8e05ab67a344204).

  <a id="reading-method-capi_e8e05ab67a344204"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17264)

  **Форма вызова [`glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17264):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Реализация C:** [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-74)

  Источник: [persp_rh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-58) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28d50dabc324742c).

  <a id="reading-method-capi_28d50dabc324742c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17271)

  **Форма вызова [`glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17271):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Реализация C:** [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-74)

  Источник: [persp_rh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-58) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17236) · [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_407a303446be4c44).

  <a id="reading-method-capi_407a303446be4c44"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17160)

  **Форма вызова [`glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17160):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-149)

  Источник: [cam.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-114) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3f6597dfdec7c87b).

  <a id="reading-method-capi_3f6597dfdec7c87b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17167)

  **Форма вызова [`glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17167):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-82)

  Источник: [persp_lh_no.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-64) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_106087bb9c42b7ee).

  <a id="reading-method-capi_106087bb9c42b7ee"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17174)

  **Форма вызова [`glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17174):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-82)

  Источник: [persp_lh_zo.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-64) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5421415b49d247c5).

  <a id="reading-method-capi_5421415b49d247c5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17181)

  **Форма вызова [`glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17181):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-82)

  Источник: [persp_rh_no.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-64) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c9af5c2f93812d34).

  <a id="reading-method-capi_c9af5c2f93812d34"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17188)

  **Форма вызова [`glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17188):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация C:** [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-82)

  Источник: [persp_rh_zo.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-64) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17153) · [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_605a0f13b7b9ee60).

  <a id="reading-method-capi_605a0f13b7b9ee60"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16760)

  **Форма вызова [`glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16760):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv(input_proj input_dest)
  ```

  **Реализация C:** [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-127)

  Источник: [cam.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-98) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20e203d607945ee2).

  <a id="reading-method-capi_20e203d607945ee2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16766)

  **Форма вызова [`glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16766):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv_lh_no(input_proj input_dest)
  ```

  **Реализация C:** [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-60)

  Источник: [persp_lh_no.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-48) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_749e96f47b54a78a).

  <a id="reading-method-capi_749e96f47b54a78a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16772)

  **Форма вызова [`glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16772):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Реализация C:** [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-60)

  Источник: [persp_lh_zo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-48) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c41b8b0210d4db6).

  <a id="reading-method-capi_9c41b8b0210d4db6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16778)

  **Форма вызова [`glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16778):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv_rh_no(input_proj input_dest)
  ```

  **Реализация C:** [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-60)

  Источник: [persp_rh_no.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-48) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b440d91077eaee9f).

  <a id="reading-method-capi_b440d91077eaee9f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16784)

  **Форма вызова [`glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16784):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Реализация C:** [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-60)

  Источник: [persp_rh_zo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-48) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16754) · [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b314382b0a4938b7).

  <a id="reading-method-capi_b314382b0a4938b7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12423)

  **Форма вызова [`glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12423):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy(input_proj)
  ```

  **Реализация C:** [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-169)

  Источник: [cam.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-128) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13d0411901241939).

  <a id="reading-method-capi_13d0411901241939"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12428)

  **Форма вызова [`glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12428):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy_lh_no(input_proj)
  ```

  **Реализация C:** [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-108)

  Источник: [persp_lh_no.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-82) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c7c3e9b277062d6).

  <a id="reading-method-capi_5c7c3e9b277062d6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12433)

  **Форма вызова [`glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12433):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy_lh_zo(input_proj)
  ```

  **Реализация C:** [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-108)

  Источник: [persp_lh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-82) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e923376086f04ea).

  <a id="reading-method-capi_0e923376086f04ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12438)

  **Форма вызова [`glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12438):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy_rh_no(input_proj)
  ```

  **Реализация C:** [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-108)

  Источник: [persp_rh_no.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-82) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_75380f36c7e3cee9).

  <a id="reading-method-capi_75380f36c7e3cee9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12443)

  **Форма вызова [`glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12443):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy_rh_zo(input_proj)
  ```

  **Реализация C:** [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-108)

  Источник: [persp_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-82) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12393) · [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a51c4eacd46db29).

  <a id="reading-method-capi_5a51c4eacd46db29"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17533)

  **Форма вызова [`glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17533):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-181)

  Источник: [cam.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=ru#line-136) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4cf1e9c6c56ba2d).

  <a id="reading-method-capi_e4cf1e9c6c56ba2d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17540)

  **Форма вызова [`glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17540):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-102)

  Источник: [persp_lh_no.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-78) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df693b61582f5025).

  <a id="reading-method-capi_df693b61582f5025"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17547)

  **Форма вызова [`glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17547):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-102)

  Источник: [persp_lh_zo.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-78) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f05a1a27100ec86b).

  <a id="reading-method-capi_f05a1a27100ec86b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17554)

  **Форма вызова [`glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17554):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-102)

  Источник: [persp_rh_no.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-78) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4bf6ecc81d0e47f7).

  <a id="reading-method-capi_4bf6ecc81d0e47f7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17561)

  **Форма вызова [`glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17561):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  **Реализация C:** [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-102)

  Источник: [persp_rh_zo.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-78) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17525) · [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b076ed879eb2320).

  <a id="reading-method-capi_0b076ed879eb2320"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Преобразованные координаты; `glms_*` возвращает их значением. |

- [`math.linear\project`](../../docs/core_catalog/bindings/math.lm2#L21002)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project`](../../docs/core_catalog/bindings/math.lm2#L21002):**

  ```lm2
  math.linear\cglm\project(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-109) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959)

  Источник: [project.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-95) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959) · [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-109) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_183565c8c63aed11).

  <a id="reading-method-capi_183565c8c63aed11"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L21011)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project_no`](../../docs/core_catalog/bindings/math.lm2#L21011):**

  ```lm2
  math.linear\cglm\project_no(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-71) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959)

  Источник: [project_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-57) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959) · [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-71) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_230a55218a272d8d).

  <a id="reading-method-capi_230a55218a272d8d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L20881)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z`](../../docs/core_catalog/bindings/math.lm2#L20881):**

  ```lm2
  math.linear\cglm\project_z(input_v input_m)
  ```

  <a id="worked-capi_e7b934b3f2519d6d"></a>
  **Пример на LMX · `glm_project_z`**

  Измерим отклонение результата `project_z` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\project_z(v m), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-131) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872)

  Источник: [project.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-117) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872) · [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-131) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7b934b3f2519d6d).

  <a id="reading-method-capi_e7b934b3f2519d6d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20889)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20889):**

  ```lm2
  math.linear\cglm\project_z_no(input_v input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-100) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872)

  Источник: [project_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-86) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872) · [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-100) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a1cb0e02f1ff8b6).

  <a id="reading-method-capi_5a1cb0e02f1ff8b6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20897)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20897):**

  ```lm2
  math.linear\cglm\project_z_zo(input_v input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-102) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872)

  Источник: [project_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-88) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872) · [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-102) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20872)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66e1f3583cc16c29).

  <a id="reading-method-capi_66e1f3583cc16c29"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L21020)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project_zo`](../../docs/core_catalog/bindings/math.lm2#L21020):**

  ```lm2
  math.linear\cglm\project_zo(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-71) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959)

  Источник: [project_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-57) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959) · [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-71) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2aab7c6d9b0e6c78).

  <a id="reading-method-capi_2aab7c6d9b0e6c78"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L21029)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unproject`](../../docs/core_catalog/bindings/math.lm2#L21029):**

  ```lm2
  math.linear\cglm\unproject(input_pos input_m input_vp input_dest)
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

  **Реализация в заголовке:** [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-89) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959)

  Источник: [project.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-63) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959) · [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-89) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f01cfecb13423a7).

  <a id="reading-method-capi_9f01cfecb13423a7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20937)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20937):**

  ```lm2
  math.linear\cglm\unprojecti(input_pos input_invMat input_vp input_dest)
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

  **Реализация в заголовке:** [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-55) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902)

  Источник: [project.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-27) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902) · [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-55) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_160fee9353bf789c).

  <a id="reading-method-capi_160fee9353bf789c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20946)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20946):**

  ```lm2
  math.linear\cglm\unprojecti_no(input_pos input_invMat input_vp input_dest)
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

  **Реализация в заголовке:** [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-44) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902)

  Источник: [project_no.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-16) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902) · [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=ru#line-44) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9338f4e61c9e9b47).

  <a id="reading-method-capi_9338f4e61c9e9b47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20955)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20955):**

  ```lm2
  math.linear\cglm\unprojecti_zo(input_pos input_invMat input_vp input_dest)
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

  **Реализация в заголовке:** [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-44) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902)

  Источник: [project_zo.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-16) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902) · [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=ru#line-44) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c967b46159212d03).

  <a id="reading-method-capi_c967b46159212d03"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L20969)

  **Форма вызова [`glmc_project`](../../docs/core_catalog/bindings/math.lm2#L20969):**

  ```lm2
  math.linear\cglm\glmc_project(input_pos input_m input_vp input_dest)
  ```

  **Реализация C:** [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-25)

  Источник: [project.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-26) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959) · [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e99ecb9f11f4c07).

  <a id="reading-method-capi_0e99ecb9f11f4c07"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L20977)

  **Форма вызова [`glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L20977):**

  ```lm2
  math.linear\cglm\glmc_project_no(input_pos input_m input_vp input_dest)
  ```

  **Реализация C:** [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-19)

  Источник: [project_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=ru#line-22) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959) · [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62b54576825777f7).

  <a id="reading-method-capi_62b54576825777f7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L20856)

  **Форма вызова [`glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L20856):**

  ```lm2
  math.linear\cglm\glmc_project_z(input_pos input_m)
  ```

  **Реализация C:** [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-31)

  Источник: [project.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-30) · [LMX adapter: math.lm2:20849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20849) · [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7a1c175459340c1).

  <a id="reading-method-capi_e7a1c175459340c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20862)

  **Форма вызова [`glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20862):**

  ```lm2
  math.linear\cglm\glmc_project_z_no(input_pos input_m)
  ```

  **Реализация C:** [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-25)

  Источник: [project_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=ru#line-26) · [LMX adapter: math.lm2:20849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20849) · [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b7eb401ce302191).

  <a id="reading-method-capi_4b7eb401ce302191"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20868)

  **Форма вызова [`glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20868):**

  ```lm2
  math.linear\cglm\glmc_project_z_zo(input_pos input_m)
  ```

  **Реализация C:** [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-25)

  Источник: [project_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=ru#line-26) · [LMX adapter: math.lm2:20849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20849) · [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97bef63ec98e47b0).

  <a id="reading-method-capi_97bef63ec98e47b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L20985)

  **Форма вызова [`glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L20985):**

  ```lm2
  math.linear\cglm\glmc_project_zo(input_pos input_m input_vp input_dest)
  ```

  **Реализация C:** [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-19)

  Источник: [project_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=ru#line-22) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959) · [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_688c8668beb3df89).

  <a id="reading-method-capi_688c8668beb3df89"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L20993)

  **Форма вызова [`glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L20993):**

  ```lm2
  math.linear\cglm\glmc_unproject(input_pos input_m input_vp input_dest)
  ```

  **Реализация C:** [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-19)

  Источник: [project.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-22) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20959) · [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74480b0dd0f85e38).

  <a id="reading-method-capi_74480b0dd0f85e38"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20912)

  **Форма вызова [`glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20912):**

  ```lm2
  math.linear\cglm\glmc_unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  **Реализация C:** [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-13)

  Источник: [project.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-18) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902) · [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc471cf25e5e9877).

  <a id="reading-method-capi_bc471cf25e5e9877"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20920)

  **Форма вызова [`glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20920):**

  ```lm2
  math.linear\cglm\glmc_unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  **Реализация C:** [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-13)

  Источник: [project_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=ru#line-18) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902) · [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_123af4bd2580fe54).

  <a id="reading-method-capi_123af4bd2580fe54"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20928)

  **Форма вызова [`glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20928):**

  ```lm2
  math.linear\cglm\glmc_unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  **Реализация C:** [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-13)

  Источник: [project_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=ru#line-18) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20902) · [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b73cd4f5f9408a63).

  <a id="reading-method-capi_b73cd4f5f9408a63"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
