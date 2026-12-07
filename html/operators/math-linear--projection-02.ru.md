# Камеры и проекции — 2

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


<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |

- [`math\linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13850)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13850):**

  ```lm2
  math\linear\cglm\glms_look_anyup_lh_zo(input_eye input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L69) · [view_lh_zo.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09740d3b64c3e7a9).

- [`math\linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13858)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13858):**

  ```lm2
  math\linear\cglm\glms_look_anyup_rh_no(input_eye input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L69) · [view_rh_no.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b8d3e73eaa63d79).

- [`math\linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13866)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13866):**

  ```lm2
  math\linear\cglm\glms_look_anyup_rh_zo(input_eye input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L69) · [view_rh_zo.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ffe9a17e279dc06).

- [`math\linear\glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13890)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13890):**

  ```lm2
  math\linear\cglm\glms_look_lh_no(input_eye input_dir input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L45) · [view_lh_no.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a8bc0b2cb215c6a).

- [`math\linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13899)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13899):**

  ```lm2
  math\linear\cglm\glms_look_lh_zo(input_eye input_dir input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L45) · [view_lh_zo.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6af50cad745f7032).

- [`math\linear\glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13908)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13908):**

  ```lm2
  math\linear\cglm\glms_look_rh_no(input_eye input_dir input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L45) · [view_rh_no.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40a0b0707f7dac41).

- [`math\linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13917)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13917):**

  ```lm2
  math\linear\cglm\glms_look_rh_zo(input_eye input_dir input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L45) · [view_rh_zo.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cbf4a7a5724b4678).

- [`math\linear\glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L13785)

  настроить матрицу просмотра

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L13785):**

  ```lm2
  math\linear\cglm\glms_lookat(input_eye input_center input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:346](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L346) · [cam.h:359](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43f0acc7e99bbd3a).

- [`math\linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13794)

  настройте матрицу вида с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13794):**

  ```lm2
  math\linear\cglm\glms_lookat_lh_no(input_eye input_center input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_no.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L24) · [view_lh_no.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0370c64d648e127b).

- [`math\linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13803)

  настройте матрицу вида с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13803):**

  ```lm2
  math\linear\cglm\glms_lookat_lh_zo(input_eye input_center input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_lh_zo.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L24) · [view_lh_zo.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a217275c227707ac).

- [`math\linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13812)

  настройте матрицу вида с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13812):**

  ```lm2
  math\linear\cglm\glms_lookat_rh_no(input_eye input_center input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_no.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L24) · [view_rh_no.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9412f11cb0b87e89).

- [`math\linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13821)

  настройте матрицу вида с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13821):**

  ```lm2
  math\linear\cglm\glms_lookat_rh_zo(input_eye input_center input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [view_rh_zo.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L24) · [view_rh_zo.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6f9461059b5c6ac).

<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |

- [`math\linear\glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L16138)

  настроить матрицу ортогональной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L16138):**

  ```lm2
  math\linear\cglm\glms_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L114) · [cam.h:127](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1140c4b5192df8f).

- [`math\linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L10081)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L10081):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb(input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:141](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L141) · [cam.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb08f8681bfadbe0).

- [`math\linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10089)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10089):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_lh_no(input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L53) · [ortho_lh_no.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09697bbe411254c5).

- [`math\linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10097)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10097):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_lh_zo(input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L53) · [ortho_lh_zo.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10aa8b6f459b1a4e).

- [`math\linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L18854)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L18854):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L163) · [cam.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec946bf0b253f641).

- [`math\linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18863)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18863):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p_lh_no(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L75) · [ortho_lh_no.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd9958621b510a50).

- [`math\linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18872)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18872):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p_lh_zo(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L75) · [ortho_lh_zo.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2cc4bbab08e89593).

- [`math\linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18881)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18881):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p_rh_no(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L75) · [ortho_rh_no.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8241b7afb8de84a).

- [`math\linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18890)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18890):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p_rh_zo(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L75) · [ortho_rh_zo.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_029490eed82abf94).

- [`math\linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L18898)

  настроить матрицу ортогональной проекции, используя ограничивающую рамку

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L18898):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:186](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L186) · [cam.h:197](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf0825ce942ed326).

- [`math\linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18907)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18907):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz_lh_no(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L98) · [ortho_lh_no.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2d8ac2724d762ce).

- [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18916)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18916):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz_lh_zo(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L98) · [ortho_lh_zo.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc4ede751d3b5e3d).

- [`math\linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18925)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18925):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz_rh_no(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L98) · [ortho_rh_no.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b0c9cab8557f9e3f).

- [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18934)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18934):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz_rh_zo(input_box input_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L98) · [ortho_rh_zo.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8d5eac1a464db33).

- [`math\linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10105)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10105):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_rh_no(input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L53) · [ortho_rh_no.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba57767fe61810ff).

- [`math\linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L10113)

  настройте матрицу ортогональной проекции, используя ограничивающую рамку с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L10113):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_rh_zo(input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L53) · [ortho_rh_zo.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a08ed77a99e538eb).

- [`math\linear\glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L15836)

  настроить матрицу ортогональной проекции единицы

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L15836):**

  ```lm2
  math\linear\cglm\glms_ortho_default(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L209) · [cam.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26fb6b9d3dd4f2c6).

- [`math\linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15843)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15843):**

  ```lm2
  math\linear\cglm\glms_ortho_default_lh_no(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L121) · [ortho_lh_no.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c0081e6306049c67).

- [`math\linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15850)

  настройте единичную матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15850):**

  ```lm2
  math\linear\cglm\glms_ortho_default_lh_zo(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L121) · [ortho_lh_zo.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a1681fcd0fae9fe).

- [`math\linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15857)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15857):**

  ```lm2
  math\linear\cglm\glms_ortho_default_rh_no(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L121) · [ortho_rh_no.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_070dc813de3d8a90).

- [`math\linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15864)

  настройте единичную матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15864):**

  ```lm2
  math\linear\cglm\glms_ortho_default_rh_zo(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L121) · [ortho_rh_zo.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73362d7bf4721d32).

- [`math\linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L15789)

  настроить матрицу ортогональной проекции с заданным размером CUBE

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L15789):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s(input_aspect input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:229](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L229) · [cam.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23cdee86e89495ed).

- [`math\linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15798)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15798):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s_lh_no(input_aspect input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L137) · [ortho_lh_no.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ab0639acd51f4b73).

- [`math\linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15807)

  настроить матрицу ортогональной проекции с заданным размером CUBE с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15807):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s_lh_zo(input_aspect input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L137) · [ortho_lh_zo.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9233f7ad1040bbb2).

- [`math\linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15816)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15816):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s_rh_no(input_aspect input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L137) · [ortho_rh_no.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09061111d44b5cd7).

- [`math\linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15825)

  настроить матрицу ортогональной проекции с заданным размером CUBE с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15825):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s_rh_zo(input_aspect input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L137) · [ortho_rh_zo.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a7a5a0f1deca5d8).

- [`math\linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16150)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16150):**

  ```lm2
  math\linear\cglm\glms_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_no.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L30) · [ortho_lh_no.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f1384d8f738880e).

- [`math\linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16162)

  настройте матрицу ортогональной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16162):**

  ```lm2
  math\linear\cglm\glms_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_lh_zo.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L30) · [ortho_lh_zo.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3bdc9037988ac585).

- [`math\linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16174)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16174):**

  ```lm2
  math\linear\cglm\glms_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_no.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L30) · [ortho_rh_no.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6c2cc7df2681f75c).

- [`math\linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16186)

  настройте матрицу ортогональной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16186):**

  ```lm2
  math\linear\cglm\glms_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ortho_rh_zo.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L30) · [ortho_rh_zo.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1401b99b2956009).

<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math\linear\glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L11244)

  возвращает соотношение сторон перспективной проекции

  **Форма вызова [`glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L11244):**

  ```lm2
  math\linear\cglm\glms_persp_aspect(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:606](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L606) · [cam.h:613](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_727b8556ccba77e2).

- [`math\linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11250)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11250):**

  ```lm2
  math\linear\cglm\glms_persp_aspect_lh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L282) · [persp_lh_no.h:291](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6aed8cb3d6c8503).

- [`math\linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11256)

  возвращает соотношение сторон перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11256):**

  ```lm2
  math\linear\cglm\glms_persp_aspect_lh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L282) · [persp_lh_zo.h:291](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_497775c12ef21b3b).

- [`math\linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11262)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11262):**

  ```lm2
  math\linear\cglm\glms_persp_aspect_rh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L282) · [persp_rh_no.h:291](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b3f3182cb6c3965).

- [`math\linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11268)

  возвращает соотношение сторон перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11268):**

  ```lm2
  math\linear\cglm\glms_persp_aspect_rh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L282) · [persp_rh_zo.h:291](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_67f587c0f61bbb73).

- [`math\linear\glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L21999)

  разлагает усеченные значения перспективной проекции.

  **Форма вызова [`glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L21999):**

  ```lm2
  math\linear\cglm\glms_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:423](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L423) · [cam.h:436](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_317f1913f812243e).

- [`math\linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L21910)

  разлагает далеко значение перспективной проекции.

  **Форма вызова [`glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L21910):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:544](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L544) · [cam.h:552](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_146fe14a5465c91a).

- [`math\linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21917)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21917):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L238) · [persp_lh_no.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da06b228a2e0d2d7).

- [`math\linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21924)

  разлагает дальнее значение перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21924):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L238) · [persp_lh_zo.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf070b929dc97aed).

- [`math\linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21931)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21931):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L238) · [persp_rh_no.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0749a9d7d6e2349d).

- [`math\linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21938)

  разлагает дальнее значение перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21938):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L238) · [persp_rh_zo.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d9bc553dc310b7f8).

- [`math\linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22012)

  разлагает усеченные значения перспективной проекции. с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22012):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L147) · [persp_lh_no.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec3f4c2c19987a43).

- [`math\linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22025)

  разлагает усеченные значения перспективной проекции. с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22025):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L147) · [persp_lh_zo.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_64c4d849a4684601).

- [`math\linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L21949)

  разлагается вблизи значения перспективной проекции.

  **Форма вызова [`glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L21949):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:564](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L564) · [cam.h:572](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_020e3d1e6c4dd00c).

- [`math\linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21956)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21956):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L252) · [persp_lh_no.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_806aeb9f9096b8e5).

- [`math\linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21963)

  разлагает близкое значение перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21963):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L252) · [persp_lh_zo.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b94e4323bd0f69b3).

- [`math\linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21970)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21970):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L252) · [persp_rh_no.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6668845928c281b8).

- [`math\linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21977)

  разлагает близкое значение перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21977):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L252) · [persp_rh_zo.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8fdc9f968f4f83ab).

- [`math\linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22038)

  разлагает усеченные значения перспективной проекции. с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22038):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L147) · [persp_rh_no.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e4793fb5c81a4d).

- [`math\linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22051)

  разлагает усеченные значения перспективной проекции. с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22051):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L147) · [persp_rh_zo.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b66635156a996f5c).

- [`math\linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L22065)

  разлагает левые и правые значения перспективной проекции. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L22065):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:472](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L472) · [cam.h:482](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21b038fe0d96fc2a).

- [`math\linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22074)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22074):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L184) · [persp_lh_no.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0363e52d2304e3b).

- [`math\linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22083)

  разлагает левые и правые значения перспективной проекции с помощью левой системы координат и пространства отсечения [0, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22083):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L184) · [persp_lh_zo.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac975e19d643be21).

- [`math\linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22092)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22092):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L184) · [persp_rh_no.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e03e0470b719a41c).

- [`math\linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22101)

  разлагает левые и правые значения перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1]. x означает ось x (левая/правая ось)

  **Форма вызова [`glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22101):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L184) · [persp_rh_zo.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8cee3a675da2553a).

- [`math\linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L22163)

  разлагает верхние и нижние значения перспективной проекции. y означает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L22163):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:496](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L496) · [cam.h:506](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1ef96130d4e2fcc).

- [`math\linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22172)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22172):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L202) · [persp_lh_no.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60c5d5de8fc47027).

- [`math\linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22181)

  разлагает верхние и нижние значения перспективной проекции с использованием левой системы координат и пространства отсечения [0, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22181):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L202) · [persp_lh_zo.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ff90067dcf6651c).

- [`math\linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22190)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22190):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L202) · [persp_rh_no.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7fe8a88010a51267).

- [`math\linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22199)

  разлагает верхние и нижние значения перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1]. y обозначает ось y (верхняя/нижняя ось)

  **Форма вызова [`glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22199):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L202) · [persp_rh_zo.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93ac8ab3b3e9c4ab).

- [`math\linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L22114)

  разлагает ближние и дальние значения перспективной проекции. z означает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L22114):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:520](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L520) · [cam.h:530](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46883c1029828ded).

- [`math\linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22123)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22123):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L220) · [persp_lh_no.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89f13c0724186a0b).

- [`math\linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22132)

  разлагает ближние и дальние значения перспективной проекции с левой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22132):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L220) · [persp_lh_zo.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c90d43c56f83ff1c).

- [`math\linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22141)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [-1, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22141):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L220) · [persp_rh_no.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d97762d74148a1d0).

- [`math\linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22150)

  разлагает ближние и дальние значения перспективной проекции с правой системой координат и пространством отсечения [0, 1]. z обозначает ось z (ближняя/дальняя ось)

  **Форма вызова [`glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22150):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L220) · [persp_rh_zo.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7940d15213e6b6e9).

- [`math\linear\glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L21866)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно

  **Форма вызова [`glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L21866):**

  ```lm2
  math\linear\cglm\glms_persp_decompv(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:451](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L451) · [cam.h:460](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8a127b992de40d24).

- [`math\linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21874)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21874):**

  ```lm2
  math\linear\cglm\glms_persp_decompv_lh_no(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L169) · [persp_lh_no.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ea45725ff56c760).

- [`math\linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21882)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью левой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21882):**

  ```lm2
  math\linear\cglm\glms_persp_decompv_lh_zo(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L169) · [persp_lh_zo.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70be4f0804705ded).

- [`math\linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21890)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21890):**

  ```lm2
  math\linear\cglm\glms_persp_decompv_rh_no(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L169) · [persp_rh_no.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7a8bcec955d57ef).

- [`math\linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21898)

  разлагает усеченные значения перспективной проекции. это позволяет легко получить все значения одновременно с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21898):**

  ```lm2
  math\linear\cglm\glms_persp_decompv_rh_zo(input_proj input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L169) · [persp_rh_zo.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cba24e0e5cac85e4).

- [`math\linear\glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L11274)

  возвращает угол field зрения по оси Y (в радианах)

  **Форма вызова [`glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L11274):**

  ```lm2
  math\linear\cglm\glms_persp_fovy(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:584](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L584) · [cam.h:594](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce09f01c2a304b78).

- [`math\linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11281)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11281):**

  ```lm2
  math\linear\cglm\glms_persp_fovy_lh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L266) · [persp_lh_no.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa13952043a1eba5).

- [`math\linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11288)

  возвращает угол field зрения по оси Y (в радианах) с левой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11288):**

  ```lm2
  math\linear\cglm\glms_persp_fovy_lh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L266) · [persp_lh_zo.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bff0d434e00648db).

- [`math\linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11295)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [-1, 1].

  **Форма вызова [`glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11295):**

  ```lm2
  math\linear\cglm\glms_persp_fovy_rh_no(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L266) · [persp_rh_no.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42a6c5d4145d4d93).

- [`math\linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11302)

  возвращает угол field зрения по оси Y (в радианах) с правой системой координат и пространством отсечения [0, 1].

  **Форма вызова [`glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11302):**

  ```lm2
  math\linear\cglm\glms_persp_fovy_rh_zo(input_proj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L266) · [persp_rh_zo.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df9cf8d37d0458dd).

- [`math\linear\glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L22618)

  возвращает размеры ближней и дальней плоскостей перспективной проекции

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L22618):**

  ```lm2
  math\linear\cglm\glms_persp_sizes(input_proj input_fovy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:625](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L625) · [cam.h:634](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L634)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbf22ce736f6e7ae).

- [`math\linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22627)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22627):**

  ```lm2
  math\linear\cglm\glms_persp_sizes_lh_no(input_proj input_fovy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L295) · [persp_lh_no.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2029ce7f70570a3f).

- [`math\linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22636)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22636):**

  ```lm2
  math\linear\cglm\glms_persp_sizes_lh_zo(input_proj input_fovy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L295) · [persp_lh_zo.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4b25ab316003ca6).

- [`math\linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22645)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22645):**

  ```lm2
  math\linear\cglm\glms_persp_sizes_rh_no(input_proj input_fovy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L295) · [persp_rh_no.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07465e0bbf770bf6).

- [`math\linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22654)

  возвращает размеры ближней и дальней плоскостей перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** размеры в векторе, порядок размеров: [Wnear, Hnear, Wfar, Hfar]

  **Форма вызова [`glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22654):**

  ```lm2
  math\linear\cglm\glms_persp_sizes_rh_zo(input_proj input_fovy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L295) · [persp_rh_zo.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0822ada43e2b5efe).

<a id="family-perspective"></a>
### Перспективная проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `fovy`, `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `proj`, `deltaFar` | Готовая матрица проекции и изменение расстояния до дальней плоскости в `persp_move_far`. |

- [`math\linear\glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L22573)

  Расширить дальнее расстояние матрицы перспективной проекции

  **Форма вызова [`glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L22573):**

  ```lm2
  math\linear\cglm\glms_persp_move_far(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:273](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L273) · [cam.h:287](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_203c07f250f26c48).

- [`math\linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22581)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22581):**

  ```lm2
  math\linear\cglm\glms_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L86) · [persp_lh_no.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db84cbdd5bed751d).

- [`math\linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22589)

  расширить матрицу перспективной проекции на дальнее расстояние с помощью левой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22589):**

  ```lm2
  math\linear\cglm\glms_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L86) · [persp_lh_zo.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02969ceea6818f43).

- [`math\linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22597)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [-1, 1].

  **Форма вызова [`glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22597):**

  ```lm2
  math\linear\cglm\glms_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L86) · [persp_rh_no.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12273153bc636f10).

- [`math\linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22605)

  Расширьте дальнее расстояние матрицы перспективной проекции с помощью правой системы координат и пространства отсечения [0, 1].

  **Форма вызова [`glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22605):**

  ```lm2
  math\linear\cglm\glms_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L86) · [persp_rh_zo.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_48381b800c7fe813).

- [`math\linear\glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L15957)

  настроить матрицу перспективной проекции

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L15957):**

  ```lm2
  math\linear\cglm\glms_perspective(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L250) · [cam.h:261](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acbd7a9725a03166).

- [`math\linear\glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L15871)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L15871):**

  ```lm2
  math\linear\cglm\glms_perspective_default(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:299](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L299) · [cam.h:308](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d05ee83529e94526).

- [`math\linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15879)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15879):**

  ```lm2
  math\linear\cglm\glms_perspective_default_lh_no(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L109) · [persp_lh_no.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7f5852e54acf103e).

- [`math\linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15887)

  настройте матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15887):**

  ```lm2
  math\linear\cglm\glms_perspective_default_lh_zo(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L109) · [persp_lh_zo.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5049cbfd010e577f).

- [`math\linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15895)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15895):**

  ```lm2
  math\linear\cglm\glms_perspective_default_rh_no(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L109) · [persp_rh_no.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95a6a00950442119).

- [`math\linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15903)

  настроить матрицу перспективной проекции со значениями ближнего/дальнего угла по умолчанию и значениями угла с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15903):**

  ```lm2
  math\linear\cglm\glms_perspective_default_rh_zo(input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L109) · [persp_rh_zo.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bffdeff116f5122).

- [`math\linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15967)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15967):**

  ```lm2
  math\linear\cglm\glms_perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L67) · [persp_lh_no.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_78469157eda37f43).

- [`math\linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15977)

  настройте матрицу перспективной проекции с левой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15977):**

  ```lm2
  math\linear\cglm\glms_perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L67) · [persp_lh_zo.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_086850efdf03ce64).

- [`math\linear\glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L22529)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта при повторном использовании окна/окна просмотра.

  **Форма вызова [`glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L22529):**

  ```lm2
  math\linear\cglm\glms_perspective_resize(input_proj input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cam.h:320](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L320) · [cam.h:334](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b527f48e4bbd3e13).

- [`math\linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22537)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с левой системой координат и пространством клипа [-1, 1].

  **Форма вызова [`glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22537):**

  ```lm2
  math\linear\cglm\glms_perspective_resize_lh_no(input_proj input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_no.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L125) · [persp_lh_no.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b8e4d9f40346b44).

- [`math\linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22545)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с левой системой координат и пространством клипа [0, 1].

  **Форма вызова [`glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22545):**

  ```lm2
  math\linear\cglm\glms_perspective_resize_lh_zo(input_proj input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_lh_zo.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L125) · [persp_lh_zo.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2cd63af4eec70912).

- [`math\linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22553)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с правой системой координат и пространством клипа [-1, 1].

  **Форма вызова [`glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22553):**

  ```lm2
  math\linear\cglm\glms_perspective_resize_rh_no(input_proj input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L125) · [persp_rh_no.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_624605cf1ca8ece3).

- [`math\linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22561)

  изменить размер матрицы перспективы по соотношению сторон (ширина/высота). Это позволяет очень легко изменить размер матрицы проекта, когда окно/окно просмотра повторно используется с правой системой координат и пространством клипа [0, 1].

  **Форма вызова [`glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22561):**

  ```lm2
  math\linear\cglm\glms_perspective_resize_rh_zo(input_proj input_aspect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L125) · [persp_rh_zo.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f5feaf4d38b463d7).

- [`math\linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15987)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [-1, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15987):**

  ```lm2
  math\linear\cglm\glms_perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_no.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L67) · [persp_rh_no.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15864f3a137a5610).

- [`math\linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15997)

  настройте матрицу перспективной проекции с правой системой координат и пространством отсечения [0, 1].

  **Результат:** матрица результатов

  **Форма вызова [`glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15997):**

  ```lm2
  math\linear\cglm\glms_perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [persp_rh_zo.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L67) · [persp_rh_zo.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee93ccd9bba05e03).

<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math\linear\glms_project`](../../docs/core_catalog/bindings/math.lm2#L25087)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project`](../../docs/core_catalog/bindings/math.lm2#L25087):**

  ```lm2
  math\linear\cglm\glms_project(input_pos input_m input_vp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L98) · [project.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3dfb8257f9b47659).

- [`math\linear\glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L25096)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L25096):**

  ```lm2
  math\linear\cglm\glms_project_no(input_pos input_m input_vp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L59) · [project_no.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_30eb40f2a4ebc6b9).

- [`math\linear\glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L25022)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L25022):**

  ```lm2
  math\linear\cglm\glms_project_z(input_v input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L121) · [project.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2626947d4b191f63).

- [`math\linear\glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L25030)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L25030):**

  ```lm2
  math\linear\cglm\glms_project_z_no(input_v input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L80) · [project_no.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_372879c1aeb074a4).

- [`math\linear\glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L25038)

  сопоставить координату z object с координатами окна

  **Результат:** проекция координаты Z

  **Форма вызова [`glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L25038):**

  ```lm2
  math\linear\cglm\glms_project_z_zo(input_v input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L80) · [project_zo.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84bb75307d63dd1f).

- [`math\linear\glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L25105)

  сопоставить координаты object с координатами окна

  **Результат:** координаты проекции

  **Форма вызова [`glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L25105):**

  ```lm2
  math\linear\cglm\glms_project_zo(input_pos input_m input_vp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L59) · [project_zo.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf4d8199b0e1b06).

- [`math\linear\glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L25114)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L25114):**

  ```lm2
  math\linear\cglm\glms_unproject(input_pos input_m input_vp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L63) · [project.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_75a3893a2a88cc34).

- [`math\linear\glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L25054)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L25054):**

  ```lm2
  math\linear\cglm\glms_unprojecti(input_pos input_invMat input_vp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L29) · [project.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7da7e6789f42802c).

- [`math\linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L25063)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L25063):**

  ```lm2
  math\linear\cglm\glms_unprojecti_no(input_pos input_invMat input_vp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_no.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L24) · [project_no.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5aeea4e50bfff6f).

- [`math\linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L25072)

  отображает указанные координаты viewport в указанное пространство [1] матрица должна содержать матрицу проекции.

  **Результат:** неспроецированные координаты

  **Форма вызова [`glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L25072):**

  ```lm2
  math\linear\cglm\glms_unprojecti_zo(input_pos input_invMat input_vp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project_zo.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L24) · [project_zo.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ddca34654c2e717c).

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
