# Границы, пересечения и видимость

Границы, пересечения и видимость — библиотеки cglm и libfixmatrix.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Ограничивающие объёмы упрощают отбор объектов: AABB задаёт интервалы по осям, сфера — центр и радиус, frustum — область видимости камеры. Выберите проверку пересечения или полного включения в зависимости от задачи.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-bounds"></a>
## Границы, пересечения и видимость


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `n` | Массивы Q16.16 и число используемых элементов. |
| `a_stride`, `b_stride` | Шаг между элементами в единицах `fix16_t`. |
| `dest`, `tmp`, `size` | Для `fa16_unalias`: назначение, временный буфер и размер копируемого участка в байтах. |

- [`math.linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L32415)

  Вычисляет скалярное произведение двух векторов размера n. Если происходит переполнение, возвращается fix16_overflow.

  **Форма вызова [`fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L32415):**

  ```lm2
  math.linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
  ```

  **Реализация C — варианты исходников:** [fixarray.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-8) · [fixarray.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-40)

  Источник: [fixarray.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-8) · [LMX adapter: math.lm2:32400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32400) · [fixarray.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-10) · [LMX adapter: math.lm2:32400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32400)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_b300240bbb38e718).

  <a id="reading-method-capi_b300240bbb38e718"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L32430)

  Вычисляет норму вектора размера n.

  **Форма вызова [`fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L32430):**

  ```lm2
  math.linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
  ```

  <a id="worked-capi_c894517d45a4f507"></a>
  **Пример на LMX · `fa16_norm`**

  Соберём входные данные для `fa16_norm` в одном описании метода.

  ```lm2
  ReadFa16Norm:
      const: a :@math.linear\libfixmatrix\fix16_t
      uint_fast8_t: a_stride n
      return: math.linear\libfixmatrix\fix16_t
      run:
          return: math.linear\libfixmatrix\fa16_norm(a a_stride n)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет норму вектора

  </details>

  **Реализация C — варианты исходников:** [fixarray.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-121) · [fixarray.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-161)

  Источник: [fixarray.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-120) · [fixarray.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-14) · [LMX adapter: math.lm2:32420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32420)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_c894517d45a4f507).

  <a id="reading-method-capi_c894517d45a4f507"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L32395)

  argument function Unalias используют временное storage, если это необходимо (на самом деле это не связано с array, но является общим для fixquat/fixvector/fixmatrix)

  **Форма вызова [`fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L32395):**

  ```lm2
  math.linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
  ```

  **Реализация C:** [fixarray.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=ru#line-199)

  Источник: [fixarray.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-17) · [LMX adapter: math.lm2:32382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32382) · [fixarray.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=ru#line-19) · [LMX adapter: math.lm2:32382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32382)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_4640c8884ca5e34b).

  <a id="reading-method-capi_4640c8884ca5e34b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-boxes"></a>
### Ограничивающие прямоугольники

| Аргументы | Назначение и использование |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | AABB задаётся двумя углами: минимум и максимум; каждый содержит две либо три координаты. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Границы для пересечения и ограничения результирующего AABB. |
| `point`, `m` | Проверяемая точка либо матрица преобразования границ. |
| `dest` | Место для полученных двух углов; `glms_*` возвращает структуру значением. |

- [`math.linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24116)

  проверьте, пересекаются ли два AABB

  **Форма вызова [`glm_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24116):**

  ```lm2
  math.linear\cglm\aabb2d_aabb(input_aabb input_other)
  ```

  **Реализация в заголовке:** [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-216) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24109)

  Источник: [aabb2d.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-208) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24109) · [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-216) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ce50acf2815dffb).

  <a id="reading-method-capi_6ce50acf2815dffb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19336)

  вычисляет центральную точку AABB

  **Форма вызова [`glm_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19336):**

  ```lm2
  math.linear\cglm\aabb2d_center(input_aabb input_dest)
  ```

  **Реализация в заголовке:** [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-204) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19329)

  Источник: [aabb2d.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-196) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19329) · [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-204) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19329)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e64e049e0b8ec2ac).

  <a id="reading-method-capi_e64e049e0b8ec2ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19391)

  проверьте, пересекается ли AABB с окружностью

  **Форма вызова [`glm_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19391):**

  ```lm2
  math.linear\cglm\aabb2d_circle(input_aabb input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Представление круга в cglm: [center.x, center.y, radii]

  </details>

  **Реализация в заголовке:** [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-231) · [LMX adapter: math.lm2:19383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19383)

  Источник: [aabb2d.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-221) · [LMX adapter: math.lm2:19383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19383) · [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-231) · [LMX adapter: math.lm2:19383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19383)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_34995e756c6c080b).

  <a id="reading-method-capi_34995e756c6c080b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24123)

  проверьте, содержит ли AABB другой AABB

  **Форма вызова [`glm_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24123):**

  ```lm2
  math.linear\cglm\aabb2d_contains(input_aabb input_other)
  ```

  **Реализация в заголовке:** [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-265) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24109)

  Источник: [aabb2d.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-257) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24109) · [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-265) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f20727aa6b2a2f8).

  <a id="reading-method-capi_6f20727aa6b2a2f8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24099)

  скопировать все member [aabb] в [dest]

  **Форма вызова [`glm_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24099):**

  ```lm2
  math.linear\cglm\aabb2d_copy(input_aabb input_dest)
  ```

  **Реализация в заголовке:** [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-38) · [LMX adapter: math.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24093)

  Источник: [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-30) · [LMX adapter: math.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24093) · [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-38) · [LMX adapter: math.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24093)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0add44387619f4c9).

  <a id="reading-method-capi_0add44387619f4c9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24082)

  обрезает ограничивающий aabb другим.

  **Форма вызова [`glm_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24082):**

  ```lm2
  math.linear\cglm\aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это может быть полезно для получения баабба, который соответствует усеченному виду и ааббам, ограничивающим object. В этом случае вы обрезаете вид усеченного конуса aabb с помощью object aabb.

  </details>

  **Реализация в заголовке:** [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-108) · [LMX adapter: math.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24075)

  Источник: [aabb2d.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-95) · [LMX adapter: math.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24075) · [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-108) · [LMX adapter: math.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24075)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc7e439f92baee43).

  <a id="reading-method-capi_fc7e439f92baee43"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24063)

  обрезает ограничивающий aabb другим.

  **Форма вызова [`glm_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24063):**

  ```lm2
  math.linear\cglm\aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это может быть полезно для получения баабба, который соответствует усеченному виду и ааббам, ограничивающим object. В этом случае вы обрезаете вид усеченного конуса aabb с помощью object aabb.

  </details>

  **Реализация в заголовке:** [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-130) · [LMX adapter: math.lm2:24055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24055)

  Источник: [aabb2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-116) · [LMX adapter: math.lm2:24055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24055) · [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-130) · [LMX adapter: math.lm2:24055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24055)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cff46a17191757e3).

  <a id="reading-method-capi_cff46a17191757e3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24159)

  расстояние между мин и макс

  **Форма вызова [`glm_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24159):**

  ```lm2
  math.linear\cglm\aabb2d_diag(input_aabb)
  ```

  **Реализация в заголовке:** [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-169) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24153)

  Источник: [aabb2d.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-162) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24153) · [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-169) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d17d15fc291b7f13).

  <a id="reading-method-capi_d17d15fc291b7f13"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24193)

  сделать недействительными минимальное и максимальное значения AABB

  **Форма вызова [`glm_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24193):**

  ```lm2
  math.linear\cglm\aabb2d_invalidate(input_aabb)
  ```

  **Реализация в заголовке:** [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-145) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188)

  Источник: [aabb2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-138) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188) · [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-145) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1790d63a15ce56cd).

  <a id="reading-method-capi_1790d63a15ce56cd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24149)

  проверьте, действителен ли AABB или нет

  **Форма вызова [`glm_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24149):**

  ```lm2
  math.linear\cglm\aabb2d_isvalid(input_aabb)
  ```

  **Реализация в заголовке:** [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-157) · [LMX adapter: math.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24143)

  Источник: [aabb2d.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-150) · [LMX adapter: math.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24143) · [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-157) · [LMX adapter: math.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0059f91b7a1d57b8).

  <a id="reading-method-capi_0059f91b7a1d57b8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24044)

  объединяет два AABB, ограничивающие aabb, и создает новый

  **Форма вызова [`glm_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24044):**

  ```lm2
  math.linear\cglm\aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  два aabb должны находиться в одном пространстве. Если один из aabb находится в другом пространстве, вам следует рассмотреть возможность преобразования его пространства на glm_aabb_space.

  </details>

  **Реализация в заголовке:** [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-87) · [LMX adapter: math.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24037)

  Источник: [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-75) · [LMX adapter: math.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24037) · [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-87) · [LMX adapter: math.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_366cbd151b20ae34).

  <a id="reading-method-capi_366cbd151b20ae34"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19367)

  проверьте, находится ли точка внутри AABB

  **Форма вызова [`glm_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19367):**

  ```lm2
  math.linear\cglm\aabb2d_point(input_aabb input_point)
  ```

  **Реализация в заголовке:** [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-252) · [LMX adapter: math.lm2:19359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19359)

  Источник: [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-244) · [LMX adapter: math.lm2:19359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19359) · [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-252) · [LMX adapter: math.lm2:19359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19359)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c41524256d026b3c).

  <a id="reading-method-capi_c41524256d026b3c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24165)

  радиус сферы, окружающей AABB

  **Форма вызова [`glm_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24165):**

  ```lm2
  math.linear\cglm\aabb2d_radius(input_aabb)
  ```

  **Реализация в заголовке:** [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-192) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24153)

  Источник: [aabb2d.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-185) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24153) · [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-192) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70c7cdf81efebe28).

  <a id="reading-method-capi_70c7cdf81efebe28"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19343)

  размер аабба

  **Форма вызова [`glm_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19343):**

  ```lm2
  math.linear\cglm\aabb2d_sizev(input_aabb input_dest)
  ```

  **Реализация в заголовке:** [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-181) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19329)

  Источник: [aabb2d.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-173) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19329) · [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-181) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19329)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fbb723693997f13).

  <a id="reading-method-capi_4fbb723693997f13"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19317)

  применить преобразование к границе по оси aabb

  **Форма вызова [`glm_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19317):**

  ```lm2
  math.linear\cglm\aabb2d_transform(input_aabb input_m input_dest)
  ```

  **Реализация в заголовке:** [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-52) · [LMX adapter: math.lm2:19308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19308)

  Источник: [aabb2d.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-43) · [LMX adapter: math.lm2:19308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19308) · [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-52) · [LMX adapter: math.lm2:19308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19308)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5dc151aaf118ea24).

  <a id="reading-method-capi_5dc151aaf118ea24"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24199)

  сделать [aabb] нулевым

  **Форма вызова [`glm_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24199):**

  ```lm2
  math.linear\cglm\aabb2d_zero(input_aabb)
  ```

  **Реализация в заголовке:** [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-25) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188)

  Источник: [aabb2d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-18) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188) · [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=ru#line-25) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04a567549c3a0f39).

  <a id="reading-method-capi_04a567549c3a0f39"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L25317)

  проверьте, пересекаются ли два AABB

  **Форма вызова [`glm_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L25317):**

  ```lm2
  math.linear\cglm\aabb_aabb(input_box input_other)
  ```

  **Реализация в заголовке:** [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-219) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25310)

  Источник: [box.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-211) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25310) · [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-219) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25310)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_164da08c98386c28).

  <a id="reading-method-capi_164da08c98386c28"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20302)

  вычисляет центральную точку AABB

  **Форма вызова [`glm_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20302):**

  ```lm2
  math.linear\cglm\aabb_center(input_box input_dest)
  ```

  **Реализация в заголовке:** [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-207) · [LMX adapter: math.lm2:20295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20295)

  Источник: [box.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-199) · [LMX adapter: math.lm2:20295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20295) · [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-207) · [LMX adapter: math.lm2:20295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20295)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5e656cb24232502).

  <a id="reading-method-capi_c5e656cb24232502"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L25324)

  проверьте, содержит ли AABB другой AABB

  **Форма вызова [`glm_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L25324):**

  ```lm2
  math.linear\cglm\aabb_contains(input_box input_other)
  ```

  **Реализация в заголовке:** [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-275) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25310)

  Источник: [box.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-267) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25310) · [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-275) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25310)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cc7b4afeb969b474).

  <a id="reading-method-capi_cc7b4afeb969b474"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25299)

  обрезает ограничивающую рамку другой.

  **Форма вызова [`glm_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25299):**

  ```lm2
  math.linear\cglm\aabb_crop(input_box input_cropBox input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это может быть полезно для получения bbox, который соответствует усеченному виду и ограничивающим рамкам object. В этом случае вы обрезаете поле усеченного изображения с полем object.

  </details>

  **Реализация в заголовке:** [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-88) · [LMX adapter: math.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25292)

  Источник: [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-75) · [LMX adapter: math.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25292) · [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-88) · [LMX adapter: math.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25292)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d993c328a052268e).

  <a id="reading-method-capi_d993c328a052268e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25280)

  обрезает ограничивающую рамку другой.

  **Форма вызова [`glm_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25280):**

  ```lm2
  math.linear\cglm\aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это может быть полезно для получения bbox, который соответствует усеченному виду и ограничивающим рамкам object. В этом случае вы обрезаете поле усеченного изображения с полем object.

  </details>

  **Реализация в заголовке:** [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-112) · [LMX adapter: math.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25272)

  Источник: [box.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-98) · [LMX adapter: math.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25272) · [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-112) · [LMX adapter: math.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce29ef2b6e5b059c).

  <a id="reading-method-capi_ce29ef2b6e5b059c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25394)

  сделать недействительными минимальное и максимальное значения AABB

  **Форма вызова [`glm_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25394):**

  ```lm2
  math.linear\cglm\aabb_invalidate(input_box)
  ```

  **Реализация в заголовке:** [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-160) · [LMX adapter: math.lm2:25389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25389)

  Источник: [box.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-153) · [LMX adapter: math.lm2:25389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25389) · [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-160) · [LMX adapter: math.lm2:25389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25389)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d05e7563fd47c378).

  <a id="reading-method-capi_d05e7563fd47c378"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25350)

  проверьте, действителен ли AABB или нет

  **Форма вызова [`glm_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25350):**

  ```lm2
  math.linear\cglm\aabb_isvalid(input_box)
  ```

  **Реализация в заголовке:** [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-172) · [LMX adapter: math.lm2:25344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25344)

  Источник: [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-165) · [LMX adapter: math.lm2:25344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25344) · [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-172) · [LMX adapter: math.lm2:25344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25344)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b6ab7c5a02440f9).

  <a id="reading-method-capi_6b6ab7c5a02440f9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25261)

  объединяет две ограничивающие рамки AABB и создает новую

  **Форма вызова [`glm_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25261):**

  ```lm2
  math.linear\cglm\aabb_merge(input_box1 input_box2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  два ящика должны находиться в одном пространстве. Если один из ящиков находится в другом пространстве, вам следует рассмотреть возможность преобразования его пространства на glm_box_space.

  </details>

  **Реализация в заголовке:** [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-65) · [LMX adapter: math.lm2:25254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25254)

  Источник: [box.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-53) · [LMX adapter: math.lm2:25254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25254) · [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-65) · [LMX adapter: math.lm2:25254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25254)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cda4552b32831709).

  <a id="reading-method-capi_cda4552b32831709"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20320)

  проверьте, находится ли точка внутри AABB

  **Форма вызова [`glm_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20320):**

  ```lm2
  math.linear\cglm\aabb_point(input_box input_point)
  ```

  **Реализация в заголовке:** [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-261) · [LMX adapter: math.lm2:20312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20312)

  Источник: [box.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-253) · [LMX adapter: math.lm2:20312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20312) · [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-261) · [LMX adapter: math.lm2:20312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20312)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f755a9cae58c27c).

  <a id="reading-method-capi_6f755a9cae58c27c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L20031)

  **Форма вызова [`glm_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L20031):**

  ```lm2
  math.linear\cglm\aabb_print(input_bbox input_tag input_ostream)
  ```

  **Реализация в заголовке:** [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-390) · [LMX adapter: math.lm2:20023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20023)

  Источник: [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-390) · [LMX adapter: math.lm2:20023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20023) · [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-390) · [LMX adapter: math.lm2:20023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20023)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c724aec6bd95f2d7).

  <a id="reading-method-capi_c724aec6bd95f2d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L25360)

  радиус сферы, окружающей AABB

  **Форма вызова [`glm_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L25360):**

  ```lm2
  math.linear\cglm\aabb_radius(input_box)
  ```

  **Реализация в заголовке:** [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-195) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25354)

  Источник: [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-188) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25354) · [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-195) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25354)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f72151c2cab619a4).

  <a id="reading-method-capi_f72151c2cab619a4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L25366)

  расстояние между мин и макс

  **Форма вызова [`glm_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L25366):**

  ```lm2
  math.linear\cglm\aabb_size(input_box)
  ```

  <a id="worked-capi_2991a9ea85b46c5e"></a>
  **Пример на LMX · `glm_aabb_size`**

  Коробка box имеет размеры 3 × 4 × 12. Найдём радиус сферы с центром в середине коробки, проходящей через её вершины.

  ```lm2
  float:
      diagonal := math.linear\cglm\aabb_size(box), radius := diagonal / 2.0
  ```

  Диагональ равна 13, радиус равен 6,5.

  **Реализация в заголовке:** [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-184) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25354)

  Источник: [box.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-177) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25354) · [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-184) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25354)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2991a9ea85b46c5e).

  <a id="reading-method-capi_2991a9ea85b46c5e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20368)

  проверьте, пересекается ли AABB со сферой

  **Форма вызова [`glm_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20368):**

  ```lm2
  math.linear\cglm\aabb_sphere(input_box input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://github.com/erich666/GraphicsGems/blob/master/gems/BoxSphere.c Solid Box — тест твердой сферы.

  Представление сферы в cglm: [center.x, center.y, center.z, radii]

  </details>

  **Реализация в заголовке:** [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-238) · [LMX adapter: math.lm2:20360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20360)

  Источник: [box.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-225) · [LMX adapter: math.lm2:20360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20360) · [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-238) · [LMX adapter: math.lm2:20360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_497a394f59373836).

  <a id="reading-method-capi_497a394f59373836"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20283)

  применить преобразование к ограничивающей рамке, выровненной по оси

  **Форма вызова [`glm_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20283):**

  ```lm2
  math.linear\cglm\aabb_transform(input_box input_m input_dest)
  ```

  **Реализация в заголовке:** [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-25) · [LMX adapter: math.lm2:20274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20274)

  Источник: [box.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-16) · [LMX adapter: math.lm2:20274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20274) · [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=ru#line-25) · [LMX adapter: math.lm2:20274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_221f0e7d2821e3ea).

  <a id="reading-method-capi_221f0e7d2821e3ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24133)

  **Форма вызова [`glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24133):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_aabb(input_aabb input_other)
  ```

  **Реализация C:** [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-88)

  Источник: [aabb2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-72) · [LMX adapter: math.lm2:24127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24127) · [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_69a995d926fbb135).

  <a id="reading-method-capi_69a995d926fbb135"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19349)

  **Форма вызова [`glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19349):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_center(input_aabb input_dest)
  ```

  **Реализация C:** [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-82)

  Источник: [aabb2d.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-68) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19329) · [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d22106a823580d46).

  <a id="reading-method-capi_d22106a823580d46"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19402)

  **Форма вызова [`glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19402):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_circle(input_aabb input_s)
  ```

  **Реализация C:** [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-106)

  Источник: [aabb2d.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-84) · [LMX adapter: math.lm2:19395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19395) · [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1fced1a645b8278).

  <a id="reading-method-capi_e1fced1a645b8278"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24139)

  **Форма вызова [`glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24139):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_contains(input_aabb input_other)
  ```

  **Реализация C:** [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-100)

  Источник: [aabb2d.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-80) · [LMX adapter: math.lm2:24127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24127) · [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_71c1c5a79016cd4b).

  <a id="reading-method-capi_71c1c5a79016cd4b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24105)

  **Форма вызова [`glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24105):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_copy(input_aabb input_dest)
  ```

  **Реализация C:** [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-19)

  Источник: [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-25) · [LMX adapter: math.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24093) · [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3092f31a0c6382f7).

  <a id="reading-method-capi_3092f31a0c6382f7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24089)

  **Форма вызова [`glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24089):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  **Реализация C:** [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-37)

  Источник: [aabb2d.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-37) · [LMX adapter: math.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24075) · [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ab4772e9b5274e8).

  <a id="reading-method-capi_0ab4772e9b5274e8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24071)

  **Форма вызова [`glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24071):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  **Реализация C:** [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-43)

  Источник: [aabb2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-41) · [LMX adapter: math.lm2:24055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24055) · [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7929d382702227cd).

  <a id="reading-method-capi_7929d382702227cd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24170)

  **Форма вызова [`glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24170):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_diag(input_aabb)
  ```

  **Реализация C:** [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-64)

  Источник: [aabb2d.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-56) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24153) · [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8910433192d20747).

  <a id="reading-method-capi_8910433192d20747"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24204)

  **Форма вызова [`glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24204):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_invalidate(input_aabb)
  ```

  **Реализация C:** [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-52)

  Источник: [aabb2d.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-48) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188) · [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c88db1c999ba7b2a).

  <a id="reading-method-capi_c88db1c999ba7b2a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24184)

  **Форма вызова [`glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24184):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_isvalid(input_aabb)
  ```

  **Реализация C:** [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-58)

  Источник: [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-52) · [LMX adapter: math.lm2:24179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24179) · [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3037a517dbcfddb1).

  <a id="reading-method-capi_3037a517dbcfddb1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24051)

  **Форма вызова [`glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24051):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  **Реализация C:** [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-31)

  Источник: [aabb2d.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-33) · [LMX adapter: math.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24037) · [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efd88be539aafa85).

  <a id="reading-method-capi_efd88be539aafa85"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19378)

  **Форма вызова [`glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19378):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_point(input_aabb input_point)
  ```

  **Реализация C:** [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-94)

  Источник: [aabb2d.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-76) · [LMX adapter: math.lm2:19371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19371) · [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-94)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8cef601fd8cb849).

  <a id="reading-method-capi_e8cef601fd8cb849"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24175)

  **Форма вызова [`glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24175):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_radius(input_aabb)
  ```

  **Реализация C:** [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-76)

  Источник: [aabb2d.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-64) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24153) · [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f32ee43e2dde2b08).

  <a id="reading-method-capi_f32ee43e2dde2b08"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19355)

  **Форма вызова [`glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19355):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_sizev(input_aabb input_dest)
  ```

  **Реализация C:** [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-70)

  Источник: [aabb2d.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-60) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19329) · [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d7a566c2adcad47).

  <a id="reading-method-capi_9d7a566c2adcad47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19324)

  **Форма вызова [`glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19324):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_transform(input_aabb input_m input_dest)
  ```

  **Реализация C:** [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-25)

  Источник: [aabb2d.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-29) · [LMX adapter: math.lm2:19308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19308) · [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_701a98564c199162).

  <a id="reading-method-capi_701a98564c199162"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24210)

  устарел! используйте _diag

  **Форма вызова [`glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24210):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_zero(input_aabb)
  ```

  **Реализация C:** [aabb2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=ru#line-13)

  Источник: [aabb2d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-16) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188) · [aabb2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=ru#line-21) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24188)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8752de98eceda354).

  <a id="reading-method-capi_8752de98eceda354"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L25334)

  **Форма вызова [`glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L25334):**

  ```lm2
  math.linear\cglm\glmc_aabb_aabb(input_box input_other)
  ```

  **Реализация C:** [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-76)

  Источник: [box.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-61) · [LMX adapter: math.lm2:25328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25328) · [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_701275b47c4f527e).

  <a id="reading-method-capi_701275b47c4f527e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20308)

  **Форма вызова [`glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20308):**

  ```lm2
  math.linear\cglm\glmc_aabb_center(input_box input_dest)
  ```

  **Реализация C:** [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-70)

  Источник: [box.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-57) · [LMX adapter: math.lm2:20295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20295) · [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_afd745a2f1ba8ca3).

  <a id="reading-method-capi_afd745a2f1ba8ca3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L25340)

  **Форма вызова [`glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L25340):**

  ```lm2
  math.linear\cglm\glmc_aabb_contains(input_box input_other)
  ```

  **Реализация C:** [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-88)

  Источник: [box.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-69) · [LMX adapter: math.lm2:25328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25328) · [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3739c87a6bf21f0).

  <a id="reading-method-capi_b3739c87a6bf21f0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25306)

  **Форма вызова [`glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25306):**

  ```lm2
  math.linear\cglm\glmc_aabb_crop(input_box input_cropBox input_dest)
  ```

  **Реализация C:** [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-25)

  Источник: [box.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-26) · [LMX adapter: math.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25292) · [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1bb2dd3cc444f10f).

  <a id="reading-method-capi_1bb2dd3cc444f10f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25288)

  **Форма вызова [`glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25288):**

  ```lm2
  math.linear\cglm\glmc_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  **Реализация C:** [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-31)

  Источник: [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-30) · [LMX adapter: math.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25272) · [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d1232b70b8d96aa).

  <a id="reading-method-capi_6d1232b70b8d96aa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25399)

  **Форма вызова [`glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25399):**

  ```lm2
  math.linear\cglm\glmc_aabb_invalidate(input_box)
  ```

  **Реализация C:** [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-46)

  Источник: [box.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-41) · [LMX adapter: math.lm2:25389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25389) · [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_48a6d45004febaf5).

  <a id="reading-method-capi_48a6d45004febaf5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25385)

  **Форма вызова [`glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25385):**

  ```lm2
  math.linear\cglm\glmc_aabb_isvalid(input_box)
  ```

  **Реализация C:** [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-52)

  Источник: [box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-45) · [LMX adapter: math.lm2:25380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25380) · [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1e6e2f1b49b2ec0f).

  <a id="reading-method-capi_1e6e2f1b49b2ec0f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25268)

  **Форма вызова [`glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25268):**

  ```lm2
  math.linear\cglm\glmc_aabb_merge(input_box1 input_box2 input_dest)
  ```

  **Реализация C:** [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-19)

  Источник: [box.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-22) · [LMX adapter: math.lm2:25254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25254) · [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8bab67cf938fd728).

  <a id="reading-method-capi_8bab67cf938fd728"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20331)

  **Форма вызова [`glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20331):**

  ```lm2
  math.linear\cglm\glmc_aabb_point(input_box input_point)
  ```

  **Реализация C:** [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-82)

  Источник: [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-65) · [LMX adapter: math.lm2:20324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20324) · [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23a3dc4c534e98f5).

  <a id="reading-method-capi_23a3dc4c534e98f5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L25371)

  **Форма вызова [`glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L25371):**

  ```lm2
  math.linear\cglm\glmc_aabb_radius(input_box)
  ```

  **Реализация C:** [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-64)

  Источник: [box.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-53) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25354) · [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a45d861b958b5e5).

  <a id="reading-method-capi_2a45d861b958b5e5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L25376)

  **Форма вызова [`glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L25376):**

  ```lm2
  math.linear\cglm\glmc_aabb_size(input_box)
  ```

  **Реализация C:** [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-58)

  Источник: [box.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-49) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25354) · [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e4a6a4288f13c1b).

  <a id="reading-method-capi_2e4a6a4288f13c1b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20379)

  **Форма вызова [`glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20379):**

  ```lm2
  math.linear\cglm\glmc_aabb_sphere(input_box input_s)
  ```

  **Реализация C:** [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-94)

  Источник: [box.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-73) · [LMX adapter: math.lm2:20372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20372) · [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-94)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa45c4ecfd0e6fb9).

  <a id="reading-method-capi_fa45c4ecfd0e6fb9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20290)

  **Форма вызова [`glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20290):**

  ```lm2
  math.linear\cglm\glmc_aabb_transform(input_box input_m input_dest)
  ```

  **Реализация C:** [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-13)

  Источник: [box.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=ru#line-18) · [LMX adapter: math.lm2:20274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20274) · [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5dbc9cccb13019cc).

  <a id="reading-method-capi_5dbc9cccb13019cc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L24010)

  применить преобразование к ограничивающей рамке, выровненной по оси

  **Форма вызова [`glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L24010):**

  ```lm2
  math.linear\cglm\glms_aabb2d_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (14)</summary>

  - [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-30) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-51) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-75) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-100) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-115) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-127) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-140) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-155) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-170) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-182) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-194) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-214) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-229) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-244) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)

  </details>

  Источник: [aabb2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-21) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003) · [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=ru#line-30) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee2178e4b03b390c).

  <a id="reading-method-capi_ee2178e4b03b390c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L24018)

  применить преобразование к ограничивающей рамке, выровненной по оси

  **Форма вызова [`glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L24018):**

  ```lm2
  math.linear\cglm\glms_aabb_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (14)</summary>

  - [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-30) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-51) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-75) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-100) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-124) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-140) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-152) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-165) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-176) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-188) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-200) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-220) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-235) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)
  - [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-250) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)

  </details>

  Источник: [box.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-21) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003) · [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-30) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24003)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c91e74e3cadc005f).

  <a id="reading-method-capi_c91e74e3cadc005f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L27111)

  **Форма вызова [`glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L27111):**

  ```lm2
  math.linear\cglm\glms_aabb_aabb(input_box input_other)
  ```

  **Реализация в заголовке:** [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-200) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27105)

  Источник: [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-200) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27105) · [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-195) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d99fe93337d30443).

  <a id="reading-method-capi_d99fe93337d30443"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L27196)

  **Форма вызова [`glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L27196):**

  ```lm2
  math.linear\cglm\glms_aabb_center(input_box)
  ```

  **Реализация в заголовке:** [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-188) · [LMX adapter: math.lm2:27190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27190)

  Источник: [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-188) · [LMX adapter: math.lm2:27190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27190) · [box.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-183) · [LMX adapter: math.lm2:27190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27190)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9b3819837b5ed58c).

  <a id="reading-method-capi_9b3819837b5ed58c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L27118)

  **Форма вызова [`glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L27118):**

  ```lm2
  math.linear\cglm\glms_aabb_contains(input_box input_other)
  ```

  **Реализация в заголовке:** [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-250) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27105)

  Источник: [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-250) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27105) · [box.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-245) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6989d7677ab5cab0).

  <a id="reading-method-capi_6989d7677ab5cab0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L27101)

  **Форма вызова [`glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L27101):**

  ```lm2
  math.linear\cglm\glms_aabb_crop(input_box input_cropBox input_dest)
  ```

  **Реализация в заголовке:** [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-75) · [LMX adapter: math.lm2:27094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27094)

  Источник: [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-75) · [LMX adapter: math.lm2:27094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27094) · [box.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-69) · [LMX adapter: math.lm2:27094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27094)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02c4c4575e82c4b4).

  <a id="reading-method-capi_02c4c4575e82c4b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L27090)

  **Форма вызова [`glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L27090):**

  ```lm2
  math.linear\cglm\glms_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  **Реализация в заголовке:** [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-100) · [LMX adapter: math.lm2:27082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27082)

  Источник: [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-100) · [LMX adapter: math.lm2:27082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27082) · [box.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-93) · [LMX adapter: math.lm2:27082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27082)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c97a3fe6c00265b4).

  <a id="reading-method-capi_c97a3fe6c00265b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L27205)

  **Форма вызова [`glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L27205):**

  ```lm2
  math.linear\cglm\glms_aabb_invalidate(input_box)
  ```

  **Реализация в заголовке:** [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-140) · [LMX adapter: math.lm2:27200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27200)

  Источник: [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-140) · [LMX adapter: math.lm2:27200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27200) · [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-136) · [LMX adapter: math.lm2:27200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e198c112459b7baf).

  <a id="reading-method-capi_e198c112459b7baf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27127)

  **Форма вызова [`glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27127):**

  ```lm2
  math.linear\cglm\glms_aabb_isvalid(input_box)
  ```

  **Реализация в заголовке:** [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-152) · [LMX adapter: math.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27122)

  Источник: [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-152) · [LMX adapter: math.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27122) · [box.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-148) · [LMX adapter: math.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a5c334c8dd33eed).

  <a id="reading-method-capi_2a5c334c8dd33eed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L27078)

  **Форма вызова [`glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L27078):**

  ```lm2
  math.linear\cglm\glms_aabb_merge(input_box1 input_box2 input_dest)
  ```

  **Реализация в заголовке:** [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-51) · [LMX adapter: math.lm2:27072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27072)

  Источник: [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-51) · [LMX adapter: math.lm2:27072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27072) · [box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-45) · [LMX adapter: math.lm2:27072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27072)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad2bcb2ff621b0bf).

  <a id="reading-method-capi_ad2bcb2ff621b0bf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21961)

  **Форма вызова [`glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21961):**

  ```lm2
  math.linear\cglm\glms_aabb_point(input_box input_point)
  ```

  **Реализация в заголовке:** [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-235) · [LMX adapter: math.lm2:21954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21954)

  Источник: [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-235) · [LMX adapter: math.lm2:21954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21954) · [box.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-230) · [LMX adapter: math.lm2:21954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21954)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b830bd1a1a9433d9).

  <a id="reading-method-capi_b830bd1a1a9433d9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L21839)

  **Форма вызова [`glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L21839):**

  ```lm2
  math.linear\cglm\glms_aabb_print(input_bbox input_tag input_ostream)
  ```

  **Реализация в заголовке:** [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-98) · [LMX adapter: math.lm2:21831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21831)

  Источник: [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-98) · [LMX adapter: math.lm2:21831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21831) · [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-98) · [LMX adapter: math.lm2:21831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21831)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9ee63e0e35bd067f).

  <a id="reading-method-capi_9ee63e0e35bd067f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L27137)

  **Форма вызова [`glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L27137):**

  ```lm2
  math.linear\cglm\glms_aabb_radius(input_box)
  ```

  **Реализация в заголовке:** [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-176) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27131)

  Источник: [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-176) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27131) · [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-172) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83c7a23529a12a5c).

  <a id="reading-method-capi_83c7a23529a12a5c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L27143)

  **Форма вызова [`glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L27143):**

  ```lm2
  math.linear\cglm\glms_aabb_size(input_box)
  ```

  **Реализация в заголовке:** [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-165) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27131)

  Источник: [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-165) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27131) · [box.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-161) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_68fc20b29964a443).

  <a id="reading-method-capi_68fc20b29964a443"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21973)

  **Форма вызова [`glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21973):**

  ```lm2
  math.linear\cglm\glms_aabb_sphere(input_box input_s)
  ```

  **Реализация в заголовке:** [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-220) · [LMX adapter: math.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21966)

  Источник: [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-220) · [LMX adapter: math.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21966) · [box.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-215) · [LMX adapter: math.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21966)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_702b0b463b24f238).

  <a id="reading-method-capi_702b0b463b24f238"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21949)

  **Форма вызова [`glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21949):**

  ```lm2
  math.linear\cglm\glms_aabb_transform(input_box input_m input_dest)
  ```

  **Реализация в заголовке:** [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-30) · [LMX adapter: math.lm2:21938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21938)

  Источник: [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-30) · [LMX adapter: math.lm2:21938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21938) · [box.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=ru#line-24) · [LMX adapter: math.lm2:21938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21938)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e5731df520eee5b).

  <a id="reading-method-capi_2e5731df520eee5b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-ray"></a>
### Лучи и пересечения

| Аргументы | Назначение и использование |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Начало и направление луча — векторы из трёх координат. |
| `v0`, `v1`, `v2` | Три вершины треугольника. |
| `t`, `point` | `ray_at` вычисляет `point = orig + t × dir`; `t` — параметр вдоль луча. |
| `d` | Выходной параметр пересечения луча с треугольником. При единичном направлении он равен расстоянию. |

- [`math.linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L21159)

  укажите точку с помощью t на 𝐏(𝑡)=𝐀+𝑡𝐛

  **Форма вызова [`glm_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21159):**

  ```lm2
  math.linear\cglm\ray_at(input_orig input_dir input_t input_point)
  ```

  **Реализация в заголовке:** [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-168) · [LMX adapter: math.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21141)

  Источник: [ray.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-158) · [LMX adapter: math.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21141) · [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-168) · [LMX adapter: math.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21141)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a438c598ed24fcb).

  <a id="reading-method-capi_3a438c598ed24fcb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L21518)

  Алгоритм пересечения луч-треугольника Мёллера – Трамбора

  **Результат:** есть ли пересечение

  **Форма вызова [`glm_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L21518):**

  ```lm2
  math.linear\cglm\ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Реализация в заголовке:** [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-42) · [LMX adapter: math.lm2:21505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21505)

  Источник: [ray.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-29) · [LMX adapter: math.lm2:21505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21505) · [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-42) · [LMX adapter: math.lm2:21505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21505)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d61be7030c99e806).

  <a id="reading-method-capi_d61be7030c99e806"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21150)

  **Форма вызова [`glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21150):**

  ```lm2
  math.linear\cglm\glmc_ray_at(input_orig input_dir input_t input_point)
  ```

  **Реализация C:** [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=ru#line-27)

  Источник: [ray.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=ru#line-35) · [LMX adapter: math.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21141) · [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=ru#line-27)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9d1be2722ee1fbd).

  <a id="reading-method-capi_a9d1be2722ee1fbd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L21533)

  **Форма вызова [`glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L21533):**

  ```lm2
  math.linear\cglm\glmc_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Реализация C:** [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=ru#line-6)

  Источник: [ray.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=ru#line-18) · [LMX adapter: math.lm2:21522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21522) · [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=ru#line-6)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa6b57a94c99d110).

  <a id="reading-method-capi_aa6b57a94c99d110"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L24032)

  Алгоритм пересечения луч-треугольника Мёллера – Трамбора

  **Результат:** есть ли пересечение

  **Форма вызова [`glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L24032):**

  ```lm2
  math.linear\cglm\glms_ray_(input_arg1)
  ```

  <a id="worked-capi_a7e6b3d48f352a9b"></a>
  **Пример на LMX · `glms_ray_`**

  Сохраним ответ `glms_ray_` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glms_ray_(inputTriangle1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке — варианты исходников:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-31) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24023) · [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-62) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24023) · [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-80) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24023)

  Источник: [ray.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-18) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24023) · [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-31) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24023)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7e6b3d48f352a9b).

  <a id="reading-method-capi_a7e6b3d48f352a9b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22388)

  **Форма вызова [`glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22388):**

  ```lm2
  math.linear\cglm\glms_ray_at(input_orig input_dir input_t)
  ```

  **Реализация в заголовке:** [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-80) · [LMX adapter: math.lm2:22380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22380)

  Источник: [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-80) · [LMX adapter: math.lm2:22380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22380) · [ray.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-74) · [LMX adapter: math.lm2:22380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22380)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e360991de0403c9d).

  <a id="reading-method-capi_e360991de0403c9d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22429)

  **Форма вызова [`glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22429):**

  ```lm2
  math.linear\cglm\glms_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Реализация в заголовке:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-31) · [LMX adapter: math.lm2:22412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22412)

  Источник: [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-31) · [LMX adapter: math.lm2:22412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22412) · [ray.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-26) · [LMX adapter: math.lm2:22412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22412)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ea4c7d7c0482a54).

  <a id="reading-method-capi_0ea4c7d7c0482a54"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-spheres"></a>
### Сферы и окружности

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `s1`, `s2` | Сфера записывается как `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Начало луча, единичное направление либо проверяемая точка — векторы из трёх координат. |
| `t1`, `t2` | Выходные параметры ближнего и дальнего пересечения луча со сферой. |
| `m`, `dest` | Матрица преобразования и назначение для результирующей сферы. |

- [`math.linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L21573)

  пересечение лучевой сферы

  **Результат:** есть ли пересечение

  **Форма вызова [`glm_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L21573):**

  ```lm2
  math.linear\cglm\ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает false, если пересечения нет, если true:

  - t1 > 0, t2 > 0: луч пересекает сферу в точках t1 и t2 перед началом координат.
  - t1 < 0, t2 > 0: луч начинается внутри сферы, выходит в момент t2
  - t1 < 0, t2 < 0: перед лучом нет пересечения (возвращается false)
  - вызывающая сторона может проверить, попадают ли точки пересечения (t1 и t2) в определенный диапазон (например, tmin < t1, t2 < tmax), чтобы определить, находятся ли пересечения внутри желаемого сегмента луча.

  </details>

  **Реализация в заголовке:** [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-104) · [LMX adapter: math.lm2:21560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21560)

  Источник: [ray.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-82) · [LMX adapter: math.lm2:21560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21560) · [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=ru#line-104) · [LMX adapter: math.lm2:21560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ef4c41f693a242ad).

  <a id="reading-method-capi_ef4c41f693a242ad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L27642)

  объединяет две сферы и создает новую

  **Форма вызова [`glm_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L27642):**

  ```lm2
  math.linear\cglm\sphere_merge(input_s1 input_s2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  две сферы должны находиться в одном и том же пространстве, например, если одна в мировом пространстве, то другая тоже должна находиться в мировом пространстве, а не в локальном пространстве.

  </details>

  **Реализация в заголовке:** [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-60) · [LMX adapter: math.lm2:27628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27628)

  Источник: [sphere.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-48) · [LMX adapter: math.lm2:27628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27628) · [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-60) · [LMX adapter: math.lm2:27628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27628)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7fadeea9b2968fd6).

  <a id="reading-method-capi_7fadeea9b2968fd6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L22871)

  проверить, пересекается ли сфера с точкой

  **Форма вызова [`glm_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L22871):**

  ```lm2
  math.linear\cglm\sphere_point(input_s input_point)
  ```

  **Реализация в заголовке:** [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-93) · [LMX adapter: math.lm2:22863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22863)

  Источник: [sphere.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-85) · [LMX adapter: math.lm2:22863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22863) · [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-93) · [LMX adapter: math.lm2:22863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22863)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ce141ff67e4c26b).

  <a id="reading-method-capi_8ce141ff67e4c26b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L27679)

  помощник для получения радиуса сферы

  **Результат:** возвращает радиусы

  **Форма вызова [`glm_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L27679):**

  ```lm2
  math.linear\cglm\sphere_radii(input_s)
  ```

  **Реализация в заголовке:** [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-30) · [LMX adapter: math.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27667)

  Источник: [sphere.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-21) · [LMX adapter: math.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27667) · [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-30) · [LMX adapter: math.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27667)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7c20d9e0798da726).

  <a id="reading-method-capi_7c20d9e0798da726"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L27653)

  проверить, пересекаются ли две сферы

  **Форма вызова [`glm_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L27653):**

  ```lm2
  math.linear\cglm\sphere_sphere(input_s1 input_s2)
  ```

  **Реализация в заголовке:** [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-81) · [LMX adapter: math.lm2:27646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27646)

  Источник: [sphere.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-73) · [LMX adapter: math.lm2:27646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27646) · [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-81) · [LMX adapter: math.lm2:27646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27646)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2ad1aeca575a8dc).

  <a id="reading-method-capi_e2ad1aeca575a8dc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L22847)

  применить преобразование к сфере, это просто оболочка для glm_mat4_mulv3

  **Форма вызова [`glm_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L22847):**

  ```lm2
  math.linear\cglm\sphere_transform(input_s input_m input_dest)
  ```

  **Реализация в заголовке:** [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-43) · [LMX adapter: math.lm2:22831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22831)

  Источник: [sphere.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-34) · [LMX adapter: math.lm2:22831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22831) · [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=ru#line-43) · [LMX adapter: math.lm2:22831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22831)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c7b560c2dc5cc25).

  <a id="reading-method-capi_5c7b560c2dc5cc25"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L21588)

  **Форма вызова [`glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L21588):**

  ```lm2
  math.linear\cglm\glmc_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  **Реализация C:** [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=ru#line-17)

  Источник: [ray.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=ru#line-27) · [LMX adapter: math.lm2:21577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21577) · [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28493b2c09dad03b).

  <a id="reading-method-capi_28493b2c09dad03b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L27634)

  **Форма вызова [`glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L27634):**

  ```lm2
  math.linear\cglm\glmc_sphere_merge(input_s1 input_s2 input_dest)
  ```

  **Реализация C:** [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-25)

  Источник: [sphere.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=ru#line-26) · [LMX adapter: math.lm2:27628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27628) · [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b76fd02cf9369839).

  <a id="reading-method-capi_b76fd02cf9369839"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L22882)

  **Форма вызова [`glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L22882):**

  ```lm2
  math.linear\cglm\glmc_sphere_point(input_s input_point)
  ```

  <a id="worked-capi_5be135cb6187089f"></a>
  **Пример на LMX · `glmc_sphere_point`**

  Сохраним ответ `glmc_sphere_point` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_sphere_point(s point)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [sphere.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-37)

  Источник: [sphere.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=ru#line-34) · [LMX adapter: math.lm2:22875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22875) · [sphere.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5be135cb6187089f).

  <a id="reading-method-capi_5be135cb6187089f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L27672)

  **Форма вызова [`glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L27672):**

  ```lm2
  math.linear\cglm\glmc_sphere_radii(input_s)
  ```

  **Реализация C:** [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-13)

  Источник: [sphere.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=ru#line-18) · [LMX adapter: math.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27667) · [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_77b5287c87616db1).

  <a id="reading-method-capi_77b5287c87616db1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L27663)

  **Форма вызова [`glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L27663):**

  ```lm2
  math.linear\cglm\glmc_sphere_sphere(input_s1 input_s2)
  ```

  **Реализация C:** [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-31)

  Источник: [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=ru#line-30) · [LMX adapter: math.lm2:27657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27657) · [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d83aa1e10050efb5).

  <a id="reading-method-capi_d83aa1e10050efb5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L22839)

  **Форма вызова [`glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L22839):**

  ```lm2
  math.linear\cglm\glmc_sphere_transform(input_s input_m input_dest)
  ```

  **Реализация C:** [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-19)

  Источник: [sphere.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=ru#line-22) · [LMX adapter: math.lm2:22831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22831) · [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9df210a308d27562).

  <a id="reading-method-capi_9df210a308d27562"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22450)

  **Форма вызова [`glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22450):**

  ```lm2
  math.linear\cglm\glms_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  **Реализация в заголовке:** [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-62) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22434)

  Источник: [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-62) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22434) · [ray.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=ru#line-53) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22434)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e2a38b6fdbc0109).

  <a id="reading-method-capi_7e2a38b6fdbc0109"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28247)

  объединяет две сферы и создает новую

  **Форма вызова [`glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28247):**

  ```lm2
  math.linear\cglm\glms_sphere_merge(input_s1 input_s2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  две сферы должны находиться в одном и том же пространстве, например, если одна в мировом пространстве, то другая тоже должна находиться в мировом пространстве, а не в локальном пространстве.

  </details>

  **Реализация в заголовке:** [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-63) · [LMX adapter: math.lm2:28240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28240)

  Источник: [sphere.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-51) · [LMX adapter: math.lm2:28240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28240) · [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-63) · [LMX adapter: math.lm2:28240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28240)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0846154801d91465).

  <a id="reading-method-capi_0846154801d91465"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23280)

  проверить, пересекается ли сфера с точкой

  **Форма вызова [`glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23280):**

  ```lm2
  math.linear\cglm\glms_sphere_point(input_s input_point)
  ```

  **Реализация в заголовке:** [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-89) · [LMX adapter: math.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23272)

  Источник: [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-81) · [LMX adapter: math.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23272) · [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-89) · [LMX adapter: math.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d21bd586d1c6392).

  <a id="reading-method-capi_9d21bd586d1c6392"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28269)

  помощник для получения радиуса сферы

  **Результат:** возвращает радиусы

  **Форма вызова [`glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28269):**

  ```lm2
  math.linear\cglm\glms_sphere_radii(input_s)
  ```

  **Реализация в заголовке:** [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-32) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28262)

  Источник: [sphere.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-23) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28262) · [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-32) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28262)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0145ba8cc1e796ec).

  <a id="reading-method-capi_0145ba8cc1e796ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28258)

  проверить, пересекаются ли две сферы

  **Форма вызова [`glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28258):**

  ```lm2
  math.linear\cglm\glms_sphere_sphere(input_s1 input_s2)
  ```

  **Реализация в заголовке:** [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-77) · [LMX adapter: math.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28251)

  Источник: [sphere.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-69) · [LMX adapter: math.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28251) · [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-77) · [LMX adapter: math.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28251)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9ce15f706395ac37).

  <a id="reading-method-capi_9ce15f706395ac37"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23253)

  применить преобразование к сфере, это просто оболочка для glm_mat4_mulv3

  **Результат:** трансформированная сфера

  **Форма вызова [`glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23253):**

  ```lm2
  math.linear\cglm\glms_sphere_transform(input_s input_m)
  ```

  **Реализация в заголовке:** [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-45) · [LMX adapter: math.lm2:23244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23244)

  Источник: [sphere.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-36) · [LMX adapter: math.lm2:23244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23244) · [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=ru#line-45) · [LMX adapter: math.lm2:23244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23244)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3aadf71d48aac879).

  <a id="reading-method-capi_3aadf71d48aac879"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
