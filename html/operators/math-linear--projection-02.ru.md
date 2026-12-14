# Камеры и проекции — 2

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Матрица вида задаёт положение камеры, матрица проекции — преобразование её пространства в clip space. Суффиксы `lh` и `rh` выбирают левую и правую системы координат; `zo` и `no` — диапазон глубины `[0, 1]` или `[-1, 1]`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8826) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-projection"></a>
## Камеры и проекции

Матрицы вида и проекции, преобразование между экранными и пространственными координатами.


<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |

- [`math.linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27497)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27497):**

  ```lm2
  math.linear\cglm\glms_look_anyup_lh_zo(input_eye input_dir)
  ```

  <a id="worked-capi_09740d3b64c3e7a9"></a>
  **Пример на LMX · `glms_look_anyup_lh_zo`**

  Соберём входные данные для `glms_look_anyup_lh_zo` в одном описании метода.

  ```lm2
  ReadGlmsLookAnyupLhZo:
      math.linear\cglm\vec3s: eye
      math.linear\cglm\vec3s: dir
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_look_anyup_lh_zo(eye dir)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473)

  Источник: [view_lh_zo.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473) · [view_lh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09740d3b64c3e7a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27505)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27505):**

  ```lm2
  math.linear\cglm\glms_look_anyup_rh_no(input_eye input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473)

  Источник: [view_rh_no.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473) · [view_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b8d3e73eaa63d79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27513)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27513):**

  ```lm2
  math.linear\cglm\glms_look_anyup_rh_zo(input_eye input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление и вас не волнует, что такое вектор UP, то это может быть полезно для создания матрицы представления

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473)

  Источник: [view_rh_zo.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473) · [view_rh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27473)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ffe9a17e279dc06).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27535)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27535):**

  ```lm2
  math.linear\cglm\glms_look_lh_no(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517)

  Источник: [view_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517) · [view_lh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a8bc0b2cb215c6a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27544)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27544):**

  ```lm2
  math.linear\cglm\glms_look_lh_zo(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517)

  Источник: [view_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517) · [view_lh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6af50cad745f7032).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27553)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27553):**

  ```lm2
  math.linear\cglm\glms_look_rh_no(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517)

  Источник: [view_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517) · [view_rh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40a0b0707f7dac41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27562)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27562):**

  ```lm2
  math.linear\cglm\glms_look_rh_zo(input_eye input_dir input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  удобная оболочка для просмотра: если у вас есть только направление, а не целевое значение, это может быть полезно. Потому что вам нужно попасть в цель с направления.

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517)

  Источник: [view_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517) · [view_rh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27517)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cbf4a7a5724b4678).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L27433)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L27433):**

  ```lm2
  math.linear\cglm\glms_lookat(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [cam.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  Источник: [cam.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-346) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424) · [cam.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43f0acc7e99bbd3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27442)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27442):**

  ```lm2
  math.linear\cglm\glms_lookat_lh_no(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  Источник: [view_lh_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424) · [view_lh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0370c64d648e127b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27451)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27451):**

  ```lm2
  math.linear\cglm\glms_lookat_lh_zo(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_lh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  Источник: [view_lh_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424) · [view_lh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a217275c227707ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27460)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27460):**

  ```lm2
  math.linear\cglm\glms_lookat_rh_no(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  Источник: [view_rh_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424) · [view_rh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9412f11cb0b87e89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27469)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27469):**

  ```lm2
  math.linear\cglm\glms_lookat_rh_zo(input_eye input_center input_up)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: вектор UP не должен быть параллелен линии взгляда от точки глаза до контрольной точки.

  </details>

  **Реализация в заголовке:** [view_rh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  Источник: [view_rh_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424) · [view_rh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27424)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6f9461059b5c6ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |

- [`math.linear\glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L9454)

  настроить матрицу ортогональной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L9454):**

  ```lm2
  math.linear\cglm\glms_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-127) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  Источник: [cam.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382) · [cam.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-127) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1140c4b5192df8f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L27863)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L27863):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb(input_box)
  ```

  <a id="worked-capi_cb08f8681bfadbe0"></a>
  **Пример на LMX · `glms_ortho_aabb`**

  Соберём входные данные для `glms_ortho_aabb` в одном описании метода.

  ```lm2
  ReadGlmsOrthoAabb:
      @[]math.linear\cglm\vec3s: box
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_ortho_aabb(box)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  Источник: [cam.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-141) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856) · [cam.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb08f8681bfadbe0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27871)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27871):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_lh_no(input_box)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  Источник: [ortho_lh_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856) · [ortho_lh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09697bbe411254c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27879)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27879):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_lh_zo(input_box)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  Источник: [ortho_lh_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856) · [ortho_lh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10aa8b6f459b1a4e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L22430)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L22430):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [cam.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [cam.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec946bf0b253f641).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22439)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22439):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_lh_no(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [ortho_lh_no.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [ortho_lh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd9958621b510a50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22448)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22448):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_lh_zo(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [ortho_lh_zo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2cc4bbab08e89593).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22457)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22457):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_rh_no(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [ortho_rh_no.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [ortho_rh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8241b7afb8de84a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22466)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22466):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_rh_zo(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [ortho_rh_zo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [ortho_rh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_029490eed82abf94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L22474)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L22474):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [cam.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [cam.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-186) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [cam.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf0825ce942ed326).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22483)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22483):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_lh_no(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [ortho_lh_no.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [ortho_lh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2d8ac2724d762ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22492)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22492):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_lh_zo(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_lh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [ortho_lh_zo.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [ortho_lh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc4ede751d3b5e3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22501)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22501):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_rh_no(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [ortho_rh_no.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [ortho_rh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b0c9cab8557f9e3f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22510)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22510):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_rh_zo(input_box input_padding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  Источник: [ortho_rh_zo.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421) · [ortho_rh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8d5eac1a464db33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27887)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27887):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_rh_no(input_box)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  Источник: [ortho_rh_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856) · [ortho_rh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba57767fe61810ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27895)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27895):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_rh_zo(input_box)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ограничивающая рамка (AABB) должна находиться в пространстве просмотра.

  </details>

  **Реализация в заголовке:** [ortho_rh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  Источник: [ortho_rh_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856) · [ortho_rh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27856)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a08ed77a99e538eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L9167)

  настроить матрицу ортогональной проекции единицы

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L9167):**

  ```lm2
  math.linear\cglm\glms_ortho_default(input_aspect)
  ```

  **Реализация в заголовке:** [cam.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [cam.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-209) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [cam.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26fb6b9d3dd4f2c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9174)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9174):**

  ```lm2
  math.linear\cglm\glms_ortho_default_lh_no(input_aspect)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [ortho_lh_no.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [ortho_lh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c0081e6306049c67).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9181)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9181):**

  ```lm2
  math.linear\cglm\glms_ortho_default_lh_zo(input_aspect)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [ortho_lh_zo.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [ortho_lh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a1681fcd0fae9fe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9188)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9188):**

  ```lm2
  math.linear\cglm\glms_ortho_default_rh_no(input_aspect)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [ortho_rh_no.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [ortho_rh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_070dc813de3d8a90).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9195)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9195):**

  ```lm2
  math.linear\cglm\glms_ortho_default_rh_zo(input_aspect)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [ortho_rh_zo.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [ortho_rh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73362d7bf4721d32).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L9120)

  настроить матрицу ортогональной проекции с заданным размером CUBE

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L9120):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s(input_aspect input_size)
  ```

  **Реализация в заголовке:** [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  Источник: [cam.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112) · [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23cdee86e89495ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9129)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9129):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_lh_no(input_aspect input_size)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  Источник: [ortho_lh_no.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112) · [ortho_lh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ab0639acd51f4b73).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9138)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9138):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_lh_zo(input_aspect input_size)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  Источник: [ortho_lh_zo.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112) · [ortho_lh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9233f7ad1040bbb2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9147)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9147):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_rh_no(input_aspect input_size)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  Источник: [ortho_rh_no.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112) · [ortho_rh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09061111d44b5cd7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9156)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9156):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_rh_zo(input_aspect input_size)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  Источник: [ortho_rh_zo.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112) · [ortho_rh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a7a5a0f1deca5d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9466)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9466):**

  ```lm2
  math.linear\cglm\glms_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [ortho_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  Источник: [ortho_lh_no.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382) · [ortho_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f1384d8f738880e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9478)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9478):**

  ```lm2
  math.linear\cglm\glms_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [ortho_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  Источник: [ortho_lh_zo.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382) · [ortho_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3bdc9037988ac585).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9490)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9490):**

  ```lm2
  math.linear\cglm\glms_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [ortho_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  Источник: [ortho_rh_no.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382) · [ortho_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6c2cc7df2681f75c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9502)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9502):**

  ```lm2
  math.linear\cglm\glms_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [ortho_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  Источник: [ortho_rh_zo.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382) · [ortho_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9382)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1401b99b2956009).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math.linear\glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13188)

  возвращает соотношение сторон перспективной проекции

  **Форма вызова [`glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13188):**

  ```lm2
  math.linear\cglm\glms_persp_aspect(input_proj)
  ```

  **Реализация в заголовке:** [cam.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-613) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [cam.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-606) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [cam.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-613) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_727b8556ccba77e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13194)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13194):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_lh_no(input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [persp_lh_no.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [persp_lh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6aed8cb3d6c8503).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13200)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13200):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_lh_zo(input_proj)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [persp_lh_zo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [persp_lh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_497775c12ef21b3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13206)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13206):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_rh_no(input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [persp_rh_no.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [persp_rh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b3f3182cb6c3965).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13212)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13212):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_rh_zo(input_proj)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [persp_rh_zo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [persp_rh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_67f587c0f61bbb73).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L19308)

  разлагает усеченные значения перспективной проекции.

  **Форма вызова [`glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L19308):**

  ```lm2
  math.linear\cglm\glms_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [cam.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-436) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  Источник: [cam.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-423) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296) · [cam.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-436) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_317f1913f812243e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L19079)

  разлагает далеко значение перспективной проекции.

  **Форма вызова [`glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L19079):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-552) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  Источник: [cam.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-544) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072) · [cam.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-552) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_146fe14a5465c91a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19086)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19086):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  Источник: [persp_lh_no.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072) · [persp_lh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da06b228a2e0d2d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19093)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19093):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  Источник: [persp_lh_zo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072) · [persp_lh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf070b929dc97aed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19100)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19100):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  Источник: [persp_rh_no.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072) · [persp_rh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0749a9d7d6e2349d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19107)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19107):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  Источник: [persp_rh_zo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072) · [persp_rh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d9bc553dc310b7f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19321)

  разлагает усеченные значения перспективной проекции. с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19321):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  Источник: [persp_lh_no.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296) · [persp_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec3f4c2c19987a43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19334)

  разлагает усеченные значения перспективной проекции. с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19334):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  Источник: [persp_lh_zo.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296) · [persp_lh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_64c4d849a4684601).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L19118)

  разлагается вблизи значения перспективной проекции.

  **Форма вызова [`glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L19118):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [cam.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-572) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  Источник: [cam.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-564) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111) · [cam.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-572) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_020e3d1e6c4dd00c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19125)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19125):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  Источник: [persp_lh_no.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111) · [persp_lh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_806aeb9f9096b8e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19132)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19132):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  Источник: [persp_lh_zo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111) · [persp_lh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b94e4323bd0f69b3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19139)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19139):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  Источник: [persp_rh_no.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111) · [persp_rh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6668845928c281b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19146)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19146):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  Источник: [persp_rh_zo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111) · [persp_rh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8fdc9f968f4f83ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19347)

  разлагает усеченные значения перспективной проекции. с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19347):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  Источник: [persp_rh_no.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296) · [persp_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e4793fb5c81a4d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19360)

  разлагает усеченные значения перспективной проекции. с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19360):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  Источник: [persp_rh_zo.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296) · [persp_rh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19296)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b66635156a996f5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L19159)

  разлагает левые и правые значения перспективной проекции. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L19159):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [cam.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-482) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  Источник: [cam.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-472) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151) · [cam.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-482) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21b038fe0d96fc2a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19168)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19168):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  Источник: [persp_lh_no.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151) · [persp_lh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0363e52d2304e3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19177)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [0, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19177):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  Источник: [persp_lh_zo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151) · [persp_lh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac975e19d643be21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19186)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19186):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  Источник: [persp_rh_no.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151) · [persp_rh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e03e0470b719a41c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19195)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19195):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  Источник: [persp_rh_zo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151) · [persp_rh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8cee3a675da2553a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L19255)

  разлагает верхние и нижние значения перспективной проекции. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L19255):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [cam.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-506) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  Источник: [cam.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247) · [cam.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-506) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1ef96130d4e2fcc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19264)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19264):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  Источник: [persp_lh_no.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247) · [persp_lh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60c5d5de8fc47027).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19273)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [0, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19273):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  Источник: [persp_lh_zo.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247) · [persp_lh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ff90067dcf6651c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19282)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19282):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  Источник: [persp_rh_no.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247) · [persp_rh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7fe8a88010a51267).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19291)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19291):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  Источник: [persp_rh_zo.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247) · [persp_rh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93ac8ab3b3e9c4ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L19207)

  разлагает ближние и дальние значения перспективной проекции. z означает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L19207):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-530) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  Источник: [cam.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-520) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199) · [cam.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-530) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46883c1029828ded).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19216)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19216):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  Источник: [persp_lh_no.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199) · [persp_lh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89f13c0724186a0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19225)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19225):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  Источник: [persp_lh_zo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199) · [persp_lh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c90d43c56f83ff1c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19234)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19234):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  Источник: [persp_rh_no.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199) · [persp_rh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d97762d74148a1d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19243)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19243):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  Источник: [persp_rh_zo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199) · [persp_rh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7940d15213e6b6e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L19035)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно

  **Форма вызова [`glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L19035):**

  ```lm2
  math.linear\cglm\glms_persp_decompv(input_proj input_dest)
  ```

  **Реализация в заголовке:** [cam.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-460) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  Источник: [cam.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-451) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028) · [cam.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-460) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8a127b992de40d24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19043)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19043):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_lh_no(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  Источник: [persp_lh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028) · [persp_lh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ea45725ff56c760).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19051)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью левой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19051):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  Источник: [persp_lh_zo.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028) · [persp_lh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70be4f0804705ded).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19059)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19059):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_rh_no(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  Источник: [persp_rh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028) · [persp_rh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7a8bcec955d57ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19067)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19067):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  Источник: [persp_rh_zo.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028) · [persp_rh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19028)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cba24e0e5cac85e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13218)

  возвращает угол field зрения по оси Y (в радианах)

  **Форма вызова [`glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13218):**

  ```lm2
  math.linear\cglm\glms_persp_fovy(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [cam.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-594) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [cam.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-584) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [cam.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-594) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce09f01c2a304b78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13225)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13225):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_lh_no(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [persp_lh_no.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [persp_lh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa13952043a1eba5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13232)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13232):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_lh_zo(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [persp_lh_zo.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bff0d434e00648db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13239)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13239):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_rh_no(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [persp_rh_no.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [persp_rh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42a6c5d4145d4d93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13246)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13246):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_rh_zo(input_proj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  если вам нужны градусы, используйте glm_deg для преобразования или используйте это:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  Источник: [persp_rh_zo.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182) · [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df9cf8d37d0458dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18987)

  возвращает размеры ближней и дальней плоскостей перспективной проекции

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18987):**

  ```lm2
  math.linear\cglm\glms_persp_sizes(input_proj input_fovy)
  ```

  <a id="worked-capi_dbf22ce736f6e7ae"></a>
  **Пример на LMX · `glms_persp_sizes`**

  Соберём входные данные для `glms_persp_sizes` в одном описании метода.

  ```lm2
  ReadGlmsPerspSizes:
      math.linear\cglm\mat4s: proj
      float: fovy
      return: math.linear\cglm\vec4s
      run:
          return: math.linear\cglm\glms_persp_sizes(proj fovy)
  ```

  При вызове `run` получим значение типа `vec4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cam.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-634) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  Источник: [cam.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-625) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978) · [cam.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-634) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbf22ce736f6e7ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18996)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18996):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_lh_no(input_proj input_fovy)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  Источник: [persp_lh_no.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978) · [persp_lh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2029ce7f70570a3f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19005)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19005):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_lh_zo(input_proj input_fovy)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  Источник: [persp_lh_zo.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978) · [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4b25ab316003ca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19014)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19014):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_rh_no(input_proj input_fovy)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  Источник: [persp_rh_no.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978) · [persp_rh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07465e0bbf770bf6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19023)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19023):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_rh_zo(input_proj input_fovy)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  Источник: [persp_rh_zo.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978) · [persp_rh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18978)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0822ada43e2b5efe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-perspective"></a>
### Перспективная проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `fovy`, `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `proj`, `deltaFar` | Готовая матрица проекции и изменение расстояния до дальней плоскости в `persp_move_far`. |

- [`math.linear\glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L18942)

  Расширить дальнее расстояние матрицы перспективной проекции

  **Форма вызова [`glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L18942):**

  ```lm2
  math.linear\cglm\glms_persp_move_far(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glm_persp_move_far(prooj.raw, deltaFar), чтобы каждый раз не создавать новый mat4.

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [cam.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  Источник: [cam.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934) · [cam.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_203c07f250f26c48).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18950)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18950):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_persp_move_far_lh_no(prooj.raw, deltaFar), чтобы каждый раз не создавать новый mat4.

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  Источник: [persp_lh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934) · [persp_lh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db84cbdd5bed751d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18958)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18958):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_persp_move_far_lh_zo(prooj.raw, deltaFar), чтобы каждый раз не создавать новый mat4.

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  Источник: [persp_lh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934) · [persp_lh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02969ceea6818f43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18966)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18966):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_persp_move_far_rh_no(prooj.raw, deltaFar), чтобы избежать создания нового mat4 каждый раз, когда эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  Источник: [persp_rh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934) · [persp_rh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12273153bc636f10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18974)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18974):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_persp_move_far_rh_zo(prooj.raw, deltaFar), чтобы каждый раз не создавать новый mat4.

  эта function не гарантирует, что далеко >= близко, имейте это в виду!

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  Источник: [persp_rh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934) · [persp_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18934)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_48381b800c7fe813).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L9282)

  настроить матрицу перспективной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L9282):**

  ```lm2
  math.linear\cglm\glms_perspective(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [cam.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  Источник: [cam.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-250) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272) · [cam.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acbd7a9725a03166).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L9202)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L9202):**

  ```lm2
  math.linear\cglm\glms_perspective_default(input_aspect)
  ```

  **Реализация в заголовке:** [cam.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-308) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [cam.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-299) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [cam.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-308) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d05ee83529e94526).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9210)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9210):**

  ```lm2
  math.linear\cglm\glms_perspective_default_lh_no(input_aspect)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [persp_lh_no.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [persp_lh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7f5852e54acf103e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9218)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9218):**

  ```lm2
  math.linear\cglm\glms_perspective_default_lh_zo(input_aspect)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [persp_lh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [persp_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5049cbfd010e577f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9226)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9226):**

  ```lm2
  math.linear\cglm\glms_perspective_default_rh_no(input_aspect)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [persp_rh_no.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [persp_rh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95a6a00950442119).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9234)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9234):**

  ```lm2
  math.linear\cglm\glms_perspective_default_rh_zo(input_aspect)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  Источник: [persp_rh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160) · [persp_rh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bffdeff116f5122).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9292)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9292):**

  ```lm2
  math.linear\cglm\glms_perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  Источник: [persp_lh_no.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272) · [persp_lh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_78469157eda37f43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9302)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9302):**

  ```lm2
  math.linear\cglm\glms_perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_lh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  Источник: [persp_lh_zo.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272) · [persp_lh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_086850efdf03ce64).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L18898)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L18898):**

  ```lm2
  math.linear\cglm\glms_perspective_resize(input_proj input_aspect)
  ```

  <a id="worked-capi_b527f48e4bbd3e13"></a>
  **Пример на LMX · `glms_perspective_resize`**

  Соберём входные данные для `glms_perspective_resize` в одном описании метода.

  ```lm2
  ReadGlmsPerspectiveResize:
      math.linear\cglm\mat4s: proj
      float: aspect
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_perspective_resize(proj aspect)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_perspective_resize(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [cam.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  Источник: [cam.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-320) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889) · [cam.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b527f48e4bbd3e13).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18906)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с левой системой координат и пространством клипа [-1, 1].

  **Форма вызова [`glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18906):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_lh_no(input_proj input_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glm_perspective_resize_lh_no(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [persp_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  Источник: [persp_lh_no.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889) · [persp_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b8e4d9f40346b44).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18914)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с левой системой координат и пространством клипа [0, 1].

  **Форма вызова [`glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18914):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_lh_zo(input_proj input_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glms_perspective_resize_lh_zo(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [persp_lh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  Источник: [persp_lh_zo.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889) · [persp_lh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2cd63af4eec70912).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18922)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с правой системой координат и пространством клипа [-1, 1].

  **Форма вызова [`glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18922):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_rh_no(input_proj input_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glm_perspective_resize_rh_no(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [persp_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  Источник: [persp_rh_no.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889) · [persp_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_624605cf1ca8ece3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18930)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с правой системой координат и пространством клипа [0, 1].

  **Форма вызова [`glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18930):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_rh_zo(input_proj input_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если вы не хотите создавать новую матрицу, используйте API-интерфейс array в struct.raw, например glm_perspective_resize_rh_zo(proj.raw, аспект), чтобы каждый раз не создавать новый mat4.

  </details>

  **Реализация в заголовке:** [persp_rh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  Источник: [persp_rh_zo.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889) · [persp_rh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f5feaf4d38b463d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9312)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9312):**

  ```lm2
  math.linear\cglm\glms_perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  Источник: [persp_rh_no.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272) · [persp_rh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15864f3a137a5610).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9322)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9322):**

  ```lm2
  math.linear\cglm\glms_perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Реализация в заголовке:** [persp_rh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  Источник: [persp_rh_zo.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272) · [persp_rh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee93ccd9bba05e03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math.linear\glms_project`](../../docs/core_catalog/bindings/math.lm2#L22869)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project`](../../docs/core_catalog/bindings/math.lm2#L22869):**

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

  **Реализация в заголовке:** [project.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858)

  Источник: [project.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858) · [project.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3dfb8257f9b47659).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L22878)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L22878):**

  ```lm2
  math.linear\cglm\glms_project_no(input_pos input_m input_vp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858)

  Источник: [project_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858) · [project_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_30eb40f2a4ebc6b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L22804)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L22804):**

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

  **Реализация в заголовке:** [project.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795)

  Источник: [project.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795) · [project.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2626947d4b191f63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L22812)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L22812):**

  ```lm2
  math.linear\cglm\glms_project_z_no(input_v input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795)

  Источник: [project_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795) · [project_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_372879c1aeb074a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L22820)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L22820):**

  ```lm2
  math.linear\cglm\glms_project_z_zo(input_v input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795)

  Источник: [project_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795) · [project_zo.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22795)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84bb75307d63dd1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22887)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22887):**

  ```lm2
  math.linear\cglm\glms_project_zo(input_pos input_m input_vp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Computing MVP:
  glm_mat4_mul(proj, просмотр, viewProj);
  glm_mat4_mul(viewProj, модель, MVP);

  </details>

  **Реализация в заголовке:** [project_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858)

  Источник: [project_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858) · [project_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf4d8199b0e1b06).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L22896)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L22896):**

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

  **Реализация в заголовке:** [project.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858)

  Источник: [project.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858) · [project.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_75a3893a2a88cc34).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L22836)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L22836):**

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

  **Реализация в заголовке:** [project.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825)

  Источник: [project.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825) · [project.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7da7e6789f42802c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L22845)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L22845):**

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

  **Реализация в заголовке:** [project_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825)

  Источник: [project_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825) · [project_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5aeea4e50bfff6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L22854)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L22854):**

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

  **Реализация в заголовке:** [project_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825)

  Источник: [project_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825) · [project_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22825)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ddca34654c2e717c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
