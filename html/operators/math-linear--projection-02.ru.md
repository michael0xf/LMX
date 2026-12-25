# Камеры и проекции — 2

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


<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |

- [`math.linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26788)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26788):**

  ```lm2
  math.linear\cglm\glms_look_anyup_lh_zo(input_eye input_dir)
  ```

  <a id="worked-capi_09740d3b64c3e7a9"></a>
  **Пример на LMX · `glms_look_anyup_lh_zo`**

  Соберём входные данные для `glms_look_anyup_lh_zo` в одном описании метода.

  ```lm2
  ReadGlmsLookAnyupLhZo:
      eye :math.linear\cglm\vec3s
      dir :math.linear\cglm\vec3s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_look_anyup_lh_zo(eye dir)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  Источник: [view_lh_zo.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-69) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764) · [view_lh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09740d3b64c3e7a9).

  <a id="reading-method-capi_09740d3b64c3e7a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26796)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26796):**

  ```lm2
  math.linear\cglm\glms_look_anyup_rh_no(input_eye input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  Источник: [view_rh_no.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-69) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764) · [view_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b8d3e73eaa63d79).

  <a id="reading-method-capi_7b8d3e73eaa63d79"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26804)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26804):**

  ```lm2
  math.linear\cglm\glms_look_anyup_rh_zo(input_eye input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  Источник: [view_rh_zo.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-69) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764) · [view_rh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26764)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ffe9a17e279dc06).

  <a id="reading-method-capi_0ffe9a17e279dc06"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26826)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26826):**

  ```lm2
  math.linear\cglm\glms_look_lh_no(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  Источник: [view_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-45) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808) · [view_lh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a8bc0b2cb215c6a).

  <a id="reading-method-capi_9a8bc0b2cb215c6a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26835)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26835):**

  ```lm2
  math.linear\cglm\glms_look_lh_zo(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  Источник: [view_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-45) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808) · [view_lh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6af50cad745f7032).

  <a id="reading-method-capi_6af50cad745f7032"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26844)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26844):**

  ```lm2
  math.linear\cglm\glms_look_rh_no(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  Источник: [view_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-45) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808) · [view_rh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40a0b0707f7dac41).

  <a id="reading-method-capi_40a0b0707f7dac41"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26853)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26853):**

  ```lm2
  math.linear\cglm\glms_look_rh_zo(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  Источник: [view_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-45) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808) · [view_rh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26808)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cbf4a7a5724b4678).

  <a id="reading-method-capi_cbf4a7a5724b4678"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L26724)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L26724):**

  ```lm2
  math.linear\cglm\glms_lookat(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [cam.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-359) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  Источник: [cam.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-346) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715) · [cam.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-359) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43f0acc7e99bbd3a).

  <a id="reading-method-capi_43f0acc7e99bbd3a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26733)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26733):**

  ```lm2
  math.linear\cglm\glms_lookat_lh_no(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  Источник: [view_lh_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-24) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715) · [view_lh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0370c64d648e127b).

  <a id="reading-method-capi_0370c64d648e127b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26742)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26742):**

  ```lm2
  math.linear\cglm\glms_lookat_lh_zo(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  Источник: [view_lh_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-24) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715) · [view_lh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a217275c227707ac).

  <a id="reading-method-capi_a217275c227707ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26751)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26751):**

  ```lm2
  math.linear\cglm\glms_lookat_rh_no(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  Источник: [view_rh_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-24) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715) · [view_rh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9412f11cb0b87e89).

  <a id="reading-method-capi_9412f11cb0b87e89"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26760)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26760):**

  ```lm2
  math.linear\cglm\glms_lookat_rh_zo(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  Источник: [view_rh_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-24) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715) · [view_rh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26715)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6f9461059b5c6ac).

  <a id="reading-method-capi_b6f9461059b5c6ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |

- [`math.linear\glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L9201)

  настроить матрицу ортогональной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L9201):**

  ```lm2
  math.linear\cglm\glms_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-127) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [cam.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-114) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [cam.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-127) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1140c4b5192df8f).

  <a id="reading-method-capi_f1140c4b5192df8f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L27154)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L27154):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb(input_box)
  ```

  <a id="worked-capi_cb08f8681bfadbe0"></a>
  **Пример на LMX · `glms_ortho_aabb`**

  Соберём входные данные для `glms_ortho_aabb` в одном описании метода.

  ```lm2
  ReadGlmsOrthoAabb:
      box :@[]math.linear\cglm\vec3s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_ortho_aabb(box)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-151) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  Источник: [cam.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-141) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147) · [cam.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-151) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb08f8681bfadbe0).

  <a id="reading-method-capi_cb08f8681bfadbe0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27162)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27162):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_lh_no(input_box)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  Источник: [ortho_lh_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-53) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147) · [ortho_lh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09697bbe411254c5).

  <a id="reading-method-capi_09697bbe411254c5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27170)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27170):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_lh_zo(input_box)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  Источник: [ortho_lh_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-53) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147) · [ortho_lh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10aa8b6f459b1a4e).

  <a id="reading-method-capi_10aa8b6f459b1a4e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L21853)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L21853):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-174) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [cam.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-163) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [cam.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-174) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec946bf0b253f641).

  <a id="reading-method-capi_ec946bf0b253f641"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21862)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21862):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_lh_no(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [ortho_lh_no.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-75) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [ortho_lh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd9958621b510a50).

  <a id="reading-method-capi_cd9958621b510a50"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21871)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21871):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_lh_zo(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [ortho_lh_zo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-75) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2cc4bbab08e89593).

  <a id="reading-method-capi_2cc4bbab08e89593"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21880)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21880):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_rh_no(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [ortho_rh_no.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-75) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [ortho_rh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8241b7afb8de84a).

  <a id="reading-method-capi_f8241b7afb8de84a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21889)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21889):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_rh_zo(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [ortho_rh_zo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-75) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [ortho_rh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_029490eed82abf94).

  <a id="reading-method-capi_029490eed82abf94"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21897)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21897):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-197) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [cam.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-186) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [cam.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-197) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf0825ce942ed326).

  <a id="reading-method-capi_bf0825ce942ed326"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21906)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21906):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_lh_no(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [ortho_lh_no.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-98) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [ortho_lh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2d8ac2724d762ce).

  <a id="reading-method-capi_b2d8ac2724d762ce"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21915)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21915):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_lh_zo(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [ortho_lh_zo.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-98) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [ortho_lh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc4ede751d3b5e3d).

  <a id="reading-method-capi_fc4ede751d3b5e3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21924)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21924):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_rh_no(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [ortho_rh_no.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-98) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [ortho_rh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b0c9cab8557f9e3f).

  <a id="reading-method-capi_b0c9cab8557f9e3f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21933)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21933):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_rh_zo(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  Источник: [ortho_rh_zo.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-98) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844) · [ortho_rh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8d5eac1a464db33).

  <a id="reading-method-capi_a8d5eac1a464db33"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27178)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27178):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_rh_no(input_box)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  Источник: [ortho_rh_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-53) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147) · [ortho_rh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba57767fe61810ff).

  <a id="reading-method-capi_ba57767fe61810ff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27186)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27186):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_rh_zo(input_box)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  Источник: [ortho_rh_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-53) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147) · [ortho_rh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a08ed77a99e538eb).

  <a id="reading-method-capi_a08ed77a99e538eb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L8914)

  настроить матрицу ортогональной проекции единицы

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L8914):**

  ```lm2
  math.linear\cglm\glms_ortho_default(input_aspect)
  ```

  **Реализация в заголовке:** [cam.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-217) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [cam.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-209) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [cam.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-217) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26fb6b9d3dd4f2c6).

  <a id="reading-method-capi_26fb6b9d3dd4f2c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8921)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8921):**

  ```lm2
  math.linear\cglm\glms_ortho_default_lh_no(input_aspect)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [ortho_lh_no.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-121) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [ortho_lh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c0081e6306049c67).

  <a id="reading-method-capi_c0081e6306049c67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8928)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8928):**

  ```lm2
  math.linear\cglm\glms_ortho_default_lh_zo(input_aspect)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [ortho_lh_zo.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-121) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [ortho_lh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a1681fcd0fae9fe).

  <a id="reading-method-capi_7a1681fcd0fae9fe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8935)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8935):**

  ```lm2
  math.linear\cglm\glms_ortho_default_rh_no(input_aspect)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [ortho_rh_no.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-121) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [ortho_rh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_070dc813de3d8a90).

  <a id="reading-method-capi_070dc813de3d8a90"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8942)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8942):**

  ```lm2
  math.linear\cglm\glms_ortho_default_rh_zo(input_aspect)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [ortho_rh_zo.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-121) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [ortho_rh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73362d7bf4721d32).

  <a id="reading-method-capi_73362d7bf4721d32"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L8867)

  настроить матрицу ортогональной проекции с заданным размером CUBE

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L8867):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s(input_aspect input_size)
  ```

  **Реализация в заголовке:** [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-238) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  Источник: [cam.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-229) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859) · [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-238) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23cdee86e89495ed).

  <a id="reading-method-capi_23cdee86e89495ed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8876)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8876):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_lh_no(input_aspect input_size)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  Источник: [ortho_lh_no.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-137) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859) · [ortho_lh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ab0639acd51f4b73).

  <a id="reading-method-capi_ab0639acd51f4b73"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8885)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8885):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_lh_zo(input_aspect input_size)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  Источник: [ortho_lh_zo.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-137) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859) · [ortho_lh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9233f7ad1040bbb2).

  <a id="reading-method-capi_9233f7ad1040bbb2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8894)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8894):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_rh_no(input_aspect input_size)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  Источник: [ortho_rh_no.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-137) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859) · [ortho_rh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09061111d44b5cd7).

  <a id="reading-method-capi_09061111d44b5cd7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8903)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8903):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_rh_zo(input_aspect input_size)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  Источник: [ortho_rh_zo.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-137) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859) · [ortho_rh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a7a5a0f1deca5d8).

  <a id="reading-method-capi_9a7a5a0f1deca5d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9213)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9213):**

  ```lm2
  math.linear\cglm\glms_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [ortho_lh_no.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-30) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [ortho_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f1384d8f738880e).

  <a id="reading-method-capi_1f1384d8f738880e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9225)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9225):**

  ```lm2
  math.linear\cglm\glms_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [ortho_lh_zo.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-30) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [ortho_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3bdc9037988ac585).

  <a id="reading-method-capi_3bdc9037988ac585"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9237)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9237):**

  ```lm2
  math.linear\cglm\glms_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [ortho_rh_no.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-30) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [ortho_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6c2cc7df2681f75c).

  <a id="reading-method-capi_6c2cc7df2681f75c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9249)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9249):**

  ```lm2
  math.linear\cglm\glms_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  Источник: [ortho_rh_zo.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-30) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129) · [ortho_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1401b99b2956009).

  <a id="reading-method-capi_a1401b99b2956009"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math.linear\glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12659)

  возвращает соотношение сторон перспективной проекции

  **Форма вызова [`glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12659):**

  ```lm2
  math.linear\cglm\glms_persp_aspect(input_proj)
  ```

  **Реализация в заголовке:** [cam.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-613) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [cam.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-606) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [cam.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-613) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_727b8556ccba77e2).

  <a id="reading-method-capi_727b8556ccba77e2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12665)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12665):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_lh_no(input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [persp_lh_no.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-282) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [persp_lh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6aed8cb3d6c8503).

  <a id="reading-method-capi_f6aed8cb3d6c8503"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12671)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12671):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_lh_zo(input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [persp_lh_zo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-282) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [persp_lh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_497775c12ef21b3b).

  <a id="reading-method-capi_497775c12ef21b3b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12677)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12677):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_rh_no(input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [persp_rh_no.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-282) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [persp_rh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b3f3182cb6c3965).

  <a id="reading-method-capi_6b3f3182cb6c3965"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12683)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12683):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_rh_zo(input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [persp_rh_zo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-282) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [persp_rh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_67f587c0f61bbb73).

  <a id="reading-method-capi_67f587c0f61bbb73"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18731)

  разлагает усеченные значения перспективной проекции.

  **Форма вызова [`glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18731):**

  ```lm2
  math.linear\cglm\glms_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [cam.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-436) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  Источник: [cam.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-423) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719) · [cam.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-436) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_317f1913f812243e).

  <a id="reading-method-capi_317f1913f812243e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L18502)

  разлагает далеко значение перспективной проекции.

  **Форма вызова [`glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L18502):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-552) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  Источник: [cam.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-544) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495) · [cam.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-552) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_146fe14a5465c91a).

  <a id="reading-method-capi_146fe14a5465c91a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18509)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18509):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  Источник: [persp_lh_no.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-238) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495) · [persp_lh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da06b228a2e0d2d7).

  <a id="reading-method-capi_da06b228a2e0d2d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18516)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18516):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  Источник: [persp_lh_zo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-238) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495) · [persp_lh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf070b929dc97aed).

  <a id="reading-method-capi_cf070b929dc97aed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18523)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18523):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  Источник: [persp_rh_no.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-238) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495) · [persp_rh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0749a9d7d6e2349d).

  <a id="reading-method-capi_0749a9d7d6e2349d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18530)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18530):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  Источник: [persp_rh_zo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-238) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495) · [persp_rh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d9bc553dc310b7f8).

  <a id="reading-method-capi_d9bc553dc310b7f8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18744)

  разлагает усеченные значения перспективной проекции. с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18744):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  Источник: [persp_lh_no.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-147) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719) · [persp_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec3f4c2c19987a43).

  <a id="reading-method-capi_ec3f4c2c19987a43"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18757)

  разлагает усеченные значения перспективной проекции. с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18757):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  Источник: [persp_lh_zo.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-147) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719) · [persp_lh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_64c4d849a4684601).

  <a id="reading-method-capi_64c4d849a4684601"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L18541)

  разлагается вблизи значения перспективной проекции.

  **Форма вызова [`glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L18541):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [cam.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-572) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  Источник: [cam.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-564) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534) · [cam.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-572) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_020e3d1e6c4dd00c).

  <a id="reading-method-capi_020e3d1e6c4dd00c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18548)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18548):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  Источник: [persp_lh_no.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-252) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534) · [persp_lh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_806aeb9f9096b8e5).

  <a id="reading-method-capi_806aeb9f9096b8e5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18555)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18555):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  Источник: [persp_lh_zo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-252) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534) · [persp_lh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b94e4323bd0f69b3).

  <a id="reading-method-capi_b94e4323bd0f69b3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18562)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18562):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  Источник: [persp_rh_no.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-252) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534) · [persp_rh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6668845928c281b8).

  <a id="reading-method-capi_6668845928c281b8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18569)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18569):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  Источник: [persp_rh_zo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-252) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534) · [persp_rh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18534)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8fdc9f968f4f83ab).

  <a id="reading-method-capi_8fdc9f968f4f83ab"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18770)

  разлагает усеченные значения перспективной проекции. с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18770):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  Источник: [persp_rh_no.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-147) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719) · [persp_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e4793fb5c81a4d).

  <a id="reading-method-capi_a0e4793fb5c81a4d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18783)

  разлагает усеченные значения перспективной проекции. с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18783):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  Источник: [persp_rh_zo.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-147) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719) · [persp_rh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b66635156a996f5c).

  <a id="reading-method-capi_b66635156a996f5c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L18582)

  разлагает левые и правые значения перспективной проекции. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L18582):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [cam.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-482) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  Источник: [cam.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-472) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574) · [cam.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-482) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21b038fe0d96fc2a).

  <a id="reading-method-capi_21b038fe0d96fc2a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18591)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18591):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  Источник: [persp_lh_no.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-184) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574) · [persp_lh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0363e52d2304e3b).

  <a id="reading-method-capi_a0363e52d2304e3b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18600)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [0, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18600):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  Источник: [persp_lh_zo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-184) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574) · [persp_lh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac975e19d643be21).

  <a id="reading-method-capi_ac975e19d643be21"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18609)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18609):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  Источник: [persp_rh_no.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-184) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574) · [persp_rh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e03e0470b719a41c).

  <a id="reading-method-capi_e03e0470b719a41c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18618)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18618):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  Источник: [persp_rh_zo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-184) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574) · [persp_rh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18574)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8cee3a675da2553a).

  <a id="reading-method-capi_8cee3a675da2553a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18678)

  разлагает верхние и нижние значения перспективной проекции. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18678):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [cam.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-506) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  Источник: [cam.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-496) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670) · [cam.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-506) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1ef96130d4e2fcc).

  <a id="reading-method-capi_f1ef96130d4e2fcc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18687)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18687):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  Источник: [persp_lh_no.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-202) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670) · [persp_lh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60c5d5de8fc47027).

  <a id="reading-method-capi_60c5d5de8fc47027"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18696)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [0, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18696):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  Источник: [persp_lh_zo.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-202) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670) · [persp_lh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ff90067dcf6651c).

  <a id="reading-method-capi_7ff90067dcf6651c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18705)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18705):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  Источник: [persp_rh_no.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-202) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670) · [persp_rh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7fe8a88010a51267).

  <a id="reading-method-capi_7fe8a88010a51267"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18714)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18714):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  Источник: [persp_rh_zo.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-202) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670) · [persp_rh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93ac8ab3b3e9c4ab).

  <a id="reading-method-capi_93ac8ab3b3e9c4ab"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18630)

  разлагает ближние и дальние значения перспективной проекции. z означает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18630):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-530) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  Источник: [cam.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-520) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622) · [cam.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-530) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46883c1029828ded).

  <a id="reading-method-capi_46883c1029828ded"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18639)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18639):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  Источник: [persp_lh_no.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-220) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622) · [persp_lh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89f13c0724186a0b).

  <a id="reading-method-capi_89f13c0724186a0b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18648)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18648):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  Источник: [persp_lh_zo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-220) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622) · [persp_lh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c90d43c56f83ff1c).

  <a id="reading-method-capi_c90d43c56f83ff1c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18657)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18657):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  Источник: [persp_rh_no.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-220) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622) · [persp_rh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d97762d74148a1d0).

  <a id="reading-method-capi_d97762d74148a1d0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18666)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18666):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  Источник: [persp_rh_zo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-220) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622) · [persp_rh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18622)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7940d15213e6b6e9).

  <a id="reading-method-capi_7940d15213e6b6e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L18458)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно

  **Форма вызова [`glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L18458):**

  ```lm2
  math.linear\cglm\glms_persp_decompv(input_proj input_dest)
  ```

  **Реализация в заголовке:** [cam.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-460) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  Источник: [cam.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-451) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451) · [cam.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-460) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8a127b992de40d24).

  <a id="reading-method-capi_8a127b992de40d24"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18466)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18466):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_lh_no(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  Источник: [persp_lh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-169) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451) · [persp_lh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ea45725ff56c760).

  <a id="reading-method-capi_3ea45725ff56c760"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18474)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью левой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18474):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  Источник: [persp_lh_zo.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-169) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451) · [persp_lh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70be4f0804705ded).

  <a id="reading-method-capi_70be4f0804705ded"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18482)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18482):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_rh_no(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  Источник: [persp_rh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-169) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451) · [persp_rh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7a8bcec955d57ef).

  <a id="reading-method-capi_f7a8bcec955d57ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18490)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18490):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  Источник: [persp_rh_zo.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-169) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451) · [persp_rh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18451)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cba24e0e5cac85e4).

  <a id="reading-method-capi_cba24e0e5cac85e4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12689)

  возвращает угол field зрения по оси Y (в радианах)

  **Форма вызова [`glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12689):**

  ```lm2
  math.linear\cglm\glms_persp_fovy(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [cam.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-594) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [cam.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-584) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [cam.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-594) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce09f01c2a304b78).

  <a id="reading-method-capi_ce09f01c2a304b78"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12696)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12696):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_lh_no(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [persp_lh_no.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-266) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [persp_lh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa13952043a1eba5).

  <a id="reading-method-capi_fa13952043a1eba5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12703)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12703):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_lh_zo(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [persp_lh_zo.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-266) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bff0d434e00648db).

  <a id="reading-method-capi_bff0d434e00648db"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12710)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12710):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_rh_no(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [persp_rh_no.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-266) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [persp_rh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42a6c5d4145d4d93).

  <a id="reading-method-capi_42a6c5d4145d4d93"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12717)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12717):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_rh_zo(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  Источник: [persp_rh_zo.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-266) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653) · [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df9cf8d37d0458dd).

  <a id="reading-method-capi_df9cf8d37d0458dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18410)

  возвращает размеры ближней и дальней плоскостей перспективной проекции

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18410):**

  ```lm2
  math.linear\cglm\glms_persp_sizes(input_proj input_fovy)
  ```

  <a id="worked-capi_dbf22ce736f6e7ae"></a>
  **Пример на LMX · `glms_persp_sizes`**

  Соберём входные данные для `glms_persp_sizes` в одном описании метода.

  ```lm2
  ReadGlmsPerspSizes:
      proj :math.linear\cglm\mat4s
      fovy :float
      return: math.linear\cglm\vec4s
      run:
          return: math.linear\cglm\glms_persp_sizes(proj fovy)
  ```

  При вызове `run` получим значение типа `vec4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cam.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-634) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  Источник: [cam.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-625) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401) · [cam.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-634) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbf22ce736f6e7ae).

  <a id="reading-method-capi_dbf22ce736f6e7ae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18419)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18419):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_lh_no(input_proj input_fovy)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  Источник: [persp_lh_no.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-295) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401) · [persp_lh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2029ce7f70570a3f).

  <a id="reading-method-capi_2029ce7f70570a3f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18428)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18428):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_lh_zo(input_proj input_fovy)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  Источник: [persp_lh_zo.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-295) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401) · [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4b25ab316003ca6).

  <a id="reading-method-capi_e4b25ab316003ca6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18437)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18437):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_rh_no(input_proj input_fovy)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  Источник: [persp_rh_no.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-295) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401) · [persp_rh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07465e0bbf770bf6).

  <a id="reading-method-capi_07465e0bbf770bf6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18446)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18446):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_rh_zo(input_proj input_fovy)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  Источник: [persp_rh_zo.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-295) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401) · [persp_rh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0822ada43e2b5efe).

  <a id="reading-method-capi_0822ada43e2b5efe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-perspective"></a>
### Перспективная проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `fovy`, `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `proj`, `deltaFar` | Готовая матрица проекции и изменение расстояния до дальней плоскости в `persp_move_far`. |

- [`math.linear\glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L18365)

  Расширить дальнее расстояние матрицы перспективной проекции

  **Форма вызова [`glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L18365):**

  ```lm2
  math.linear\cglm\glms_persp_move_far(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glm_persp_move_far(prooj.raw, deltaFar), чтобы каждый раз не создавать новый mat4.

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [cam.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-287) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  Источник: [cam.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-273) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357) · [cam.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-287) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_203c07f250f26c48).

  <a id="reading-method-capi_203c07f250f26c48"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18373)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18373):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_persp_move_far_lh_no(prooj.raw, deltaFar), чтобы каждый раз не создавать новый mat4.

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  Источник: [persp_lh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-86) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357) · [persp_lh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db84cbdd5bed751d).

  <a id="reading-method-capi_db84cbdd5bed751d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18381)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18381):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_persp_move_far_lh_zo(prooj.raw, deltaFar), чтобы каждый раз не создавать новый mat4.

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  Источник: [persp_lh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-86) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357) · [persp_lh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02969ceea6818f43).

  <a id="reading-method-capi_02969ceea6818f43"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18389)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18389):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_persp_move_far_rh_no(prooj.raw, deltaFar), чтобы избежать создания нового mat4 каждый раз, когда эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  Источник: [persp_rh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-86) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357) · [persp_rh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12273153bc636f10).

  <a id="reading-method-capi_12273153bc636f10"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18397)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18397):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_persp_move_far_rh_zo(prooj.raw, deltaFar), чтобы каждый раз не создавать новый mat4.

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  Источник: [persp_rh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-86) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357) · [persp_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_48381b800c7fe813).

  <a id="reading-method-capi_48381b800c7fe813"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L9029)

  настроить матрицу перспективной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L9029):**

  ```lm2
  math.linear\cglm\glms_perspective(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-261) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  Источник: [cam.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-250) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019) · [cam.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-261) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acbd7a9725a03166).

  <a id="reading-method-capi_acbd7a9725a03166"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L8949)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L8949):**

  ```lm2
  math.linear\cglm\glms_perspective_default(input_aspect)
  ```

  **Реализация в заголовке:** [cam.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-308) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [cam.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-299) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [cam.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-308) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d05ee83529e94526).

  <a id="reading-method-capi_d05ee83529e94526"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8957)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8957):**

  ```lm2
  math.linear\cglm\glms_perspective_default_lh_no(input_aspect)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [persp_lh_no.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-109) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [persp_lh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7f5852e54acf103e).

  <a id="reading-method-capi_7f5852e54acf103e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8965)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8965):**

  ```lm2
  math.linear\cglm\glms_perspective_default_lh_zo(input_aspect)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [persp_lh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-109) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [persp_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5049cbfd010e577f).

  <a id="reading-method-capi_5049cbfd010e577f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8973)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8973):**

  ```lm2
  math.linear\cglm\glms_perspective_default_rh_no(input_aspect)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [persp_rh_no.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-109) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [persp_rh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95a6a00950442119).

  <a id="reading-method-capi_95a6a00950442119"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8981)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8981):**

  ```lm2
  math.linear\cglm\glms_perspective_default_rh_zo(input_aspect)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  Источник: [persp_rh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-109) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907) · [persp_rh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bffdeff116f5122).

  <a id="reading-method-capi_9bffdeff116f5122"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9039)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9039):**

  ```lm2
  math.linear\cglm\glms_perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  Источник: [persp_lh_no.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-67) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019) · [persp_lh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_78469157eda37f43).

  <a id="reading-method-capi_78469157eda37f43"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9049)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9049):**

  ```lm2
  math.linear\cglm\glms_perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  Источник: [persp_lh_zo.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-67) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019) · [persp_lh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_086850efdf03ce64).

  <a id="reading-method-capi_086850efdf03ce64"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L18321)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L18321):**

  ```lm2
  math.linear\cglm\glms_perspective_resize(input_proj input_aspect)
  ```

  <a id="worked-capi_b527f48e4bbd3e13"></a>
  **Пример на LMX · `glms_perspective_resize`**

  Соберём входные данные для `glms_perspective_resize` в одном описании метода.

  ```lm2
  ReadGlmsPerspectiveResize:
      proj :math.linear\cglm\mat4s
      aspect :float
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_perspective_resize(proj aspect)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_perspective_resize(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [cam.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-334) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  Источник: [cam.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-320) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312) · [cam.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-334) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b527f48e4bbd3e13).

  <a id="reading-method-capi_b527f48e4bbd3e13"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18329)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с левой системой координат и пространством клипа [-1, 1].

  **Форма вызова [`glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18329):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_lh_no(input_proj input_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glm_perspective_resize_lh_no(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  Источник: [persp_lh_no.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-125) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312) · [persp_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b8e4d9f40346b44).

  <a id="reading-method-capi_7b8e4d9f40346b44"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18337)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с левой системой координат и пространством клипа [0, 1].

  **Форма вызова [`glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18337):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_lh_zo(input_proj input_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_perspective_resize_lh_zo(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  Источник: [persp_lh_zo.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-125) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312) · [persp_lh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2cd63af4eec70912).

  <a id="reading-method-capi_2cd63af4eec70912"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18345)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с правой системой координат и пространством клипа [-1, 1].

  **Форма вызова [`glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18345):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_rh_no(input_proj input_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glm_perspective_resize_rh_no(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  Источник: [persp_rh_no.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-125) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312) · [persp_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_624605cf1ca8ece3).

  <a id="reading-method-capi_624605cf1ca8ece3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18353)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с правой системой координат и пространством клипа [0, 1].

  **Форма вызова [`glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18353):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_rh_zo(input_proj input_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glm_perspective_resize_rh_zo(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  Источник: [persp_rh_zo.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-125) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312) · [persp_rh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18312)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f5feaf4d38b463d7).

  <a id="reading-method-capi_f5feaf4d38b463d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9059)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9059):**

  ```lm2
  math.linear\cglm\glms_perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  Источник: [persp_rh_no.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-67) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019) · [persp_rh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15864f3a137a5610).

  <a id="reading-method-capi_15864f3a137a5610"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9069)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9069):**

  ```lm2
  math.linear\cglm\glms_perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  Источник: [persp_rh_zo.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-67) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019) · [persp_rh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9019)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee93ccd9bba05e03).

  <a id="reading-method-capi_ee93ccd9bba05e03"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math.linear\glms_project`](../../docs/core_catalog/bindings/math.lm2#L22292)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project`](../../docs/core_catalog/bindings/math.lm2#L22292):**

  ```lm2
  math.linear\cglm\glms_project(input_pos input_m input_vp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  или в структуре API:
  MVP = mat4_mul(mat4_mul(proj, вид), модель)

  </details>

  **Реализация в заголовке:** [project.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-115) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281)

  Источник: [project.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-98) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281) · [project.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-115) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3dfb8257f9b47659).

  <a id="reading-method-capi_3dfb8257f9b47659"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L22301)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L22301):**

  ```lm2
  math.linear\cglm\glms_project_no(input_pos input_m input_vp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-74) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281)

  Источник: [project_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-59) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281) · [project_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-74) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_30eb40f2a4ebc6b9).

  <a id="reading-method-capi_30eb40f2a4ebc6b9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L22227)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L22227):**

  ```lm2
  math.linear\cglm\glms_project_z(input_v input_m)
  ```

  <a id="worked-capi_2626947d4b191f63"></a>
  **Пример на LMX · `glms_project_z`**

  Измерим отклонение результата `glms_project_z` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\glms_project_z(v m)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  или в структуре API:
  MVP = mat4_mul(mat4_mul(proj, вид), модель)

  </details>

  **Реализация в заголовке:** [project.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-138) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218)

  Источник: [project.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-121) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218) · [project.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-138) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2626947d4b191f63).

  <a id="reading-method-capi_2626947d4b191f63"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L22235)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L22235):**

  ```lm2
  math.linear\cglm\glms_project_z_no(input_v input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-94) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218)

  Источник: [project_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-80) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218) · [project_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-94) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_372879c1aeb074a4).

  <a id="reading-method-capi_372879c1aeb074a4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L22243)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L22243):**

  ```lm2
  math.linear\cglm\glms_project_z_zo(input_v input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-94) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218)

  Источник: [project_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-80) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218) · [project_zo.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-94) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22218)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84bb75307d63dd1f).

  <a id="reading-method-capi_84bb75307d63dd1f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22310)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22310):**

  ```lm2
  math.linear\cglm\glms_project_zo(input_pos input_m input_vp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-74) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281)

  Источник: [project_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-59) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281) · [project_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-74) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf4d8199b0e1b06).

  <a id="reading-method-capi_9bf4d8199b0e1b06"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L22319)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L22319):**

  ```lm2
  math.linear\cglm\glms_unproject(input_pos input_m input_vp)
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

  или в структуре API:
  MVP = mat4_mul(mat4_mul(proj, вид), модель)

  </details>

  **Реализация в заголовке:** [project.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-92) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281)

  Источник: [project.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-63) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281) · [project.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-92) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22281)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_75a3893a2a88cc34).

  <a id="reading-method-capi_75a3893a2a88cc34"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L22259)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L22259):**

  ```lm2
  math.linear\cglm\glms_unprojecti(input_pos input_invMat input_vp)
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

  **Реализация в заголовке:** [project.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-57) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248)

  Источник: [project.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-29) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248) · [project.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-57) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7da7e6789f42802c).

  <a id="reading-method-capi_7da7e6789f42802c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L22268)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L22268):**

  ```lm2
  math.linear\cglm\glms_unprojecti_no(input_pos input_invMat input_vp)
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

  **Реализация в заголовке:** [project_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-53) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248)

  Источник: [project_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-24) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248) · [project_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-53) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5aeea4e50bfff6f).

  <a id="reading-method-capi_b5aeea4e50bfff6f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L22277)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L22277):**

  ```lm2
  math.linear\cglm\glms_unprojecti_zo(input_pos input_invMat input_vp)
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

  **Реализация в заголовке:** [project_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-53) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248)

  Источник: [project_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-24) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248) · [project_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-53) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ddca34654c2e717c).

  <a id="reading-method-capi_ddca34654c2e717c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
