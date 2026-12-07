# Камеры и проекции — 1

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Матрица вида задаёт положение камеры, матрица проекции — преобразование её пространства в clip space. Суффиксы `lh` и `rh` выбирают левую и правую системы координат; `zo` и `no` — диапазон глубины `[0, 1]` или `[-1, 1]`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L7752) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math\linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L18430)

  проверьте, пересекается ли AABB с усеченными плоскостями

  **Форма вызова [`glm_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L18430):**

  ```lm2
  math\linear\cglm\aabb_frustum(input_box input_planes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [box.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L120) · [box.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8f3ad8110823e84).

- [`math\linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L27412)

  настроить матрицу перспективной проекции

  **Форма вызова [`glm_frustum`](../../docs/core_catalog/bindings/math.lm2#L27412):**

  ```lm2
  math\linear\cglm\frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L94) · [cam.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac22bf1b147665fe).

- [`math\linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L18974)

  находит ограничивающую рамку усеченной пирамиды относительно заданной матрицы, например. Посмотреть коврик

  **Форма вызова [`glm_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L18974):**

  ```lm2
  math\linear\cglm\frustum_box(input_corners input_m input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L176) · [frustum.h:185](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5f52dd163d0b847).

- [`math\linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L18993)

  находит усеченный центр обзора

  **Форма вызова [`glm_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L18993):**

  ```lm2
  math\linear\cglm\frustum_center(input_corners input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L152) · [frustum.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b35fa9020eaebc03).

- [`math\linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L20879)

  извлекает углы усеченного конуса просмотра, используя координаты пространства отсечения

  **Форма вызова [`glm_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L20879):**

  ```lm2
  math\linear\cglm\frustum_corners(input_invMat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L92) · [frustum.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_040d92d452dccbe4).

- [`math\linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L19015)

  находит углы плоскостей, которые находятся между ближней и дальней плоскостями (параллельно)

  **Форма вызова [`glm_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L19015):**

  ```lm2
  math\linear\cglm\frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L209) · [frustum.h:223](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8bc8345847424a56).

- [`math\linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27424)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27424):**

  ```lm2
  math\linear\cglm\frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L57) · [persp_lh_no.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d5e6e87827a2946).

- [`math\linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27436)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27436):**

  ```lm2
  math\linear\cglm\frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L57) · [persp_lh_zo.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_732973e5b9786f0b).

- [`math\linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L20861)

  выдержки просмотра усеченных плоскостей

  **Форма вызова [`glm_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L20861):**

  ```lm2
  math\linear\cglm\frustum_planes(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L53) · [frustum.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_843dd914354301dd).

- [`math\linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27448)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27448):**

  ```lm2
  math\linear\cglm\frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L57) · [persp_rh_no.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ea71e90f9c76050).

- [`math\linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27460)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27460):**

  ```lm2
  math\linear\cglm\frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L57) · [persp_rh_zo.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccc8316aa183c9ff).

- [`math\linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L21499)

  Расширить дальнее расстояние матрицы перспективной проекции

  **Форма вызова [`glm_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L21499):**

  ```lm2
  math\linear\cglm\persp_move_far(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:304](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L304) · [cam.h:314](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_341aa9f3bead5391).

- [`math\linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21507)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21507):**

  ```lm2
  math\linear\cglm\persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L201) · [persp_lh_no.h:213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_82337247923c953a).

- [`math\linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21515)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью левой системы координат и пространства отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21515):**

  ```lm2
  math\linear\cglm\persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L153) · [persp_lh_zo.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_786df3d8fe20b7d8).

- [`math\linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21523)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21523):**

  ```lm2
  math\linear\cglm\persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L201) · [persp_rh_no.h:213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57858236b6d9a642).

- [`math\linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21531)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glm_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21531):**

  ```lm2
  math\linear\cglm\persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:199](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L199) · [persp_rh_zo.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7523249a534f1ad7).

- [`math\linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L27290)

  настроить матрицу перспективной проекции

  **Форма вызова [`glm_perspective`](../../docs/core_catalog/bindings/math.lm2#L27290):**

  ```lm2
  math\linear\cglm\perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:259](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L259) · [cam.h:270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6545221e52f076ab).

- [`math\linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L26637)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла

  **Форма вызова [`glm_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L26637):**

  ```lm2
  math\linear\cglm\perspective_default(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:326](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L326) · [cam.h:335](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21958ac5cf7302d2).

- [`math\linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L26644)

  настроить матрицу проекции бесконечной перспективы со значениями ближнего и угла по умолчанию

  **Форма вызова [`glm_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L26644):**

  ```lm2
  math\linear\cglm\perspective_default_infinite(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:347](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L347) · [cam.h:356](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c2881cd2f356dcf3).

- [`math\linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26652)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и углового значения по умолчанию с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26652):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_lh_no(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L169) · [persp_lh_no.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3665eea07e42a83).

- [`math\linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26660)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и углового значения по умолчанию с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26660):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_lh_zo(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:193](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L193) · [persp_lh_zo.h:203](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d9b45be416e5240).

- [`math\linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26668)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и угла по умолчанию с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26668):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_rh_no(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L169) · [persp_rh_no.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4417c4fae0e99283).

- [`math\linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26676)

  настроить бесконечную матрицу проекции перспективы со значениями ближнего и угла по умолчанию с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26676):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_rh_zo(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L167) · [persp_rh_zo.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e58f8b0028d1679).

- [`math\linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26684)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26684):**

  ```lm2
  math\linear\cglm\perspective_default_lh_no(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L155) · [persp_lh_no.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9388c568f9f8abc).

- [`math\linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26692)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26692):**

  ```lm2
  math\linear\cglm\perspective_default_lh_zo(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L179) · [persp_lh_zo.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d72d757134efc03).

- [`math\linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26700)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26700):**

  ```lm2
  math\linear\cglm\perspective_default_rh_no(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L155) · [persp_rh_no.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d204f949635a30b).

- [`math\linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26708)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26708):**

  ```lm2
  math\linear\cglm\perspective_default_rh_zo(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L153) · [persp_rh_zo.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aecd997912fb65e2).

- [`math\linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L27184)

  настроить матрицу перспективной проекции с бесконечной дальней плоскостью

  **Форма вызова [`glm_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L27184):**

  ```lm2
  math\linear\cglm\perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L282) · [cam.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5405e15cb64c37c0).

- [`math\linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27193)

  настройте матрицу проекции бесконечной перспективы с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27193):**

  ```lm2
  math\linear\cglm\perspective_infinite_lh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L126) · [persp_lh_no.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73e65ac9733866a5).

- [`math\linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27202)

  настройте матрицу проекции бесконечной перспективы с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27202):**

  ```lm2
  math\linear\cglm\perspective_infinite_lh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L124) · [persp_lh_zo.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ed40277063ad9c7).

- [`math\linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27211)

  настройте матрицу проекции бесконечной перспективы с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27211):**

  ```lm2
  math\linear\cglm\perspective_infinite_rh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L126) · [persp_rh_no.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d143fea10dad88c).

- [`math\linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27220)

  настройте матрицу проекции бесконечной перспективы с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27220):**

  ```lm2
  math\linear\cglm\perspective_infinite_rh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L124) · [persp_rh_zo.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_94365d9f6fb7a044).

- [`math\linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27300)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27300):**

  ```lm2
  math\linear\cglm\perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L94) · [persp_lh_no.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_49aa166c871b6e60).

- [`math\linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27310)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27310):**

  ```lm2
  math\linear\cglm\perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L93) · [persp_lh_zo.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_054e053bec04ce21).

- [`math\linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L26750)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glm_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L26750):**

  ```lm2
  math\linear\cglm\perspective_resize(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L368) · [cam.h:378](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d0eec64aebcedf7).

- [`math\linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26758)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26758):**

  ```lm2
  math\linear\cglm\perspective_resize_lh_no(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L183) · [persp_lh_no.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89609f84d9c19df9).

- [`math\linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26766)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glm_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26766):**

  ```lm2
  math\linear\cglm\perspective_resize_lh_zo(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:207](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L207) · [persp_lh_zo.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1034e9245063997).

- [`math\linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26774)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glm_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26774):**

  ```lm2
  math\linear\cglm\perspective_resize_rh_no(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L183) · [persp_rh_no.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7da8acd62cad6f02).

- [`math\linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26782)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда размер окна/окна просмотра изменяется с использованием правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glm_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26782):**

  ```lm2
  math\linear\cglm\perspective_resize_rh_zo(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:181](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L181) · [persp_rh_zo.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83613593b4780730).

- [`math\linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27320)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27320):**

  ```lm2
  math\linear\cglm\perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L94) · [persp_rh_no.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ee546d476f0ac13).

- [`math\linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27330)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27330):**

  ```lm2
  math\linear\cglm\perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L93) · [persp_rh_zo.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca180f438d646ab3).

- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L18441)

  **Форма вызова [`glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L18441):**

  ```lm2
  math\linear\cglm\glmc_aabb_frustum(input_box input_planes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [box.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L37) · [box.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d1434935fdf4747).

- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L27471)

  **Форма вызова [`glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L27471):**

  ```lm2
  math\linear\cglm\glmc_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L18) · [cam.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21e5d6fb9cc03775).

- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L18981)

  **Форма вызова [`glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L18981):**

  ```lm2
  math\linear\cglm\glmc_frustum_box(input_corners input_m input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L30) · [frustum.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb193ae2c8ca590b).

- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L18999)

  **Форма вызова [`glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L18999):**

  ```lm2
  math\linear\cglm\glmc_frustum_center(input_corners input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L26) · [frustum.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20b00c93d452ec63).

- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L20885)

  **Форма вызова [`glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L20885):**

  ```lm2
  math\linear\cglm\glmc_frustum_corners(input_invMat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L22) · [frustum.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d1eb8a94189b646).

- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L19023)

  **Форма вызова [`glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L19023):**

  ```lm2
  math\linear\cglm\glmc_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L34) · [frustum.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3aedad845427f083).

- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27482)

  **Форма вызова [`glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27482):**

  ```lm2
  math\linear\cglm\glmc_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L18) · [persp_lh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_565b94abe1ee9203).

- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27493)

  **Форма вызова [`glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27493):**

  ```lm2
  math\linear\cglm\glmc_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L18) · [persp_lh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e0bfbd2524e42bd).

- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L20867)

  **Форма вызова [`glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L20867):**

  ```lm2
  math\linear\cglm\glmc_frustum_planes(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L18) · [frustum.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b0fe8249d8d779f).

- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27504)

  **Форма вызова [`glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27504):**

  ```lm2
  math\linear\cglm\glmc_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L18) · [persp_rh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9352ce7355b11ec).

- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27515)

  **Форма вызова [`glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27515):**

  ```lm2
  math\linear\cglm\glmc_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L18) · [persp_rh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74a6f118eb73ad78).

- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L21468)

  **Форма вызова [`glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L21468):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:60](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L60) · [cam.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c7f3dc456ca6798).

- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21474)

  **Форма вызова [`glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21474):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L37) · [persp_lh_no.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43bb165b36a58555).

- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21480)

  **Форма вызова [`glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21480):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L37) · [persp_lh_zo.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af974bfdf6ab58fb).

- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21486)

  **Форма вызова [`glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21486):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L37) · [persp_rh_no.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5e80dd7424d2beb).

- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21492)

  **Форма вызова [`glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21492):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L37) · [persp_rh_zo.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5f3c11f75926e3c).

- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L27280)

  **Форма вызова [`glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L27280):**

  ```lm2
  math\linear\cglm\glmc_perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L52) · [cam.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8d19838f95bdd8a).

- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L26589)

  **Форма вызова [`glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L26589):**

  ```lm2
  math\linear\cglm\glmc_perspective_default(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L64) · [cam.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c075122a5ff90537).

- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L26595)

  **Форма вызова [`glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L26595):**

  ```lm2
  math\linear\cglm\glmc_perspective_default_infinite(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:68](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L68) · [cam.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a836ccf83eaf6ae7).

- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L27175)

  **Форма вызова [`glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L27175):**

  ```lm2
  math\linear\cglm\glmc_perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L56) · [cam.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23a5f3376205c037).

- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27237)

  **Форма вызова [`glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27237):**

  ```lm2
  math\linear\cglm\glmc_perspective_lh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L25) · [persp_lh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c939b1fffdb1da6c).

- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27246)

  **Форма вызова [`glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27246):**

  ```lm2
  math\linear\cglm\glmc_perspective_lh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L25) · [persp_lh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d9a3cf530912be4).

- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L26718)

  **Форма вызова [`glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L26718):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L72) · [cam.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6551063848a7864a).

- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26724)

  **Форма вызова [`glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26724):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_lh_no(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L33) · [persp_lh_no.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23dc688da3bf2d85).

- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26730)

  **Форма вызова [`glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26730):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_lh_zo(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L33) · [persp_lh_zo.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2b8ae8269146b1f).

- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26736)

  **Форма вызова [`glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26736):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_rh_no(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L33) · [persp_rh_no.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4091aee1139b1845).

- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26742)

  **Форма вызова [`glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26742):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_rh_zo(input_aspect input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L33) · [persp_rh_zo.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da1fdcdfca82ffd8).

- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27255)

  **Форма вызова [`glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27255):**

  ```lm2
  math\linear\cglm\glmc_perspective_rh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L25) · [persp_rh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_586cc202f9483802).

- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27264)

  **Форма вызова [`glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27264):**

  ```lm2
  math\linear\cglm\glmc_perspective_rh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L25) · [persp_rh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5907e27f721f8ca).

- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L18803)

  **Форма вызова [`glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L18803):**

  ```lm2
  math\linear\cglm\glms_aabb_frustum(input_box input_planes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [box.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9b1b178308c52be).

- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L16078)

  настроить матрицу перспективной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L16078):**

  ```lm2
  math\linear\cglm\glms_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L87) · [cam.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70ef43710c4afb94).

- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L19050)

  находит ограничивающую рамку усеченной пирамиды относительно заданной матрицы, например. Посмотреть коврик

  **Форма вызова [`glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L19050):**

  ```lm2
  math\linear\cglm\glms_frustum_box(input_corners input_m input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L111) · [frustum.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5e8369de12f5563).

- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L10156)

  находит усеченный центр обзора

  **Результат:** просмотреть центр пирамиды

  **Форма вызова [`glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L10156):**

  ```lm2
  math\linear\cglm\glms_frustum_center(input_corners)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L94) · [frustum.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c13fd489f70fa7ef).

- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L22237)

  извлекает углы усеченного конуса просмотра, используя координаты пространства отсечения

  **Форма вызова [`glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L22237):**

  ```lm2
  math\linear\cglm\glms_frustum_corners(input_invMat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L63) · [frustum.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a883246a5ceed9e).

- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L19066)

  находит углы плоскостей, которые находятся между ближней и дальней плоскостями (параллельно)

  **Форма вызова [`glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L19066):**

  ```lm2
  math\linear\cglm\glms_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L129) · [frustum.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5fb8b52c6b80ec4).

- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16090)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16090):**

  ```lm2
  math\linear\cglm\glms_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L44) · [persp_lh_no.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0703fb1afd4bef5d).

- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16102)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16102):**

  ```lm2
  math\linear\cglm\glms_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L44) · [persp_lh_zo.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb19ab6edb74ad22).

- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L22225)

  выдержки просмотра усеченных плоскостей

  **Форма вызова [`glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L22225):**

  ```lm2
  math\linear\cglm\glms_frustum_planes(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [frustum.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L38) · [frustum.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7718980b9df1594).

- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16114)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16114):**

  ```lm2
  math\linear\cglm\glms_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L44) · [persp_rh_no.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a3d00913285be91b).

- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16126)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16126):**

  ```lm2
  math\linear\cglm\glms_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L44) · [persp_rh_zo.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d48281b6565743f).

<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |
| `dest` | Матрица вида 4 × 4; `glms_*` возвращает её значением. |

- [`math\linear\look`](../../docs/core_catalog/bindings/math.lm2#L24131)

  настроить матрицу просмотра

  **Форма вызова [`glm_look`](../../docs/core_catalog/bindings/math.lm2#L24131):**

  ```lm2
  math\linear\cglm\look(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:406](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L406) · [cam.h:422](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_143b6e3b871d6874).

- [`math\linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L23918)

  настроить матрицу просмотра

  **Форма вызова [`glm_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L23918):**

  ```lm2
  math\linear\cglm\look_anyup(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L430) · [cam.h:442](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c24f6d3f84eb2e76).

- [`math\linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L23926)

  настроить матрицу вида с левой системой координат

  **Форма вызова [`glm_look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L23926):**

  ```lm2
  math\linear\cglm\look_anyup_lh(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L81) · [view_lh.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f0bfdf25e20b6b9).

- [`math\linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L23934)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L23934):**

  ```lm2
  math\linear\cglm\look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L58) · [view_lh_no.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09a766f66a79c2e0).

- [`math\linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L23942)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L23942):**

  ```lm2
  math\linear\cglm\look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L58) · [view_lh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1db759747636a7f8).

- [`math\linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L23950)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L23950):**

  ```lm2
  math\linear\cglm\look_anyup_rh(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L81) · [view_rh.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea568fd1da798fc4).

- [`math\linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L23958)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L23958):**

  ```lm2
  math\linear\cglm\look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L58) · [view_rh_no.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e578a5e77699de8).

- [`math\linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L23966)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L23966):**

  ```lm2
  math\linear\cglm\look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L58) · [view_rh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c68e72dab62c27f5).

- [`math\linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L24140)

  настроить матрицу вида с левой системой координат

  **Форма вызова [`glm_look_lh`](../../docs/core_catalog/bindings/math.lm2#L24140):**

  ```lm2
  math\linear\cglm\look_lh(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L59) · [view_lh.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5c63caa89b960aa).

- [`math\linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L24149)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L24149):**

  ```lm2
  math\linear\cglm\look_lh_no(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L38) · [view_lh_no.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_781bfdfa89f2c657).

- [`math\linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L24158)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L24158):**

  ```lm2
  math\linear\cglm\look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L38) · [view_lh_zo.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_802a759ec5efc149).

- [`math\linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L24167)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh`](../../docs/core_catalog/bindings/math.lm2#L24167):**

  ```lm2
  math\linear\cglm\look_rh(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L59) · [view_rh.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_837a7a3aec28d131).

- [`math\linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L24176)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L24176):**

  ```lm2
  math\linear\cglm\look_rh_no(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L38) · [view_rh_no.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2408e30269957c3).

- [`math\linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L24185)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L24185):**

  ```lm2
  math\linear\cglm\look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L38) · [view_rh_zo.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_653f8af12894127f).

- [`math\linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L24022)

  настроить матрицу просмотра

  **Форма вызова [`glm_lookat`](../../docs/core_catalog/bindings/math.lm2#L24022):**

  ```lm2
  math\linear\cglm\lookat(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:385](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L385) · [cam.h:398](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73e353c65a8ffad8).

- [`math\linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L24031)

  настроить матрицу просмотра (LH)

  **Форма вызова [`glm_lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L24031):**

  ```lm2
  math\linear\cglm\lookat_lh(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L21) · [view_lh.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_588a485cda61ad51).

- [`math\linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L24040)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L24040):**

  ```lm2
  math\linear\cglm\lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L21) · [view_lh_no.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d121436b3fddbc2).

- [`math\linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L24049)

  настроить матрицу вида в левой системе координат.

  **Форма вызова [`glm_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L24049):**

  ```lm2
  math\linear\cglm\lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L21) · [view_lh_zo.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb4e7fa9a291053e).

- [`math\linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L24058)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L24058):**

  ```lm2
  math\linear\cglm\lookat_rh(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L21) · [view_rh.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18d43807e6bf64ab).

- [`math\linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L24067)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L24067):**

  ```lm2
  math\linear\cglm\lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L21) · [view_rh_no.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba07661e487cf470).

- [`math\linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L24076)

  настроить матрицу вида с правосторонней системой координат.

  **Форма вызова [`glm_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L24076):**

  ```lm2
  math\linear\cglm\lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L21) · [view_rh_zo.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b204c305db6f0a0a).

- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L24090)

  **Форма вызова [`glmc_look`](../../docs/core_catalog/bindings/math.lm2#L24090):**

  ```lm2
  math\linear\cglm\glmc_look(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L80) · [cam.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6968ac60d5b0b277).

- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L23882)

  **Форма вызова [`glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L23882):**

  ```lm2
  math\linear\cglm\glmc_look_anyup(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L84) · [cam.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_600e6c49981e119b).

- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L23889)

  **Форма вызова [`glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L23889):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_no.h#L26) · [view_lh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_no.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cca73733ddac50e9).

- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L23896)

  **Форма вызова [`glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L23896):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_zo.h#L26) · [view_lh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_zo.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_367446c17ecc476b).

- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L23903)

  **Форма вызова [`glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L23903):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_no.h#L26) · [view_rh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_no.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f6bd05e51de4292).

- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L23910)

  **Форма вызова [`glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L23910):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_zo.h#L26) · [view_rh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_zo.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f78ab03131db3966).

- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L24098)

  **Форма вызова [`glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L24098):**

  ```lm2
  math\linear\cglm\glmc_look_lh_no(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_no.h#L22) · [view_lh_no.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_no.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da0f9b97139da85c).

- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L24106)

  **Форма вызова [`glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L24106):**

  ```lm2
  math\linear\cglm\glmc_look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_zo.h#L22) · [view_lh_zo.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_zo.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72722057c5b7d249).

- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L24114)

  **Форма вызова [`glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L24114):**

  ```lm2
  math\linear\cglm\glmc_look_rh_no(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_no.h#L22) · [view_rh_no.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_no.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd36f3e349ed7d1d).

- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L24122)

  **Форма вызова [`glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L24122):**

  ```lm2
  math\linear\cglm\glmc_look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_zo.h#L22) · [view_rh_zo.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_zo.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_634c47414b38d259).

- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L23981)

  **Форма вызова [`glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L23981):**

  ```lm2
  math\linear\cglm\glmc_lookat(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:76](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L76) · [cam.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_44c30dcec7fa4334).

- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L23989)

  **Форма вызова [`glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L23989):**

  ```lm2
  math\linear\cglm\glmc_lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_no.h#L18) · [view_lh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_no.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f49562e06c2c4fe).

- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L23997)

  **Форма вызова [`glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L23997):**

  ```lm2
  math\linear\cglm\glmc_lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_zo.h#L18) · [view_lh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_zo.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5289f6191f985b67).

- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L24005)

  **Форма вызова [`glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L24005):**

  ```lm2
  math\linear\cglm\glmc_lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_no.h#L18) · [view_rh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_no.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db91dabb6efacddc).

- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L24013)

  **Форма вызова [`glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L24013):**

  ```lm2
  math\linear\cglm\glmc_lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_zo.h#L18) · [view_rh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_zo.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3dbb93641c527afc).

- [`math\linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L13881)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_look`](../../docs/core_catalog/bindings/math.lm2#L13881):**

  ```lm2
  math\linear\cglm\glms_look(input_eye input_dir input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:371](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L371) · [cam.h:387](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07414bc65cd43974).

- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L13834)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L13834):**

  ```lm2
  math\linear\cglm\glms_look_anyup(input_eye input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:399](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L399) · [cam.h:411](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_496b58c06f33d745).

- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13842)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13842):**

  ```lm2
  math\linear\cglm\glms_look_anyup_lh_no(input_eye input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L69) · [view_lh_no.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7f81fefb2b08de83).

<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |
| `dest` | Матрица или массив результата; `glms_*` возвращает соответствующую структуру значением. |

- [`math\linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L27582)

  настроить матрицу ортогональной проекции

  **Форма вызова [`glm_ortho`](../../docs/core_catalog/bindings/math.lm2#L27582):**

  ```lm2
  math\linear\cglm\ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L122) · [cam.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b39551fd5d29e222).

- [`math\linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L18483)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L18483):**

  ```lm2
  math\linear\cglm\ortho_aabb(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L150) · [cam.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd6c4c6d3981d09f).

- [`math\linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18491)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18491):**

  ```lm2
  math\linear\cglm\ortho_aabb_lh_no(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L71) · [ortho_lh_no.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5b660e4528b0ac3).

- [`math\linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18499)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18499):**

  ```lm2
  math\linear\cglm\ortho_aabb_lh_zo(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L70) · [ortho_lh_zo.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4354c1ea6db8bec1).

- [`math\linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L18685)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L18685):**

  ```lm2
  math\linear\cglm\ortho_aabb_p(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:172](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L172) · [cam.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_362a3f5cf47f9eaa).

- [`math\linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18694)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18694):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L90) · [ortho_lh_no.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7abc0eb6f8d9fb2).

- [`math\linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18703)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18703):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L88) · [ortho_lh_zo.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2289b34170d58b99).

- [`math\linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18712)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18712):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L90) · [ortho_rh_no.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d144793966157c1f).

- [`math\linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18721)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18721):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L89) · [ortho_rh_zo.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9de26043316ed8d1).

- [`math\linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L18729)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Форма вызова [`glm_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L18729):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L195) · [cam.h:206](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6455a65d31d421de).

- [`math\linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18738)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18738):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L110) · [ortho_lh_no.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b91b78e35cc0f73).

- [`math\linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18747)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18747):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L107) · [ortho_lh_zo.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_332e344bc3bd6db9).

- [`math\linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18756)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18756):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L110) · [ortho_rh_no.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c0591b5b1a14e2b).

- [`math\linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18765)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18765):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L109) · [ortho_rh_zo.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c2a12d64802b6907).

- [`math\linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18507)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18507):**

  ```lm2
  math\linear\cglm\ortho_aabb_rh_no(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L71) · [ortho_rh_no.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6002f4ffd13a935).

- [`math\linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18515)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространство отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18515):**

  ```lm2
  math\linear\cglm\ortho_aabb_rh_zo(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L70) · [ortho_rh_zo.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dfea6b562c78cb49).

- [`math\linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L26602)

  настроить матрицу ортогональной проекции единицы

  **Форма вызова [`glm_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L26602):**

  ```lm2
  math\linear\cglm\ortho_default(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L218) · [cam.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_398c3c0a19c42acb).

- [`math\linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26609)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26609):**

  ```lm2
  math\linear\cglm\ortho_default_lh_no(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L130) · [ortho_lh_no.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0030ee2354a3908).

- [`math\linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26616)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26616):**

  ```lm2
  math\linear\cglm\ortho_default_lh_zo(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L126) · [ortho_lh_zo.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6caf355f8b303a9a).

- [`math\linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26623)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26623):**

  ```lm2
  math\linear\cglm\ortho_default_rh_no(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L130) · [ortho_rh_no.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb38259a4baf81b2).

- [`math\linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26630)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26630):**

  ```lm2
  math\linear\cglm\ortho_default_rh_zo(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L129) · [ortho_rh_zo.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18157cec2885afea).

- [`math\linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L27048)

  настроить матрицу ортогональной проекции с заданным размером CUBE

  **Форма вызова [`glm_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L27048):**

  ```lm2
  math\linear\cglm\ortho_default_s(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L238) · [cam.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fcf1c674d7643860).

- [`math\linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27057)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27057):**

  ```lm2
  math\linear\cglm\ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L151) · [ortho_lh_no.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee0b53723ba8be75).

- [`math\linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27066)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27066):**

  ```lm2
  math\linear\cglm\ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L146) · [ortho_lh_zo.h:156](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e36aa5ac0949e0f0).

- [`math\linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27075)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27075):**

  ```lm2
  math\linear\cglm\ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L151) · [ortho_rh_no.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3942e680a2a82936).

- [`math\linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27084)

  настроить матрицу ортогональной проекции заданного размера CUBE с правой системой координат и пространством отсечения со значениями глубины от нуля до единицы.

  **Форма вызова [`glm_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27084):**

  ```lm2
  math\linear\cglm\ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L149) · [ortho_rh_zo.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7865244db599d184).

- [`math\linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27594)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27594):**

  ```lm2
  math\linear\cglm\ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L35) · [ortho_lh_no.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d1e64bdacfd85349).

- [`math\linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27606)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27606):**

  ```lm2
  math\linear\cglm\ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L35) · [ortho_lh_zo.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d20aa1234c0e7c36).

- [`math\linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27618)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27618):**

  ```lm2
  math\linear\cglm\ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L35) · [ortho_rh_no.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63e8c639f9c78759).

- [`math\linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27630)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27630):**

  ```lm2
  math\linear\cglm\ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L35) · [ortho_rh_zo.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c1d03ef3b0252b2).

- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L27526)

  **Форма вызова [`glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L27526):**

  ```lm2
  math\linear\cglm\glmc_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L25) · [cam.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5661efce0a541f12).

- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L18452)

  **Форма вызова [`glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L18452):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L32) · [cam.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99fa5debef67fb7d).

- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18458)

  **Форма вызова [`glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18458):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_lh_no(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L25) · [ortho_lh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10e0b028afc7c95f).

- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18464)

  **Форма вызова [`glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18464):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_lh_zo(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L25) · [ortho_lh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0de83c181141776d).

- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L18614)

  **Форма вызова [`glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L18614):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:36](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L36) · [cam.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a4031173da9ebb4).

- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18621)

  **Форма вызова [`glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18621):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L29) · [ortho_lh_no.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46f7dd0b8921425b).

- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18628)

  **Форма вызова [`glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18628):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L29) · [ortho_lh_zo.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76eca5cd1f2fc542).

- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18635)

  **Форма вызова [`glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18635):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L29) · [ortho_rh_no.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_848377dbb7783d7d).

- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18642)

  **Форма вызова [`glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18642):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L29) · [ortho_rh_zo.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5d1c41b4bc51b16).

- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L18649)

  **Форма вызова [`glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L18649):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:40](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L40) · [cam.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9895cedc6e4a39b).

- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18656)

  **Форма вызова [`glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18656):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L33) · [ortho_lh_no.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8859388d32f78d58).

- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18663)

  **Форма вызова [`glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18663):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L33) · [ortho_lh_zo.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d871ae2ba476223c).

- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18670)

  **Форма вызова [`glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18670):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L33) · [ortho_rh_no.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6fb27d5fd368371a).

- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18677)

  **Форма вызова [`glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18677):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L33) · [ortho_rh_zo.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6effd72bdbdc149).

- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18470)

  **Форма вызова [`glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18470):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_rh_no(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L25) · [ortho_rh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0aa1247ddbac458f).

- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18476)

  **Форма вызова [`glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18476):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_rh_zo(input_box input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L25) · [ortho_rh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_155349e974cc0eb6).

- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L26559)

  **Форма вызова [`glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L26559):**

  ```lm2
  math\linear\cglm\glmc_ortho_default(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L44) · [cam.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e21b9a85d921a6).

- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26565)

  **Форма вызова [`glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26565):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_lh_no(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L37) · [ortho_lh_no.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fba5ab4663cc4efb).

- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26571)

  **Форма вызова [`glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26571):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_lh_zo(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L37) · [ortho_lh_zo.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d031319db660fdfe).

- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26577)

  **Форма вызова [`glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26577):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_rh_no(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L37) · [ortho_rh_no.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a1a1ca4d0b3fef3).

- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26583)

  **Форма вызова [`glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26583):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_rh_zo(input_aspect input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L37) · [ortho_rh_zo.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58b9c77814fbbfd9).

- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L27012)

  **Форма вызова [`glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L27012):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L48) · [cam.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a3fc657ece46677).

- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27019)

  **Форма вызова [`glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27019):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L41) · [ortho_lh_no.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ff6e62a7d268c0b).

- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27026)

  **Форма вызова [`glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27026):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L41) · [ortho_lh_zo.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c45bc05c0b5f5ee8).

- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27033)

  **Форма вызова [`glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27033):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L41) · [ortho_rh_no.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b02f84a54d9389a).

- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27040)

  **Форма вызова [`glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27040):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L41) · [ortho_rh_zo.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1eec311aef6ee01).

- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27537)

  **Форма вызова [`glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27537):**

  ```lm2
  math\linear\cglm\glmc_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L18) · [ortho_lh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5cadf38f3ab236f2).

- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27548)

  **Форма вызова [`glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27548):**

  ```lm2
  math\linear\cglm\glmc_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L18) · [ortho_lh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f829ca7f5194739d).

- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27559)

  **Форма вызова [`glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27559):**

  ```lm2
  math\linear\cglm\glmc_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L18) · [ortho_rh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fc2c14391ee74ba).

- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27570)

  **Форма вызова [`glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27570):**

  ```lm2
  math\linear\cglm\glmc_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L18) · [ortho_rh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf4fd96372c3436).

<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math\linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L11033)

  возвращает соотношение сторон перспективной проекции

  **Форма вызова [`glm_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L11033):**

  ```lm2
  math\linear\cglm\persp_aspect(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp.h#L37) · [persp.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0369d40ebb0d315e).

- [`math\linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11039)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11039):**

  ```lm2
  math\linear\cglm\persp_aspect_lh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L430) · [persp_lh_no.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_485817b3aa1cd6b7).

- [`math\linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11045)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11045):**

  ```lm2
  math\linear\cglm\persp_aspect_lh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:423](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L423) · [persp_lh_zo.h:431](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_210cfbe50f1085d0).

- [`math\linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11051)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11051):**

  ```lm2
  math\linear\cglm\persp_aspect_rh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L430) · [persp_rh_no.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4f48a03e3a691572).

- [`math\linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11057)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11057):**

  ```lm2
  math\linear\cglm\persp_aspect_rh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:425](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L425) · [persp_rh_zo.h:433](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85224c115c413598).

- [`math\linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L20546)

  разлагает усеченные значения перспективной проекции.

  **Форма вызова [`glm_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L20546):**

  ```lm2
  math\linear\cglm\persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:450](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L450) · [cam.h:463](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_375428a1a55411f3).

- [`math\linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L20368)

  разлагает далеко значение перспективной проекции.

  **Форма вызова [`glm_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L20368):**

  ```lm2
  math\linear\cglm\persp_decomp_far(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:569](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L569) · [cam.h:577](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd28a26fb552c99c).

- [`math\linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20375)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20375):**

  ```lm2
  math\linear\cglm\persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L362) · [persp_lh_no.h:372](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_809bb97a291834de).

- [`math\linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20383)

  разлагает дальнее значение перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20383):**

  ```lm2
  math\linear\cglm\persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:355](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L355) · [persp_lh_zo.h:365](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ced23dc5159e2ec).

- [`math\linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20390)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20390):**

  ```lm2
  math\linear\cglm\persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L362) · [persp_rh_no.h:372](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_742becf391f2261a).

- [`math\linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20398)

  разлагает дальнее значение перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20398):**

  ```lm2
  math\linear\cglm\persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:357](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L357) · [persp_rh_zo.h:367](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b582a6b3686268c).

- [`math\linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20559)

  разлагает значения усеченной пирамиды перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20559):**

  ```lm2
  math\linear\cglm\persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L227) · [persp_lh_no.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac9cd5869eb054e3).

- [`math\linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20572)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20572):**

  ```lm2
  math\linear\cglm\persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:224](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L224) · [persp_lh_zo.h:239](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f44a5b57f8ee4c8).

- [`math\linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L20439)

  разлагается вблизи значения перспективной проекции.

  **Форма вызова [`glm_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L20439):**

  ```lm2
  math\linear\cglm\persp_decomp_near(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:589](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L589) · [cam.h:597](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8920397baa7eca7d).

- [`math\linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20446)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20446):**

  ```lm2
  math\linear\cglm\persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L376) · [persp_lh_no.h:386](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76989286f05c7ca7).

- [`math\linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20454)

  разлагает ближайшее значение перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20454):**

  ```lm2
  math\linear\cglm\persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:369](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L369) · [persp_lh_zo.h:379](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_922e119386ef4fad).

- [`math\linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20461)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20461):**

  ```lm2
  math\linear\cglm\persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L376) · [persp_rh_no.h:386](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf8030afa76202cf).

- [`math\linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20469)

  разлагает ближайшее значение перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20469):**

  ```lm2
  math\linear\cglm\persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:371](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L371) · [persp_rh_zo.h:381](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5187fb000d2bb2c4).

- [`math\linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20585)

  разлагает значения усеченной пирамиды перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20585):**

  ```lm2
  math\linear\cglm\persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L227) · [persp_rh_no.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ee70d3c6c1ac3e9).

- [`math\linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20598)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20598):**

  ```lm2
  math\linear\cglm\persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:224](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L224) · [persp_rh_zo.h:239](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62951facf50a1a72).

- [`math\linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L20647)

  разлагает левые и правые значения перспективной проекции. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L20647):**

  ```lm2
  math\linear\cglm\persp_decomp_x(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:499](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L499) · [cam.h:509](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f59c698f52d76d37).

- [`math\linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20656)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20656):**

  ```lm2
  math\linear\cglm\persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:286](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L286) · [persp_lh_no.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d74dff2aca5b2223).

- [`math\linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20664)

  разлагает левые и правые значения перспективной проекции (ZO). x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20664):**

  ```lm2
  math\linear\cglm\persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:283](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L283) · [persp_lh_zo.h:293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f9728b1acac1658).

- [`math\linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20673)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20673):**

  ```lm2
  math\linear\cglm\persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:286](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L286) · [persp_rh_no.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b69424bfd742bcdb).

- [`math\linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20681)

  разлагает левые и правые значения перспективной проекции (ZO). x означает ось x (левая/правая ось)

  **Форма вызова [`glm_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20681):**

  ```lm2
  math\linear\cglm\persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:283](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L283) · [persp_rh_zo.h:293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e40fa2e0a4374f6f).

- [`math\linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L20813)

  разлагает верхние и нижние значения перспективной проекции. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L20813):**

  ```lm2
  math\linear\cglm\persp_decomp_y(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:523](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L523) · [cam.h:533](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b053727468b81b9).

- [`math\linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20822)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20822):**

  ```lm2
  math\linear\cglm\persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L312) · [persp_lh_no.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a26a4420a5d79d8).

- [`math\linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20831)

  разлагает верхние и нижние значения перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20831):**

  ```lm2
  math\linear\cglm\persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L306) · [persp_lh_zo.h:318](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2264562e13001527).

- [`math\linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20840)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20840):**

  ```lm2
  math\linear\cglm\persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L312) · [persp_rh_no.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b79daab582a304d).

- [`math\linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20849)

  разлагает верхние и нижние значения перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glm_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20849):**

  ```lm2
  math\linear\cglm\persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L307) · [persp_rh_zo.h:319](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e6c05be71ac3a5c).

- [`math\linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L20729)

  разлагает ближние и дальние значения перспективной проекции. z означает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L20729):**

  ```lm2
  math\linear\cglm\persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:547](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L547) · [cam.h:557](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01f4877c4b967757).

- [`math\linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20738)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20738):**

  ```lm2
  math\linear\cglm\persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L338) · [persp_lh_no.h:350](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ba10b23158103b9).

- [`math\linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20747)

  разлагает ближние и дальние значения перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20747):**

  ```lm2
  math\linear\cglm\persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:331](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L331) · [persp_lh_zo.h:343](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b964ce83fafe020).

- [`math\linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20756)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20756):**

  ```lm2
  math\linear\cglm\persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L338) · [persp_rh_no.h:350](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2bc57f4d11723206).

- [`math\linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20765)

  разлагает ближние и дальние значения перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glm_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20765):**

  ```lm2
  math\linear\cglm\persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:333](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L333) · [persp_rh_zo.h:345](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_073ccc7a9c527c90).

- [`math\linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L20294)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L20294):**

  ```lm2
  math\linear\cglm\persp_decompv(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:478](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L478) · [cam.h:487](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5492bf7b5717afdd).

- [`math\linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20302)

  разлагает значения усеченной пирамиды перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20302):**

  ```lm2
  math\linear\cglm\persp_decompv_lh_no(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L270) · [persp_lh_no.h:281](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ae1dcc7e21b95ad).

- [`math\linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20310)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с левой системой координат и пространством отсечения [0, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20310):**

  ```lm2
  math\linear\cglm\persp_decompv_lh_zo(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L267) · [persp_lh_zo.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_398ae00b3a4633a8).

- [`math\linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20318)

  разлагает значения усеченной пирамиды перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20318):**

  ```lm2
  math\linear\cglm\persp_decompv_rh_no(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L270) · [persp_rh_no.h:281](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eeabcc36ea8c5b8a).

- [`math\linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20326)

  разлагает значения усеченной пирамиды перспективной проекции на значения углов с правой системой координат и пространством отсечения [0, 1]. , это позволяет легко получить все значения одновременно

  **Форма вызова [`glm_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20326):**

  ```lm2
  math\linear\cglm\persp_decompv_rh_zo(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L267) · [persp_rh_zo.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99f1ee088b44d589).

- [`math\linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L11063)

  возвращает угол field зрения по оси Y (в радианах)

  **Форма вызова [`glm_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L11063):**

  ```lm2
  math\linear\cglm\persp_fovy(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp.h:23](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp.h#L23) · [persp.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f24841ef5aaf1b9).

- [`math\linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11070)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11070):**

  ```lm2
  math\linear\cglm\persp_fovy_lh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:415](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L415) · [persp_lh_no.h:426](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_386d98dda3b42c53).

- [`math\linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11077)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11077):**

  ```lm2
  math\linear\cglm\persp_fovy_lh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:408](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L408) · [persp_lh_zo.h:419](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2d24c4abe3000bf).

- [`math\linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11084)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11084):**

  ```lm2
  math\linear\cglm\persp_fovy_rh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:415](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L415) · [persp_rh_no.h:426](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6c328f50e3318fa).

- [`math\linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11091)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11091):**

  ```lm2
  math\linear\cglm\persp_fovy_rh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:410](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L410) · [persp_rh_zo.h:421](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74f34930d9aae3f3).

- [`math\linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L21762)

  возвращает размеры ближней и дальней плоскостей перспективной проекции

  **Форма вызова [`glm_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L21762):**

  ```lm2
  math\linear\cglm\persp_sizes(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:609](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L609) · [cam.h:618](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c714d345ca6470db).

- [`math\linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21771)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21771):**

  ```lm2
  math\linear\cglm\persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:390](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L390) · [persp_lh_no.h:401](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c6632b28d3138d4b).

- [`math\linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21780)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21780):**

  ```lm2
  math\linear\cglm\persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:383](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L383) · [persp_lh_zo.h:394](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85b979a5cdb27c17).

- [`math\linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21789)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glm_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21789):**

  ```lm2
  math\linear\cglm\persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:390](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L390) · [persp_rh_no.h:401](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c19e6f1dfbff8ca7).

- [`math\linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21798)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glm_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21798):**

  ```lm2
  math\linear\cglm\persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:385](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L385) · [persp_rh_zo.h:396](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6c8e025850d8495).

- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L10982)

  **Форма вызова [`glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L10982):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L132) · [cam.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa7ad9cee9b78bcc).

- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10987)

  **Форма вызова [`glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10987):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_lh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L86) · [persp_lh_no.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5ca87aa9e75aca9).

- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10992)

  **Форма вызова [`glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10992):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_lh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L86) · [persp_lh_zo.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee80db376f5c22e6).

- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10997)

  **Форма вызова [`glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10997):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_rh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L86) · [persp_rh_no.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62ddf01de14f30e5).

- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11002)

  **Форма вызова [`glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11002):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_rh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L86) · [persp_rh_zo.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f3d0dc8df28942f).

- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L20490)

  **Форма вызова [`glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L20490):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L88) · [cam.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6cb8d53e5a06e3a6).

- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L20337)

  **Форма вызова [`glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L20337):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L120) · [cam.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b192a63460cdabe6).

- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20343)

  **Форма вызова [`glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20343):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L70) · [persp_lh_no.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b2735501018fcfd).

- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20349)

  **Форма вызова [`glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20349):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L70) · [persp_lh_zo.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af08a9f8fddc6822).

- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20355)

  **Форма вызова [`glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20355):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L70) · [persp_rh_no.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87f2a9faa1c3b698).

- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20361)

  **Форма вызова [`glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20361):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L70) · [persp_rh_zo.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee943502e2167a17).

- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20501)

  **Форма вызова [`glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20501):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L41) · [persp_lh_no.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58d785af761b6ee1).

- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20512)

  **Форма вызова [`glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20512):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L41) · [persp_lh_zo.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58263120bfdcdeb9).

- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L20408)

  **Форма вызова [`glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L20408):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L124) · [cam.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96f0ae5df0396c7e).

- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20414)

  **Форма вызова [`glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20414):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L74) · [persp_lh_no.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6417a1a299655a5d).

- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20420)

  **Форма вызова [`glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20420):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L74) · [persp_lh_zo.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_797536470fae2a0e).

- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20426)

  **Форма вызова [`glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20426):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L74) · [persp_rh_no.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a07f1b5bb09b2f37).

- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20432)

  **Форма вызова [`glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20432):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L74) · [persp_rh_zo.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a6caad036a6391f).

- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20523)

  **Форма вызова [`glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20523):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L41) · [persp_rh_no.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d83be62c5e94f65).

- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20534)

  **Форма вызова [`glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20534):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L41) · [persp_rh_zo.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33d8efaaba85e9a7).

- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L20611)

  **Форма вызова [`glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L20611):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L102) · [cam.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d3d1aa3769bb286f).

- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20618)

  **Форма вызова [`glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20618):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L52) · [persp_lh_no.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_268cf4ae4a00572d).

- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20625)

  **Форма вызова [`glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20625):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L52) · [persp_lh_zo.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2c25b736358b783).

- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20632)

  **Форма вызова [`glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20632):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L52) · [persp_rh_no.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f4ea809623282189).

- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20639)

  **Форма вызова [`glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20639):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L52) · [persp_rh_zo.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cba00fcb1c58fada).

- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L20777)

  **Форма вызова [`glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L20777):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L108) · [cam.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06f06110195b8425).

- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20784)

  **Форма вызова [`glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20784):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L58) · [persp_lh_no.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9abdb0fa3b82985a).

- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20791)

  **Форма вызова [`glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20791):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L58) · [persp_lh_zo.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8e05ab67a344204).

- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20798)

  **Форма вызова [`glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20798):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L58) · [persp_rh_no.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28d50dabc324742c).

- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20805)

  **Форма вызова [`glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20805):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L58) · [persp_rh_zo.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_407a303446be4c44).

- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L20693)

  **Форма вызова [`glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L20693):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L114) · [cam.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3f6597dfdec7c87b).

- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20700)

  **Форма вызова [`glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20700):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L64) · [persp_lh_no.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_106087bb9c42b7ee).

- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20707)

  **Форма вызова [`glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20707):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L64) · [persp_lh_zo.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5421415b49d247c5).

- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20714)

  **Форма вызова [`glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20714):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L64) · [persp_rh_no.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c9af5c2f93812d34).

- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20721)

  **Форма вызова [`glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20721):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L64) · [persp_rh_zo.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_605a0f13b7b9ee60).

- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L20263)

  **Форма вызова [`glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L20263):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L98) · [cam.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20e203d607945ee2).

- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20269)

  **Форма вызова [`glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20269):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_lh_no(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L48) · [persp_lh_no.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_749e96f47b54a78a).

- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20275)

  **Форма вызова [`glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20275):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_lh_zo(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L48) · [persp_lh_zo.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c41b8b0210d4db6).

- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20281)

  **Форма вызова [`glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20281):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_rh_no(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L48) · [persp_rh_no.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b440d91077eaee9f).

- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20287)

  **Форма вызова [`glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20287):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_rh_zo(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L48) · [persp_rh_zo.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b314382b0a4938b7).

- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L11007)

  **Форма вызова [`glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L11007):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L128) · [cam.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13d0411901241939).

- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11012)

  **Форма вызова [`glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11012):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_lh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L82) · [persp_lh_no.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c7c3e9b277062d6).

- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11017)

  **Форма вызова [`glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11017):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_lh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L82) · [persp_lh_zo.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e923376086f04ea).

- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11022)

  **Форма вызова [`glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11022):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_rh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L82) · [persp_rh_no.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_75380f36c7e3cee9).

- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11027)

  **Форма вызова [`glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11027):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_rh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L82) · [persp_rh_zo.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a51c4eacd46db29).

- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L21726)

  **Форма вызова [`glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L21726):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L136) · [cam.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4cf1e9c6c56ba2d).

- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21733)

  **Форма вызова [`glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21733):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L78) · [persp_lh_no.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df693b61582f5025).

- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21740)

  **Форма вызова [`glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21740):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L78) · [persp_lh_zo.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f05a1a27100ec86b).

- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21747)

  **Форма вызова [`glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21747):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L78) · [persp_rh_no.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4bf6ecc81d0e47f7).

- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21754)

  **Форма вызова [`glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21754):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L78) · [persp_rh_zo.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b076ed879eb2320).

<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Преобразованные координаты; `glms_*` возвращает их значением. |

- [`math\linear\project`](../../docs/core_catalog/bindings/math.lm2#L23842)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project`](../../docs/core_catalog/bindings/math.lm2#L23842):**

  ```lm2
  math\linear\cglm\project(input_pos input_m input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L95) · [project.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_183565c8c63aed11).

- [`math\linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L23851)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project_no`](../../docs/core_catalog/bindings/math.lm2#L23851):**

  ```lm2
  math\linear\cglm\project_no(input_pos input_m input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L57) · [project_no.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_230a55218a272d8d).

- [`math\linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L23721)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z`](../../docs/core_catalog/bindings/math.lm2#L23721):**

  ```lm2
  math\linear\cglm\project_z(input_v input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L117) · [project.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7b934b3f2519d6d).

- [`math\linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L23729)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L23729):**

  ```lm2
  math\linear\cglm\project_z_no(input_v input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L86) · [project_no.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a1cb0e02f1ff8b6).

- [`math\linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L23737)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glm_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L23737):**

  ```lm2
  math\linear\cglm\project_z_zo(input_v input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L88) · [project_zo.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66e1f3583cc16c29).

- [`math\linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L23860)

  сопоставить координаты object с координатами окна

  **Форма вызова [`glm_project_zo`](../../docs/core_catalog/bindings/math.lm2#L23860):**

  ```lm2
  math\linear\cglm\project_zo(input_pos input_m input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L57) · [project_zo.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2aab7c6d9b0e6c78).

- [`math\linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L23869)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unproject`](../../docs/core_catalog/bindings/math.lm2#L23869):**

  ```lm2
  math\linear\cglm\unproject(input_pos input_m input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L63) · [project.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f01cfecb13423a7).

- [`math\linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L23777)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L23777):**

  ```lm2
  math\linear\cglm\unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L27) · [project.h:55](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_160fee9353bf789c).

- [`math\linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L23786)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L23786):**

  ```lm2
  math\linear\cglm\unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L16) · [project_no.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9338f4e61c9e9b47).

- [`math\linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L23795)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Форма вызова [`glm_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L23795):**

  ```lm2
  math\linear\cglm\unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L16) · [project_zo.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c967b46159212d03).

- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L23809)

  **Форма вызова [`glmc_project`](../../docs/core_catalog/bindings/math.lm2#L23809):**

  ```lm2
  math\linear\cglm\glmc_project(input_pos input_m input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L26) · [project.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e99ecb9f11f4c07).

- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L23817)

  **Форма вызова [`glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L23817):**

  ```lm2
  math\linear\cglm\glmc_project_no(input_pos input_m input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_no.h#L22) · [project_no.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_no.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62b54576825777f7).

- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L23696)

  **Форма вызова [`glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L23696):**

  ```lm2
  math\linear\cglm\glmc_project_z(input_pos input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L30) · [project.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7a1c175459340c1).

- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L23702)

  **Форма вызова [`glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L23702):**

  ```lm2
  math\linear\cglm\glmc_project_z_no(input_pos input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_no.h#L26) · [project_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_no.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b7eb401ce302191).

- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L23708)

  **Форма вызова [`glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L23708):**

  ```lm2
  math\linear\cglm\glmc_project_z_zo(input_pos input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_zo.h#L26) · [project_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_zo.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97bef63ec98e47b0).

- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L23825)

  **Форма вызова [`glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L23825):**

  ```lm2
  math\linear\cglm\glmc_project_zo(input_pos input_m input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_zo.h#L22) · [project_zo.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_zo.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_688c8668beb3df89).

- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L23833)

  **Форма вызова [`glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L23833):**

  ```lm2
  math\linear\cglm\glmc_unproject(input_pos input_m input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L22) · [project.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74480b0dd0f85e38).

- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L23752)

  **Форма вызова [`glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L23752):**

  ```lm2
  math\linear\cglm\glmc_unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L18) · [project.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc471cf25e5e9877).

- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L23760)

  **Форма вызова [`glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L23760):**

  ```lm2
  math\linear\cglm\glmc_unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_no.h#L18) · [project_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_no.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_123af4bd2580fe54).

- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L23768)

  **Форма вызова [`glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L23768):**

  ```lm2
  math\linear\cglm\glmc_unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_zo.h#L18) · [project_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_zo.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b73cd4f5f9408a63).

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
