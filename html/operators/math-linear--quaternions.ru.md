# Кватернионы

Кватернионы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Кватернион задаёт поворот и позволяет составлять повороты умножением. Порядок множителей определяет порядок преобразований. У cglm компоненты `versor` расположены как `(x, y, z, w)`; операции интерполяции используют собственные условия нормализации.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_linmath.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33082) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-quaternions"></a>
## Кватернионы

Представление поворотов, композиция и интерполяция кватернионов.


<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `angles` | Три угла Euler в радианах. Порядок осей указан в имени операции (`xyz`, `zyx` и другие). |
| `q` | Кватернион `[x, y, z, w]`: источник при построении матрицы и результат в `quat_from_mat4x4`. |
| `m`, `M` | Матрица поворота; `m` — вход cglm-преобразования, в linmath `M` бывает назначением `mat4x4_from_quat` или источником `quat_from_mat4x4`. |
| `dest`, `R` | Место для результата; у `glms_*` соответствующая структура возвращается значением. |

- [`math.linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21639)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z (поворот, тангаж, рыскание)

  **Форма вызова [`glm_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21639):**

  ```lm2
  math.linear\cglm\euler_xyz_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-488) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-479) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-488) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5cc68970f63f084b).

  <a id="reading-method-capi_5cc68970f63f084b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21646)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z левой рукой (по тангажу, рысканью)

  **Форма вызова [`glm_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21646):**

  ```lm2
  math.linear\cglm\euler_xyz_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-38) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_lh.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-29) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-38) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_520ad81c885f1789).

  <a id="reading-method-capi_520ad81c885f1789"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21653)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z правой рукой (по тангажу, рысканию)

  **Форма вызова [`glm_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21653):**

  ```lm2
  math.linear\cglm\euler_xyz_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-37) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_rh.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-28) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-37) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_adcca001cadef739).

  <a id="reading-method-capi_adcca001cadef739"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21660)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y (шаг поворота относительно рыскания)

  **Форма вызова [`glm_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21660):**

  ```lm2
  math.linear\cglm\euler_xzy_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-505) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-496) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-505) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f1ab7b668b0d176).

  <a id="reading-method-capi_9f1ab7b668b0d176"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21667)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y левой рукой (шаг поворота по рысканью)

  **Форма вызова [`glm_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21667):**

  ```lm2
  math.linear\cglm\euler_xzy_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-61) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_lh.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-52) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-61) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9b8668959b9b276).

  <a id="reading-method-capi_a9b8668959b9b276"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21674)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке x z y правой рукой (шаг поворота по рысканью)

  **Форма вызова [`glm_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21674):**

  ```lm2
  math.linear\cglm\euler_xzy_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-61) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_rh.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-52) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-61) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d36b4965920d0bf7).

  <a id="reading-method-capi_d36b4965920d0bf7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21681)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z (тангаж, крен, отклонение от курса)

  **Форма вызова [`glm_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21681):**

  ```lm2
  math.linear\cglm\euler_yxz_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-522) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-513) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-522) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4672d5e95e34096a).

  <a id="reading-method-capi_4672d5e95e34096a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21688)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z левой рукой (тангаж, крен, отклонение от курса)

  **Форма вызова [`glm_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21688):**

  ```lm2
  math.linear\cglm\euler_yxz_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-84) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-75) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-84) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06be3bccca7a5d6b).

  <a id="reading-method-capi_06be3bccca7a5d6b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21695)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z правой рукой (тангаж, крен, рыскание)

  **Форма вызова [`glm_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21695):**

  ```lm2
  math.linear\cglm\euler_yxz_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-85) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_rh.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-76) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-85) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af7b9c1e496d6036).

  <a id="reading-method-capi_af7b9c1e496d6036"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21702)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x (по тангажу и рысканию)

  **Форма вызова [`glm_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21702):**

  ```lm2
  math.linear\cglm\euler_yzx_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-539) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-530) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-539) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e67f12b7ff3cfdd2).

  <a id="reading-method-capi_e67f12b7ff3cfdd2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21709)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x левой рукой (по тангажу и рысканью)

  **Форма вызова [`glm_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21709):**

  ```lm2
  math.linear\cglm\euler_yzx_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-107) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_lh.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-98) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-107) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_38fefed19067fe81).

  <a id="reading-method-capi_38fefed19067fe81"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21716)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x правой рукой (по тангажу и рысканью)

  **Форма вызова [`glm_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21716):**

  ```lm2
  math.linear\cglm\euler_yzx_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-108) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_rh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-99) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-108) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_739f0fb394a05eeb).

  <a id="reading-method-capi_739f0fb394a05eeb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21723)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y (шаг крена по рысканью)

  **Форма вызова [`glm_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21723):**

  ```lm2
  math.linear\cglm\euler_zxy_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-556) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-547) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-556) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18534006e19f34d4).

  <a id="reading-method-capi_18534006e19f34d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21730)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y левой рукой (шаг крена по рысканию)

  **Форма вызова [`glm_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21730):**

  ```lm2
  math.linear\cglm\euler_zxy_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-130) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_lh.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-121) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-130) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b437f6a00f46ba9).

  <a id="reading-method-capi_1b437f6a00f46ba9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21737)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y правой рукой (шаг крена по рысканию)

  **Форма вызова [`glm_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21737):**

  ```lm2
  math.linear\cglm\euler_zxy_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-132) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_rh.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-123) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-132) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8047b544ff5cc286).

  <a id="reading-method-capi_8047b544ff5cc286"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21744)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x (поворот по тангажу по рысканию)

  **Форма вызова [`glm_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21744):**

  ```lm2
  math.linear\cglm\euler_zyx_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-573) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-564) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-573) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6787b8827efbbb79).

  <a id="reading-method-capi_6787b8827efbbb79"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21751)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x левой рукой (по тангажу по рысканию)

  **Форма вызова [`glm_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21751):**

  ```lm2
  math.linear\cglm\euler_zyx_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-153) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_lh.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-144) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-153) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a1ee5aab9f8ca0b).

  <a id="reading-method-capi_9a1ee5aab9f8ca0b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21758)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке z y x правой рукой (рыскание по тангажу)

  **Форма вызова [`glm_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21758):**

  ```lm2
  math.linear\cglm\euler_zyx_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-155) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  Источник: [euler_to_quat_rh.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-146) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-155) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58cfa58aca0f2e71).

  <a id="reading-method-capi_58cfa58aca0f2e71"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16111)

  преобразовать mat3 в кватернион

  **Форма вызова [`glm_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16111):**

  ```lm2
  math.linear\cglm\mat3_quat(input_m input_dest)
  ```

  **Реализация в заголовке:** [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-267) · [LMX adapter: math.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16098)

  Источник: [mat3.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-259) · [LMX adapter: math.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16098) · [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-267) · [LMX adapter: math.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16098)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2891b2d1dcb18843).

  <a id="reading-method-capi_2891b2d1dcb18843"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18089)

  преобразовать часть вращения mat4 в кватернион

  **Форма вызова [`glm_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18089):**

  ```lm2
  math.linear\cglm\mat4_quat(input_m input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-450) · [LMX adapter: math.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18076)

  Источник: [mat4.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-442) · [LMX adapter: math.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18076) · [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-450) · [LMX adapter: math.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72d92d38732c369a).

  <a id="reading-method-capi_72d92d38732c369a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23465)

  преобразовать кватернион в mat3

  **Форма вызова [`glm_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23465):**

  ```lm2
  math.linear\cglm\quat_mat3(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-578) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23446)

  Источник: [quat.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-570) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23446) · [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-578) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23446)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_601240f3797aa9c5).

  <a id="reading-method-capi_601240f3797aa9c5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23472)

  преобразовать кватернион в mat3 (транспонированный)

  **Форма вызова [`glm_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23472):**

  ```lm2
  math.linear\cglm\quat_mat3t(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-617) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23446)

  Источник: [quat.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-609) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23446) · [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-617) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23446)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccaa736cfbe1b031).

  <a id="reading-method-capi_ccaa736cfbe1b031"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23496)

  преобразовать кватернион в mat4

  **Форма вызова [`glm_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23496):**

  ```lm2
  math.linear\cglm\quat_mat4(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-484) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23477)

  Источник: [quat.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-476) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23477) · [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-484) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23477)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_436a9d086d2afb2f).

  <a id="reading-method-capi_436a9d086d2afb2f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23503)

  преобразовать кватернион в mat4 (транспонированный)

  **Форма вызова [`glm_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23503):**

  ```lm2
  math.linear\cglm\quat_mat4t(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-531) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23477)

  Источник: [quat.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-523) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23477) · [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-531) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23477)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c0c42f62f4ec091).

  <a id="reading-method-capi_3c0c42f62f4ec091"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21764)

  **Форма вызова [`glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21764):**

  ```lm2
  math.linear\cglm\glmc_euler_xyz_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-67)

  Источник: [euler.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-54) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a4b3c12c8c4aeb7).

  <a id="reading-method-capi_0a4b3c12c8c4aeb7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21770)

  **Форма вызова [`glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21770):**

  ```lm2
  math.linear\cglm\glmc_euler_xzy_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-73)

  Источник: [euler.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-58) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_77646948f55772d6).

  <a id="reading-method-capi_77646948f55772d6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21776)

  **Форма вызова [`glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21776):**

  ```lm2
  math.linear\cglm\glmc_euler_yxz_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-79)

  Источник: [euler.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-62) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b84d30bb795f9207).

  <a id="reading-method-capi_b84d30bb795f9207"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21782)

  **Форма вызова [`glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21782):**

  ```lm2
  math.linear\cglm\glmc_euler_yzx_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-85)

  Источник: [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-66) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c58e0b8b60414ba).

  <a id="reading-method-capi_0c58e0b8b60414ba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21788)

  **Форма вызова [`glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21788):**

  ```lm2
  math.linear\cglm\glmc_euler_zxy_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-91)

  Источник: [euler.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-70) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e623a712fe63a2f).

  <a id="reading-method-capi_6e623a712fe63a2f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21794)

  **Форма вызова [`glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21794):**

  ```lm2
  math.linear\cglm\glmc_euler_zyx_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-97)

  Источник: [euler.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-74) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21632) · [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f14decc153f00689).

  <a id="reading-method-capi_f14decc153f00689"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16104)

  **Форма вызова [`glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16104):**

  ```lm2
  math.linear\cglm\glmc_mat3_quat(input_m input_dest)
  ```

  **Реализация C:** [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-67)

  Источник: [mat3.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-57) · [LMX adapter: math.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16098) · [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f108a5817d1cad5).

  <a id="reading-method-capi_5f108a5817d1cad5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18082)

  **Форма вызова [`glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18082):**

  ```lm2
  math.linear\cglm\glmc_mat4_quat(input_m input_dest)
  ```

  **Реализация C:** [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-97)

  Источник: [mat4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-78) · [LMX adapter: math.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18076) · [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4039ebd3b06ff369).

  <a id="reading-method-capi_4039ebd3b06ff369"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23452)

  **Форма вызова [`glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23452):**

  ```lm2
  math.linear\cglm\glmc_quat_mat3(input_q input_dest)
  ```

  **Реализация C:** [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-157)

  Источник: [quat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-114) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23446) · [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b6c164fef0dcd09).

  <a id="reading-method-capi_5b6c164fef0dcd09"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23458)

  **Форма вызова [`glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23458):**

  ```lm2
  math.linear\cglm\glmc_quat_mat3t(input_q input_dest)
  ```

  **Реализация C:** [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-163)

  Источник: [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-118) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23446) · [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b709f5e3f097bf6).

  <a id="reading-method-capi_3b709f5e3f097bf6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23483)

  **Форма вызова [`glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23483):**

  ```lm2
  math.linear\cglm\glmc_quat_mat4(input_q input_dest)
  ```

  **Реализация C:** [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-145)

  Источник: [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-106) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23477) · [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a49a4cee849aafd).

  <a id="reading-method-capi_1a49a4cee849aafd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23489)

  **Форма вызова [`glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23489):**

  ```lm2
  math.linear\cglm\glmc_quat_mat4t(input_q input_dest)
  ```

  **Реализация C:** [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-151)

  Источник: [quat.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-110) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23477) · [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa48fe179174b278).

  <a id="reading-method-capi_fa48fe179174b278"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L26567)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z (поворот, тангаж, рыскание)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L26567):**

  ```lm2
  math.linear\cglm\glms_euler_xyz_quat(input_angles)
  ```

  <a id="worked-capi_ca6d7ea73e0264c2"></a>
  **Пример на LMX · `glms_euler_xyz_quat`**

  Соберём входные данные для `glms_euler_xyz_quat` в одном описании метода.

  ```lm2
  ReadGlmsEulerXyzQuat:
      angles :math.linear\cglm\vec3s
      return: math.linear\cglm\versors
      run:
          return: math.linear\cglm\glms_euler_xyz_quat(angles)
  ```

  При вызове `run` получим значение типа `versors`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-167) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-158) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-167) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca6d7ea73e0264c2).

  <a id="reading-method-capi_ca6d7ea73e0264c2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26573)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z левой рукой (по тангажу, рысканью)

  **Форма вызова [`glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26573):**

  ```lm2
  math.linear\cglm\glms_euler_xyz_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-33) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_lh.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-24) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-33) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60883d9cc5479a0a).

  <a id="reading-method-capi_60883d9cc5479a0a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26579)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z правой рукой (по тангажу, рысканию)

  **Форма вызова [`glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26579):**

  ```lm2
  math.linear\cglm\glms_euler_xyz_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-33) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_rh.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-24) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-33) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ecb44a618ae34dc1).

  <a id="reading-method-capi_ecb44a618ae34dc1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L26586)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y (шаг поворота относительно рыскания)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L26586):**

  ```lm2
  math.linear\cglm\glms_euler_xzy_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-182) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-173) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-182) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8dc8dbc9f408a02).

  <a id="reading-method-capi_f8dc8dbc9f408a02"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26592)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y левой рукой (шаг поворота по рысканью)

  **Форма вызова [`glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26592):**

  ```lm2
  math.linear\cglm\glms_euler_xzy_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-48) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_lh.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-39) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-48) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7c398a63d10d1cc8).

  <a id="reading-method-capi_7c398a63d10d1cc8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26598)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке x z y правой рукой (шаг поворота по рысканью)

  **Форма вызова [`glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26598):**

  ```lm2
  math.linear\cglm\glms_euler_xzy_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-48) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_rh.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-39) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-48) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad7544c43f12e498).

  <a id="reading-method-capi_ad7544c43f12e498"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L26605)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z (тангаж, крен, отклонение от курса)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L26605):**

  ```lm2
  math.linear\cglm\glms_euler_yxz_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-197) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-188) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-197) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40e9b3b86c9700c0).

  <a id="reading-method-capi_40e9b3b86c9700c0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26611)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z левой рукой (тангаж, крен, отклонение от курса)

  **Форма вызова [`glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26611):**

  ```lm2
  math.linear\cglm\glms_euler_yxz_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-63) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_lh.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-54) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-63) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93b005c80bbb85ca).

  <a id="reading-method-capi_93b005c80bbb85ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26617)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z правой рукой (тангаж, крен, рыскание)

  **Форма вызова [`glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26617):**

  ```lm2
  math.linear\cglm\glms_euler_yxz_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-63) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_rh.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-54) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-63) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3f7b5a3c6248f9a).

  <a id="reading-method-capi_b3f7b5a3c6248f9a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L26624)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x (по тангажу и рысканию)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L26624):**

  ```lm2
  math.linear\cglm\glms_euler_yzx_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-212) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-203) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-212) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_424bc2d493483310).

  <a id="reading-method-capi_424bc2d493483310"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26630)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x левой рукой (по тангажу и рысканью)

  **Форма вызова [`glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26630):**

  ```lm2
  math.linear\cglm\glms_euler_yzx_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-78) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_lh.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-69) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-78) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_afe7186f3bb8571c).

  <a id="reading-method-capi_afe7186f3bb8571c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26636)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x правой рукой (по тангажу и рысканью)

  **Форма вызова [`glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26636):**

  ```lm2
  math.linear\cglm\glms_euler_yzx_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-78) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_rh.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-69) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-78) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36514bef5cd85b85).

  <a id="reading-method-capi_36514bef5cd85b85"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L26643)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y (шаг крена по рысканью)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L26643):**

  ```lm2
  math.linear\cglm\glms_euler_zxy_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-227) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-218) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-227) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7d1402db1cdf4cc).

  <a id="reading-method-capi_a7d1402db1cdf4cc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26649)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y левой рукой (шаг крена по рысканию)

  **Форма вызова [`glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26649):**

  ```lm2
  math.linear\cglm\glms_euler_zxy_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-93) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-84) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-93) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2dee99c035fbc914).

  <a id="reading-method-capi_2dee99c035fbc914"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26655)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y правой рукой (шаг крена по рысканию)

  **Форма вызова [`glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26655):**

  ```lm2
  math.linear\cglm\glms_euler_zxy_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-93) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_rh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-84) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-93) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1014db6f8e011952).

  <a id="reading-method-capi_1014db6f8e011952"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L26662)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x (поворот по тангажу по рысканию)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L26662):**

  ```lm2
  math.linear\cglm\glms_euler_zyx_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-242) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-233) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-242) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e764c9a2d837840b).

  <a id="reading-method-capi_e764c9a2d837840b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26668)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x левой рукой (по тангажу по рысканию)

  **Форма вызова [`glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26668):**

  ```lm2
  math.linear\cglm\glms_euler_zyx_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-108) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_lh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-99) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-108) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_78cc827869811a50).

  <a id="reading-method-capi_78cc827869811a50"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26674)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке z y x правой рукой (рыскание по тангажу)

  **Форма вызова [`glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26674):**

  ```lm2
  math.linear\cglm\glms_euler_zyx_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-108) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  Источник: [euler_to_quat_rh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-99) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560) · [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-108) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b048dd313b436db9).

  <a id="reading-method-capi_b048dd313b436db9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12032)

  **Форма вызова [`glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12032):**

  ```lm2
  math.linear\cglm\glms_mat3_quat(input_m)
  ```

  **Реализация в заголовке:** [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-191) · [LMX adapter: math.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12027)

  Источник: [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-191) · [LMX adapter: math.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12027) · [mat3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-186) · [LMX adapter: math.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12027)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cec871dbe91a489).

  <a id="reading-method-capi_9cec871dbe91a489"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L12602)

  **Форма вызова [`glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L12602):**

  ```lm2
  math.linear\cglm\glms_mat4_quat(input_m)
  ```

  **Реализация в заголовке:** [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-300) · [LMX adapter: math.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12597)

  Источник: [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-300) · [LMX adapter: math.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12597) · [mat4.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-295) · [LMX adapter: math.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12597)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07246ab4ba66c73c).

  <a id="reading-method-capi_07246ab4ba66c73c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L28704)

  **Форма вызова [`glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L28704):**

  ```lm2
  math.linear\cglm\glms_quat_mat3(input_q)
  ```

  **Реализация в заголовке:** [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-372) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28699)

  Источник: [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-372) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28699) · [quat.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-367) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28699)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63c2794ec8edc8cd).

  <a id="reading-method-capi_63c2794ec8edc8cd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L28710)

  **Форма вызова [`glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L28710):**

  ```lm2
  math.linear\cglm\glms_quat_mat3t(input_q)
  ```

  **Реализация в заголовке:** [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-386) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28699)

  Источник: [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-386) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28699) · [quat.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-381) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28699)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_260c2f6f033f02c3).

  <a id="reading-method-capi_260c2f6f033f02c3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L28719)

  **Форма вызова [`glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L28719):**

  ```lm2
  math.linear\cglm\glms_quat_mat4(input_q)
  ```

  **Реализация в заголовке:** [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-344) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28714)

  Источник: [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-344) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28714) · [quat.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-339) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28714)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_967c49506bfe9f00).

  <a id="reading-method-capi_967c49506bfe9f00"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L28725)

  **Форма вызова [`glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L28725):**

  ```lm2
  math.linear\cglm\glms_quat_mat4t(input_q)
  ```

  **Реализация в заголовке:** [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-358) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28714)

  Источник: [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-358) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28714) · [quat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-353) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28714)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f44acaa118584523).

  <a id="reading-method-capi_f44acaa118584523"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L33330)

  **Форма вызова [`mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L33330):**

  ```lm2
  math.linear\linmath\mat4x4_from_quat(input_M input_q)
  ```

  **Реализация в заголовке:** [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502) · [LMX adapter: math.lm2:33324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33324)

  Источник: [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502) · [LMX adapter: math.lm2:33324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7548bf46b7a529f0).

  <a id="reading-method-capi_7548bf46b7a529f0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L33303)

  **Форма вызова [`mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L33303):**

  ```lm2
  math.linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
  ```

  **Реализация в заголовке:** [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532) · [LMX adapter: math.lm2:33295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33295)

  Источник: [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532) · [LMX adapter: math.lm2:33295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_eb29e7bbed411826).

  <a id="reading-method-capi_eb29e7bbed411826"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L32584)

  Единичный кватернион к матрице вращения

  **Форма вызова [`qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L32584):**

  ```lm2
  math.linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
  ```

  **Реализация C:** [fixquat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-124)

  Источник: [fixquat.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-123) · [fixquat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-52) · [LMX adapter: math.lm2:32577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32577)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_e895db2fac699dbc).

  <a id="reading-method-capi_e895db2fac699dbc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L33379)

  **Форма вызова [`quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L33379):**

  ```lm2
  math.linear\linmath\quat_from_mat4x4(input_q input_M)
  ```

  **Реализация в заголовке:** [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546) · [LMX adapter: math.lm2:33373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33373)

  Источник: [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546) · [LMX adapter: math.lm2:33373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33373)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_3ac1e07691cec9fe).

  <a id="reading-method-capi_3ac1e07691cec9fe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-arithmetic"></a>
### Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `q`, `r` | Кватернионы cglm/linmath имеют порядок `[x, y, z, w]`; `qf16` хранит Q16.16 в полях `a, b, c, d`, где `a` — действительная часть. В linmath `quat_conj`/`quat_mul` аргумент `r` — результат, а в `quat_mul_vec3` — выходной vec3. |
| `dest` | Результат операции; у `glms_*` он возвращается значением. Нормализация без отдельного назначения меняет `q`. |
| `angle`, `axis`, `x`, `y`, `z` | Ось задаётся вектором либо тремя компонентами; угол поворота — в радианах. |
| `s`, `power`, `weight` | Множитель, показатель степени либо вес усреднения; в `qf16_*` эти значения также имеют формат Q16.16. |

- [`math.linear\quat`](../../docs/core_catalog/bindings/math.lm2#L23397)

  создает кватернион NEW с отдельными компонентами оси

  **Форма вызова [`glm_quat`](../../docs/core_catalog/bindings/math.lm2#L23397):**

  ```lm2
  math.linear\cglm\quat(input_q input_angle input_x input_y input_z)
  ```

  **Реализация в заголовке:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-179) · [LMX adapter: math.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23378)

  Источник: [quat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-168) · [LMX adapter: math.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23378) · [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-179) · [LMX adapter: math.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23378)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1c4aa760e8e4f41).

  <a id="reading-method-capi_e1c4aa760e8e4f41"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L28463)

  добавить (покомпонентно) два кватерниона и сохранить результат в dest

  **Форма вызова [`glm_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28463):**

  ```lm2
  math.linear\cglm\quat_add(input_p input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-349) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435)

  Источник: [quat.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-340) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435) · [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-349) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca160fc41977cfbe).

  <a id="reading-method-capi_ca160fc41977cfbe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28530)

  сопряженный кватернион

  **Форма вызова [`glm_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28530):**

  ```lm2
  math.linear\cglm\quat_conjugate(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-321) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500)

  Источник: [quat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-313) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500) · [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-321) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a5014f58a3d44c6).

  <a id="reading-method-capi_9a5014f58a3d44c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28496)

  скалярное произведение двух кватернионов

  **Форма вызова [`glm_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28496):**

  ```lm2
  math.linear\cglm\quat_dot(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-309) · [LMX adapter: math.lm2:28483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28483)

  Источник: [quat.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-301) · [LMX adapter: math.lm2:28483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28483) · [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-309) · [LMX adapter: math.lm2:28483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28483)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0fb1c52a043878ce).

  <a id="reading-method-capi_0fb1c52a043878ce"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23558)

  возвращает мнимую часть кватерниона

  **Форма вызова [`glm_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23558):**

  ```lm2
  math.linear\cglm\quat_imag(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-385) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526)

  Источник: [quat.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-377) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526) · [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-385) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e85f0f0528cfc895).

  <a id="reading-method-capi_e85f0f0528cfc895"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28587)

  возвращает длину мнимой части кватерниона

  **Форма вызова [`glm_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28587):**

  ```lm2
  math.linear\cglm\quat_imaglen(input_q)
  ```

  <a id="worked-capi_d746cf5d218f0b88"></a>
  **Пример на LMX · `glm_quat_imaglen`**

  Измерим отклонение результата `quat_imaglen` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\quat_imaglen(q), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-409) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555)

  Источник: [quat.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-402) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555) · [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-409) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d746cf5d218f0b88).

  <a id="reading-method-capi_d746cf5d218f0b88"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23565)

  возвращает нормализованную мнимую часть кватерниона

  **Форма вызова [`glm_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23565):**

  ```lm2
  math.linear\cglm\quat_imagn(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-398) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526)

  Источник: [quat.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-391) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526) · [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-398) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d98c24d7919ef645).

  <a id="reading-method-capi_d98c24d7919ef645"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28544)

  обратный ненулевому кватерниону

  **Форма вызова [`glm_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28544):**

  ```lm2
  math.linear\cglm\quat_inv(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-334) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500)

  Источник: [quat.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-326) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500) · [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-334) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36b1028e2bc2d4d3).

  <a id="reading-method-capi_36b1028e2bc2d4d3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28471)

  умножает два кватерниона и сохраняет результат в dest, это также называется произведением Гамильтона

  **Форма вызова [`glm_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28471):**

  ```lm2
  math.linear\cglm\quat_mul(input_p input_q input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Согласно Википедии:
  Произведение двух кватернионов вращения [необходимы пояснения] будет эквивалентно вращению q, за которым следует вращение p.

  </details>

  **Реализация в заголовке:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-455) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435)

  Источник: [quat.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-441) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435) · [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-455) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f32378c5153e06ba).

  <a id="reading-method-capi_f32378c5153e06ba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28593)

  возвращает норму (величину) кватерниона

  **Форма вызова [`glm_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28593):**

  ```lm2
  math.linear\cglm\quat_norm(input_q)
  ```

  **Реализация в заголовке:** [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-234) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555)

  Источник: [quat.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-227) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555) · [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-234) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f429ccdb72066dd).

  <a id="reading-method-capi_9f429ccdb72066dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28624)

  Макросы: GLM_QUAT_IDENTITY_INIT GLM_QUAT_IDENTITY

  **Форма вызова [`glm_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28624):**

  ```lm2
  math.linear\cglm\quat_normalize(input_q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function:
  CGLM_INLINE void glm_quat_identity(версор q); CGLM_INLINE void glm_quat_init(версор q, float x, float y, float z, float w); CGLM_INLINE void glm_quat(версор q, float угол, float x, float y, float z); CGLM_INLINE void glm_quatv(версор q, угол float, ось vec3); CGLM_INLINE void glm_quat_copy(версор q, версия назначения); CGLM_INLINE void glm_quat_from_vecs(vec3 a, vec3 b, версия dest); CGLM_INLINE float glm_quat_norm(версор q); CGLM_INLINE void glm_quat_normalize(версор q); CGLM_INLINE void glm_quat_normalize_to(версия q, версия назначения); CGLM_INLINE float glm_quat_dot(версия p, версия q); CGLM_INLINE void glm_quat_conjugate(версор q, версия назначения); CGLM_INLINE void glm_quat_inv(версия q, версия назначения); CGLM_INLINE void glm_quat_add(версия p, версия q, версия dest); CGLM_INLINE void glm_quat_sub(версор p, версия q, версия dest); CGLM_INLINE float glm_quat_real(версор q); CGLM_INLINE void glm_quat_imag(версор q, vec3 dest); CGLM_INLINE void glm_quat_imagn(версор q, vec3 dest); CGLM_INLINE float glm_quat_imaglen(версор q); CGLM_INLINE float glm_quat_angle(версор q); CGLM_INLINE void glm_quat_axis(версор q, vec3 dest); CGLM_INLINE void glm_quat_mul(версор p, версия q, версия dest); CGLM_INLINE void glm_quat_mat4(versor q, mat4 dest); CGLM_INLINE void glm_quat_mat4t(версор q, mat4 dest); CGLM_INLINE void glm_quat_mat3(версор q, mat3 dest); CGLM_INLINE void glm_quat_mat3t(versor q, mat3 dest); CGLM_INLINE void glm_quat_lerp(версия from, версия для, float t, версия назначения); CGLM_INLINE void glm_quat_lerpc(версия от, версия до, float t, версия назначения); CGLM_INLINE void glm_quat_slerp(версия q, версия r, float t, версия назначения); CGLM_INLINE void glm_quat_slerp_longest(версия q, версия r, float t, версия назначения); CGLM_INLINE void glm_quat_nlerp(версия q, версия r, float t, версия назначения); CGLM_INLINE void glm_quat_look(vec3 глаз, версия оригинала, mat4 dest); CGLM_INLINE void glm_quat_for(vec3 dir, vec3 вперед, vec3 вверх, версия назначения); CGLM_INLINE void glm_quat_forp(vec3 from, vec3 to, vec3 вперед, vec3 вверх, версия назначения); CGLM_INLINE void glm_quat_rotatev(версор q, vec3 v, vec3 dest); CGLM_INLINE void glm_quat_rotate(mat4 m, версия q, mat4 dest); CGLM_INLINE void glm_quat_make(float * restrict src, версия адреса);

  </details>

  **Реализация в заголовке:** [quat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-297) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28603)

  Источник: [quat.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-8) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28603) · [quat.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-79) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28603)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2bcd857a0f165e19).

  <a id="reading-method-capi_2bcd857a0f165e19"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28551)

  нормализовать кватернион и сохранить результат в dest

  **Форма вызова [`glm_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28551):**

  ```lm2
  math.linear\cglm\quat_normalize_to(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-246) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500)

  Источник: [quat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-238) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500) · [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-246) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e398760657ccb109).

  <a id="reading-method-capi_e398760657ccb109"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L28599)

  возвращает действительную часть кватерниона

  **Форма вызова [`glm_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28599):**

  ```lm2
  math.linear\cglm\quat_real(input_q)
  ```

  **Реализация в заголовке:** [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-373) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555)

  Источник: [quat.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-366) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555) · [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-373) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79dc5992ac0e3ac6).

  <a id="reading-method-capi_79dc5992ac0e3ac6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28479)

  вычесть (покомпонентно) два кватерниона и сохранить результат в dest

  **Форма вызова [`glm_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28479):**

  ```lm2
  math.linear\cglm\quat_sub(input_p input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-362) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435)

  Источник: [quat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-353) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435) · [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-362) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0ab32a4e8c54fe8).

  <a id="reading-method-capi_a0ab32a4e8c54fe8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L23441)

  создает кватернион NEW с вектором оси

  **Форма вызова [`glm_quatv`](../../docs/core_catalog/bindings/math.lm2#L23441):**

  ```lm2
  math.linear\cglm\quatv(input_q input_angle input_axis)
  ```

  **Реализация в заголовке:** [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-152) · [LMX adapter: math.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23425)

  Источник: [quat.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-143) · [LMX adapter: math.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23425) · [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-152) · [LMX adapter: math.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23425)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ca60dc0dc2b0f5f).

  <a id="reading-method-capi_7ca60dc0dc2b0f5f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L23373)

  **Форма вызова [`glm_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23373):**

  ```lm2
  math.linear\cglm\versor_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-367) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23361)

  Источник: [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-367) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23361) · [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-367) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ffdc56f44d3a94cf).

  <a id="reading-method-capi_ffdc56f44d3a94cf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L23387)

  **Форма вызова [`glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L23387):**

  ```lm2
  math.linear\cglm\glmc_quat(input_q input_angle input_x input_y input_z)
  ```

  **Реализация C:** [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-31)

  Источник: [quat.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-30) · [LMX adapter: math.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23378) · [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd9e74b49789275f).

  <a id="reading-method-capi_dd9e74b49789275f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28441)

  **Форма вызова [`glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28441):**

  ```lm2
  math.linear\cglm\glmc_quat_add(input_p input_q input_dest)
  ```

  **Реализация C:** [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-91)

  Источник: [quat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-70) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435) · [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7eee6d3d1dda7bd).

  <a id="reading-method-capi_b7eee6d3d1dda7bd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28505)

  **Форма вызова [`glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28505):**

  ```lm2
  math.linear\cglm\glmc_quat_conjugate(input_q input_dest)
  ```

  **Реализация C:** [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-79)

  Источник: [quat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-62) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500) · [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_507ae540379321c8).

  <a id="reading-method-capi_507ae540379321c8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28489)

  **Форма вызова [`glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28489):**

  ```lm2
  math.linear\cglm\glmc_quat_dot(input_p input_q)
  ```

  **Реализация C:** [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-73)

  Источник: [quat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-58) · [LMX adapter: math.lm2:28483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28483) · [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7fe5de6ea41a5b08).

  <a id="reading-method-capi_7fe5de6ea41a5b08"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23538)

  **Форма вызова [`glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23538):**

  ```lm2
  math.linear\cglm\glmc_quat_imag(input_q input_dest)
  ```

  **Реализация C:** [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-109)

  Источник: [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-82) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526) · [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e94cb97383bed6ae).

  <a id="reading-method-capi_e94cb97383bed6ae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28565)

  **Форма вызова [`glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28565):**

  ```lm2
  math.linear\cglm\glmc_quat_imaglen(input_q)
  ```

  **Реализация C:** [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-121)

  Источник: [quat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-90) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555) · [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a00d89b2b68648c).

  <a id="reading-method-capi_7a00d89b2b68648c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23544)

  **Форма вызова [`glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23544):**

  ```lm2
  math.linear\cglm\glmc_quat_imagn(input_q input_dest)
  ```

  **Реализация C:** [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-115)

  Источник: [quat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-86) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526) · [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_984bbebe6f0d0d58).

  <a id="reading-method-capi_984bbebe6f0d0d58"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28517)

  **Форма вызова [`glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28517):**

  ```lm2
  math.linear\cglm\glmc_quat_inv(input_q input_dest)
  ```

  **Реализация C:** [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-85)

  Источник: [quat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-66) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500) · [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8035cb5e165a2256).

  <a id="reading-method-capi_8035cb5e165a2256"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28448)

  **Форма вызова [`glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28448):**

  ```lm2
  math.linear\cglm\glmc_quat_mul(input_p input_q input_dest)
  ```

  **Реализация C:** [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-139)

  Источник: [quat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-102) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435) · [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_664ade40271e54e0).

  <a id="reading-method-capi_664ade40271e54e0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28570)

  **Форма вызова [`glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28570):**

  ```lm2
  math.linear\cglm\glmc_quat_norm(input_q)
  ```

  **Реализация C:** [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-55)

  Источник: [quat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-46) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555) · [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21000115198cfa6c).

  <a id="reading-method-capi_21000115198cfa6c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28612)

  **Форма вызова [`glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28612):**

  ```lm2
  math.linear\cglm\glmc_quat_normalize(input_q)
  ```

  **Реализация C:** [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-67)

  Источник: [quat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-54) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28603) · [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_883204ad1ece2bf2).

  <a id="reading-method-capi_883204ad1ece2bf2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28523)

  **Форма вызова [`glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28523):**

  ```lm2
  math.linear\cglm\glmc_quat_normalize_to(input_q input_dest)
  ```

  **Реализация C:** [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-61)

  Источник: [quat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-50) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500) · [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_52342a2088f32a64).

  <a id="reading-method-capi_52342a2088f32a64"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28575)

  **Форма вызова [`glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28575):**

  ```lm2
  math.linear\cglm\glmc_quat_real(input_q)
  ```

  **Реализация C:** [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-103)

  Источник: [quat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-78) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555) · [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e14bd5a5df286067).

  <a id="reading-method-capi_e14bd5a5df286067"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28455)

  **Форма вызова [`glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28455):**

  ```lm2
  math.linear\cglm\glmc_quat_sub(input_p input_q input_dest)
  ```

  **Реализация C:** [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-97)

  Источник: [quat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-74) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28435) · [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ede08e9a1d08d797).

  <a id="reading-method-capi_ede08e9a1d08d797"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L23433)

  **Форма вызова [`glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L23433):**

  ```lm2
  math.linear\cglm\glmc_quatv(input_q input_angle input_axis)
  ```

  **Реализация C:** [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-37)

  Источник: [quat.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-34) · [LMX adapter: math.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23425) · [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2364eb0bea04e09d).

  <a id="reading-method-capi_2364eb0bea04e09d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23367)

  **Форма вызова [`glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23367):**

  ```lm2
  math.linear\cglm\glmc_versor_print(input_vec input_ostream)
  ```

  **Реализация C:** [io.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=ru#line-43)

  Источник: [io.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-40) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23361) · [io.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-40) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_edfc0418b0fe7670).

  <a id="reading-method-capi_edfc0418b0fe7670"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L8855)

  создает кватернион NEW с отдельными компонентами оси

  **Результат:** кватернион

  **Форма вызова [`glms_quat`](../../docs/core_catalog/bindings/math.lm2#L8855):**

  ```lm2
  math.linear\cglm\glms_quat(input_angle input_x input_y input_z)
  ```

  **Реализация в заголовке:** [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-150) · [LMX adapter: math.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8845)

  Источник: [quat.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-139) · [LMX adapter: math.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8845) · [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-150) · [LMX adapter: math.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8845)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8bbde799de9ef3d).

  <a id="reading-method-capi_f8bbde799de9ef3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L9812)

  придает значение идентичности

  **Результат:** тождественный кватернион

  **Форма вызова [`glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L9812):**

  ```lm2
  math.linear\cglm\glms_quat_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (33)</summary>

  - [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-82) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-98) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-118) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-165) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-178) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-190) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-205) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-217) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-231) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-246) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-261) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-274) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-287) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-298) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-310) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-330) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-344) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-358) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-372) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-386) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-403) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-420) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-438) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-455) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-472) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-487) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-502) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-519) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-534) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-549) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-563) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-581) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)
  - [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-595) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)

  </details>

  Источник: [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-75) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804) · [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-82) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9804)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1bb7fe7d6f690ad).

  <a id="reading-method-capi_c1bb7fe7d6f690ad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28635)

  **Форма вызова [`glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28635):**

  ```lm2
  math.linear\cglm\glms_quat_add(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-246) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629)

  Источник: [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-246) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629) · [quat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-240) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ef6d5a191f0760d7).

  <a id="reading-method-capi_ef6d5a191f0760d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28666)

  **Форма вызова [`glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28666):**

  ```lm2
  math.linear\cglm\glms_quat_conjugate(input_q)
  ```

  **Реализация в заголовке:** [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-217) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661)

  Источник: [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-217) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661) · [quat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-212) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_886848ba0dcd36bc).

  <a id="reading-method-capi_886848ba0dcd36bc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28657)

  **Форма вызова [`glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28657):**

  ```lm2
  math.linear\cglm\glms_quat_dot(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-205) · [LMX adapter: math.lm2:28651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28651)

  Источник: [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-205) · [LMX adapter: math.lm2:28651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28651) · [quat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-199) · [LMX adapter: math.lm2:28651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28651)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2194da480cfece9).

  <a id="reading-method-capi_a2194da480cfece9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28690)

  **Форма вызова [`glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28690):**

  ```lm2
  math.linear\cglm\glms_quat_imaglen(input_q)
  ```

  **Реализация в заголовке:** [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-287) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680)

  Источник: [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-287) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680) · [quat.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-283) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_321055e187cd32af).

  <a id="reading-method-capi_321055e187cd32af"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L28739)

  **Форма вызова [`glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L28739):**

  ```lm2
  math.linear\cglm\glms_quat_imagn(input_q)
  ```

  **Реализация в заголовке:** [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-274) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28729)

  Источник: [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-274) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28729) · [quat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-270) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28729)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8ed1c3180df3a7e).

  <a id="reading-method-capi_e8ed1c3180df3a7e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28671)

  **Форма вызова [`glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28671):**

  ```lm2
  math.linear\cglm\glms_quat_inv(input_q)
  ```

  **Реализация в заголовке:** [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-231) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661)

  Источник: [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-231) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661) · [quat.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-226) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1da69383a1faec1b).

  <a id="reading-method-capi_1da69383a1faec1b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28641)

  **Форма вызова [`glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28641):**

  ```lm2
  math.linear\cglm\glms_quat_mul(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-330) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629)

  Источник: [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-330) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629) · [quat.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-324) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1dfb4bea85271b7).

  <a id="reading-method-capi_f1dfb4bea85271b7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28695)

  **Форма вызова [`glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28695):**

  ```lm2
  math.linear\cglm\glms_quat_norm(input_q)
  ```

  **Реализация в заголовке:** [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-178) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680)

  Источник: [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-178) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680) · [quat.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-174) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a9d8bddc013282b).

  <a id="reading-method-capi_3a9d8bddc013282b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28676)

  **Форма вызова [`glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28676):**

  ```lm2
  math.linear\cglm\glms_quat_normalize(input_q)
  ```

  **Реализация в заголовке:** [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-190) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661)

  Источник: [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-190) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661) · [quat.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-185) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28661)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62d00984a0a2f64f).

  <a id="reading-method-capi_62d00984a0a2f64f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28647)

  **Форма вызова [`glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28647):**

  ```lm2
  math.linear\cglm\glms_quat_sub(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-261) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629)

  Источник: [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-261) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629) · [quat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-255) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28629)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15cf092a9349e356).

  <a id="reading-method-capi_15cf092a9349e356"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14032)

  создает кватернион NEW с вектором оси

  **Результат:** кватернион

  **Форма вызова [`glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14032):**

  ```lm2
  math.linear\cglm\glms_quatv(input_angle input_axis)
  ```

  **Реализация в заголовке:** [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-133) · [LMX adapter: math.lm2:14023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14023)

  Источник: [quat.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-124) · [LMX adapter: math.lm2:14023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14023) · [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-133) · [LMX adapter: math.lm2:14023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14023)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b47cf99c93a03516).

  <a id="reading-method-capi_b47cf99c93a03516"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23697)

  **Форма вызова [`glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23697):**

  ```lm2
  math.linear\cglm\glms_versor_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-91) · [LMX adapter: math.lm2:23691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23691)

  Источник: [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-91) · [LMX adapter: math.lm2:23691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23691) · [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-91) · [LMX adapter: math.lm2:23691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23691)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c8091135693e8b4).

  <a id="reading-method-capi_9c8091135693e8b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L32668)

  Добавьте два кватерниона, dest = q + r

  **Форма вызова [`qf16_add`](../../docs/core_catalog/bindings/math.lm2#L32668):**

  ```lm2
  math.linear\libfixmatrix\qf16_add(input_dest input_q input_r)
  ```

  **Реализация C:** [fixquat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-25)

  Источник: [fixquat.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-23) · [LMX adapter: math.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32658) · [fixquat.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-24) · [LMX adapter: math.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32658)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_7e5420bcffd72436).

  <a id="reading-method-capi_7e5420bcffd72436"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L32694)

  Средневзвешенное значение двух кватернионов. Думайте об этом как q = w * q1 + (1 - w) * q2, но внутренний алгоритм учитывает отношения.

  **Форма вызова [`qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L32694):**

  ```lm2
  math.linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Средневзвешенное значение См. http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf.

  </details>

  **Реализация C:** [fixquat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-89)

  Источник: [fixquat.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-87) · [fixquat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-44) · [LMX adapter: math.lm2:32683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32683)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_2449dd299436a853).

  <a id="reading-method-capi_2449dd299436a853"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L32611)

  Сопряженное кватерниона

  **Форма вызова [`qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L32611):**

  ```lm2
  math.linear\libfixmatrix\qf16_conj(input_dest input_q)
  ```

  **Реализация C:** [fixquat.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-5)

  Источник: [fixquat.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-4) · [fixquat.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-17) · [LMX adapter: math.lm2:32604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32604)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_424ff4a7a943b459).

  <a id="reading-method-capi_424ff4a7a943b459"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32645)

  Разделить кватернион на скаляр

  **Форма вызова [`qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32645):**

  ```lm2
  math.linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
  ```

  **Реализация C:** [fixquat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-43)

  Источник: [fixquat.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-42) · [fixquat.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-29) · [LMX adapter: math.lm2:32636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32636)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0d7ed99fafeb573e).

  <a id="reading-method-capi_0d7ed99fafeb573e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L32893)

  Скалярное произведение двух кватернионов

  **Форма вызова [`qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L32893):**

  ```lm2
  math.linear\libfixmatrix\qf16_dot(input_q input_r)
  ```

  **Реализация C:** [fixquat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-51)

  Источник: [fixquat.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-32) · [LMX adapter: math.lm2:32884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32884) · [fixquat.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-33) · [LMX adapter: math.lm2:32884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32884)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_b8b10c164bbc214e).

  <a id="reading-method-capi_b8b10c164bbc214e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L32721)

  **Форма вызова [`qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L32721):**

  ```lm2
  math.linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
  ```

  **Реализация в заголовке:** [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58) · [LMX adapter: math.lm2:32713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32713)

  Источник: [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58) · [LMX adapter: math.lm2:32713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32713)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_caf67d397fb6d1ba).

  <a id="reading-method-capi_caf67d397fb6d1ba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32678)

  Умножьте два кватерниона, dest = q * r.

  **Форма вызова [`qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32678):**

  ```lm2
  math.linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Умножьте два кватерниона, dest = a * b.

  </details>

  **Реализация C:** [fixquat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-14)

  Источник: [fixquat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-13) · [fixquat.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-20) · [LMX adapter: math.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32658)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8ec9bb6f01782916).

  <a id="reading-method-capi_8ec9bb6f01782916"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32653)

  Умножить кватернион на скаляр

  **Форма вызова [`qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32653):**

  ```lm2
  math.linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
  ```

  **Реализация C:** [fixquat.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-34)

  Источник: [fixquat.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-33) · [fixquat.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-26) · [LMX adapter: math.lm2:32636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32636)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_7c4add17fbb1e0a8).

  <a id="reading-method-capi_7c4add17fbb1e0a8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L32880)

  Кватернионная норма

  **Форма вызова [`qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L32880):**

  ```lm2
  math.linear\libfixmatrix\qf16_norm(input_q)
  ```

  **Реализация C:** [fixquat.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-57)

  Источник: [fixquat.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-56) · [fixquat.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-35) · [LMX adapter: math.lm2:32874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32874)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_5ca2106055515a97).

  <a id="reading-method-capi_5ca2106055515a97"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L32618)

  Нормализовать кватернион

  **Форма вызова [`qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L32618):**

  ```lm2
  math.linear\libfixmatrix\qf16_normalize(input_dest input_q)
  ```

  **Реализация C:** [fixquat.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-63)

  Источник: [fixquat.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-62) · [fixquat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-38) · [LMX adapter: math.lm2:32604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32604)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_ab3d6b934ae953d0).

  <a id="reading-method-capi_ab3d6b934ae953d0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L32632)

  Степень кватерниона (возведение в степень)

  **Форма вызова [`qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L32632):**

  ```lm2
  math.linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Кватернионная мощность

  </details>

  **Реализация C:** [fixquat.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-69)

  Источник: [fixquat.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-68) · [fixquat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-41) · [LMX adapter: math.lm2:32623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32623)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_f7e0c40787bdfe37).

  <a id="reading-method-capi_f7e0c40787bdfe37"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`math.linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L32796)

  **Форма вызова [`qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L32796):**

  ```lm2
  math.linear\libfixmatrix\qf16_to_v3d(input_v input_q)
  ```

  **Реализация в заголовке:** [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66) · [LMX adapter: math.lm2:32790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32790)

  Источник: [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66) · [LMX adapter: math.lm2:32790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32790)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0080df7c5e529414).

  <a id="reading-method-capi_0080df7c5e529414"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L33390)

  **Форма вызова [`quat_conj`](../../docs/core_catalog/bindings/math.lm2#L33390):**

  ```lm2
  math.linear\linmath\quat_conj(input_r input_q)
  ```

  **Реализация в заголовке:** [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467) · [LMX adapter: math.lm2:33384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33384)

  Источник: [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467) · [LMX adapter: math.lm2:33384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_0c6ed2899402f2dd).

  <a id="reading-method-capi_0c6ed2899402f2dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L33402)

  **Форма вызова [`quat_mul`](../../docs/core_catalog/bindings/math.lm2#L33402):**

  ```lm2
  math.linear\linmath\quat_mul(input_r input_p input_q)
  ```

  **Реализация в заголовке:** [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454) · [LMX adapter: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33395)

  Источник: [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454) · [LMX adapter: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_820f9701500fc647).

  <a id="reading-method-capi_820f9701500fc647"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L33482)

  **Форма вызова [`quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L33482):**

  ```lm2
  math.linear\linmath\quat_mul_vec3(input_r input_q input_v)
  ```

  **Реализация в заголовке:** [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482) · [LMX adapter: math.lm2:33474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33474)

  Источник: [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482) · [LMX adapter: math.lm2:33474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_2dbf83450b655fa5).

  <a id="reading-method-capi_2dbf83450b655fa5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `q`, `ori` | Кватернион поворота `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Трёхкомпонентные векторы: вращаемый вектор, исходное/целевое направление, направление вверх, положение камеры, центр или ось поворота. |
| `m`, `model` | Матрица преобразования 4 × 4. Формы вращения без отдельного назначения меняют переданную матрицу. |
| `angle` | Угол поворота в радианах. |
| `dest`, `r` | Результирующий вектор, кватернион или матрица соответствующего типа. |

- [`math.linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28581)

  возвращает угол кватерниона

  **Форма вызова [`glm_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28581):**

  ```lm2
  math.linear\cglm\quat_angle(input_q)
  ```

  <a id="worked-capi_10e69ae1930261cc"></a>
  **Пример на LMX · `glm_quat_angle`**

  Кватернион q задаёт поворот камеры на четверть оборота. Выразим угол в градусах.

  ```lm2
  float:
      radians := math.linear\cglm\quat_angle(q), degrees := radians * 57.29578
  ```

  Из 1,57 радиана получим примерно 90°.

  **Реализация в заголовке:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-420) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555)

  Источник: [quat.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-413) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555) · [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-420) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10e69ae1930261cc).

  <a id="reading-method-capi_10e69ae1930261cc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23551)

  ось кватерниона

  **Форма вызова [`glm_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23551):**

  ```lm2
  math.linear\cglm\quat_axis(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-437) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526)

  Источник: [quat.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-429) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526) · [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-437) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b1101405642b4ec).

  <a id="reading-method-capi_5b1101405642b4ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L21627)

  создает кватернион вращения взгляда

  **Форма вызова [`glm_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21627):**

  ```lm2
  math.linear\cglm\quat_for(input_dir input_up input_dest)
  ```

  **Реализация в заголовке:** [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-819) · [LMX adapter: math.lm2:21612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21612)

  Источник: [quat.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-810) · [LMX adapter: math.lm2:21612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21612) · [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-819) · [LMX adapter: math.lm2:21612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21612)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_585c336c1b7c3470).

  <a id="reading-method-capi_585c336c1b7c3470"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21555)

  создает кватернион вращения взгляда, используя позиции источника и назначения. Суффикс p обозначает позицию

  **Форма вызова [`glm_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21555):**

  ```lm2
  math.linear\cglm\quat_forp(input_from input_to input_up input_dest)
  ```

  **Реализация в заголовке:** [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-844) · [LMX adapter: math.lm2:21538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21538)

  Источник: [quat.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-833) · [LMX adapter: math.lm2:21538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21538) · [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-844) · [LMX adapter: math.lm2:21538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21538)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_657527918721db07).

  <a id="reading-method-capi_657527918721db07"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21608)

  вычислить вращающий вектор кватерниона A в вектор B

  **Форма вызова [`glm_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21608):**

  ```lm2
  math.linear\cglm\quat_from_vecs(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-205) · [LMX adapter: math.lm2:21593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21593)

  Источник: [quat.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-196) · [LMX adapter: math.lm2:21593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21593) · [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-205) · [LMX adapter: math.lm2:21593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21593)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ec9f48341c9cbba).

  <a id="reading-method-capi_4ec9f48341c9cbba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L21815)

  создает матрицу вида, используя кватернион в качестве ориентации камеры

  **Форма вызова [`glm_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21815):**

  ```lm2
  math.linear\cglm\quat_look(input_eye input_ori input_dest)
  ```

  **Реализация в заголовке:** [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-801) · [LMX adapter: math.lm2:21799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21799)

  Источник: [quat.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-792) · [LMX adapter: math.lm2:21799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21799) · [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-801) · [LMX adapter: math.lm2:21799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21799)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c53974077fff667).

  <a id="reading-method-capi_3c53974077fff667"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18110)

  повернуть существующую матрицу преобразования, используя кватернион

  **Форма вызова [`glm_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18110):**

  ```lm2
  math.linear\cglm\quat_rotate(input_m input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-887) · [LMX adapter: math.lm2:18094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18094)

  Источник: [quat.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-878) · [LMX adapter: math.lm2:18094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18094) · [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-887) · [LMX adapter: math.lm2:18094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18094)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd7705aee67b41d4).

  <a id="reading-method-capi_cd7705aee67b41d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18131)

  повернуть существующую матрицу преобразования, используя кватернион в точке поворота

  **Форма вызова [`glm_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18131):**

  ```lm2
  math.linear\cglm\quat_rotate_at(input_m input_q input_pivot)
  ```

  **Реализация в заголовке:** [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-902) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18115)

  Источник: [quat.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-893) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18115) · [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-902) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_466734ad535f41f4).

  <a id="reading-method-capi_466734ad535f41f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18139)

  повернуть матрицу преобразования NEW, используя кватернион в точке поворота

  **Форма вызова [`glm_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18139):**

  ```lm2
  math.linear\cglm\quat_rotate_atm(input_m input_q input_pivot)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это создает матрицу вращения, предполагается, что у вас нет матрицы

  это должно работать быстрее, чем glm_quat_rotate_at, поскольку уменьшает один glm_translate.

  </details>

  **Реализация в заголовке:** [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-926) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18115)

  Источник: [quat.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-912) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18115) · [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-926) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd9662f95e768749).

  <a id="reading-method-capi_dd9662f95e768749"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23589)

  повернуть вектор, используя кватернион

  **Форма вызова [`glm_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23589):**

  ```lm2
  math.linear\cglm\quat_rotatev(input_q input_v input_dest)
  ```

  **Реализация в заголовке:** [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-859) · [LMX adapter: math.lm2:23581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23581)

  Источник: [quat.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-850) · [LMX adapter: math.lm2:23581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23581) · [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-859) · [LMX adapter: math.lm2:23581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23581)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31cdce01698188c0).

  <a id="reading-method-capi_31cdce01698188c0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28560)

  **Форма вызова [`glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28560):**

  ```lm2
  math.linear\cglm\glmc_quat_angle(input_q)
  ```

  **Реализация C:** [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-127)

  Источник: [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-94) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28555) · [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c23ae2ce134b9cf0).

  <a id="reading-method-capi_c23ae2ce134b9cf0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23532)

  **Форма вызова [`glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23532):**

  ```lm2
  math.linear\cglm\glmc_quat_axis(input_q input_dest)
  ```

  **Реализация C:** [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-133)

  Источник: [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-98) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23526) · [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_578cb843d346c7e1).

  <a id="reading-method-capi_578cb843d346c7e1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21619)

  **Форма вызова [`glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21619):**

  ```lm2
  math.linear\cglm\glmc_quat_for(input_dir input_up input_dest)
  ```

  **Реализация C:** [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-205)

  Источник: [quat.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-146) · [LMX adapter: math.lm2:21612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21612) · [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_94f9f399fa7c423a).

  <a id="reading-method-capi_94f9f399fa7c423a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21546)

  **Форма вызова [`glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21546):**

  ```lm2
  math.linear\cglm\glmc_quat_forp(input_from input_to input_up input_dest)
  ```

  **Реализация C:** [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-211)

  Источник: [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-150) · [LMX adapter: math.lm2:21538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21538) · [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1559d8899d2cbcc7).

  <a id="reading-method-capi_1559d8899d2cbcc7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21600)

  **Форма вызова [`glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21600):**

  ```lm2
  math.linear\cglm\glmc_quat_from_vecs(input_a input_b input_dest)
  ```

  **Реализация C:** [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-49)

  Источник: [quat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-42) · [LMX adapter: math.lm2:21593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21593) · [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_780828be1cb63c52).

  <a id="reading-method-capi_780828be1cb63c52"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21807)

  **Форма вызова [`glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21807):**

  ```lm2
  math.linear\cglm\glmc_quat_look(input_eye input_ori input_dest)
  ```

  **Реализация C:** [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-199)

  Источник: [quat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-142) · [LMX adapter: math.lm2:21799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21799) · [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8aa65687e03d5422).

  <a id="reading-method-capi_8aa65687e03d5422"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18102)

  **Форма вызова [`glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18102):**

  ```lm2
  math.linear\cglm\glmc_quat_rotate(input_m input_q input_dest)
  ```

  **Реализация C:** [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-223)

  Источник: [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-158) · [LMX adapter: math.lm2:18094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18094) · [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8baba662a421076b).

  <a id="reading-method-capi_8baba662a421076b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18151)

  **Форма вызова [`glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18151):**

  ```lm2
  math.linear\cglm\glmc_quat_rotate_at(input_model input_q input_pivot)
  ```

  **Реализация C:** [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-229)

  Источник: [quat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-162) · [LMX adapter: math.lm2:18143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18143) · [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0907491eb2746e92).

  <a id="reading-method-capi_0907491eb2746e92"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18123)

  **Форма вызова [`glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18123):**

  ```lm2
  math.linear\cglm\glmc_quat_rotate_atm(input_m input_q input_pivot)
  ```

  **Реализация C:** [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-235)

  Источник: [quat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-166) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18115) · [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10d7f82c6a8b353a).

  <a id="reading-method-capi_10d7f82c6a8b353a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23577)

  **Форма вызова [`glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23577):**

  ```lm2
  math.linear\cglm\glmc_quat_rotatev(input_from input_to input_dest)
  ```

  **Реализация C:** [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-217)

  Источник: [quat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-154) · [LMX adapter: math.lm2:23570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23570) · [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dc8211c35554a622).

  <a id="reading-method-capi_dc8211c35554a622"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28685)

  **Форма вызова [`glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28685):**

  ```lm2
  math.linear\cglm\glms_quat_angle(input_q)
  ```

  **Реализация в заголовке:** [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-298) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680)

  Источник: [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-298) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680) · [quat.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-294) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45f563228e041e6d).

  <a id="reading-method-capi_45f563228e041e6d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L28734)

  **Форма вызова [`glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L28734):**

  ```lm2
  math.linear\cglm\glms_quat_axis(input_q)
  ```

  **Реализация в заголовке:** [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-310) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28729)

  Источник: [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-310) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28729) · [quat.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-305) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28729)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a3c25b1519c09f9).

  <a id="reading-method-capi_2a3c25b1519c09f9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L26686)

  **Форма вызова [`glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L26686):**

  ```lm2
  math.linear\cglm\glms_quat_for(input_dir input_up)
  ```

  **Реализация в заголовке:** [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-502) · [LMX adapter: math.lm2:26678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26678)

  Источник: [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-502) · [LMX adapter: math.lm2:26678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26678) · [quat.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-496) · [LMX adapter: math.lm2:26678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26678)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e368fc9a602f940).

  <a id="reading-method-capi_5e368fc9a602f940"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L26867)

  **Форма вызова [`glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L26867):**

  ```lm2
  math.linear\cglm\glms_quat_forp(input_from input_to input_up)
  ```

  **Реализация в заголовке:** [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-519) · [LMX adapter: math.lm2:26857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26857)

  Источник: [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-519) · [LMX adapter: math.lm2:26857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26857) · [quat.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-512) · [LMX adapter: math.lm2:26857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26857)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_024d500f3fdf7e04).

  <a id="reading-method-capi_024d500f3fdf7e04"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L26510)

  **Форма вызова [`glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L26510):**

  ```lm2
  math.linear\cglm\glms_quat_from_vecs(input_a input_b)
  ```

  **Реализация в заголовке:** [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-165) · [LMX adapter: math.lm2:26502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26502)

  Источник: [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-165) · [LMX adapter: math.lm2:26502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26502) · [quat.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-159) · [LMX adapter: math.lm2:26502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26502)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_256cb9dc76601d00).

  <a id="reading-method-capi_256cb9dc76601d00"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22463)

  **Форма вызова [`glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22463):**

  ```lm2
  math.linear\cglm\glms_quat_look(input_eye input_ori)
  ```

  **Реализация в заголовке:** [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-487) · [LMX adapter: math.lm2:22455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22455)

  Источник: [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-487) · [LMX adapter: math.lm2:22455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22455) · [quat.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-481) · [LMX adapter: math.lm2:22455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22455)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fded54886c77ad0d).

  <a id="reading-method-capi_fded54886c77ad0d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19047)

  **Форма вызова [`glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19047):**

  ```lm2
  math.linear\cglm\glms_quat_rotate(input_m input_q)
  ```

  **Реализация в заголовке:** [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-549) · [LMX adapter: math.lm2:19038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19038)

  Источник: [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-549) · [LMX adapter: math.lm2:19038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19038) · [quat.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-543) · [LMX adapter: math.lm2:19038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19038)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f5b9d876a89cf2d).

  <a id="reading-method-capi_8f5b9d876a89cf2d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19063)

  **Форма вызова [`glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19063):**

  ```lm2
  math.linear\cglm\glms_quat_rotate_at(input_m input_q input_pivot)
  ```

  **Реализация в заголовке:** [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-563) · [LMX adapter: math.lm2:19052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19052)

  Источник: [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-563) · [LMX adapter: math.lm2:19052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19052) · [quat.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-557) · [LMX adapter: math.lm2:19052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19052)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c769f98810201a91).

  <a id="reading-method-capi_c769f98810201a91"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23722)

  **Форма вызова [`glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23722):**

  ```lm2
  math.linear\cglm\glms_quat_rotate_atm(input_q input_pivot)
  ```

  **Реализация в заголовке:** [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-581) · [LMX adapter: math.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23715)

  Источник: [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-581) · [LMX adapter: math.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23715) · [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-581) · [LMX adapter: math.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23715)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d42269d3fd81992).

  <a id="reading-method-capi_2d42269d3fd81992"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23733)

  **Форма вызова [`glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23733):**

  ```lm2
  math.linear\cglm\glms_quat_rotatev(input_q input_v)
  ```

  **Реализация в заголовке:** [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-534) · [LMX adapter: math.lm2:23726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23726)

  Источник: [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-534) · [LMX adapter: math.lm2:23726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23726) · [quat.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-528) · [LMX adapter: math.lm2:23726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23726)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_908c6d132529def6).

  <a id="reading-method-capi_908c6d132529def6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L32709)

  Единичный кватернион от оси и угла. Ось должна иметь единичную длину и угол в радианах.

  **Форма вызова [`qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L32709):**

  ```lm2
  math.linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
  ```

  **Реализация C:** [fixquat.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-112)

  Источник: [fixquat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-48) · [LMX adapter: math.lm2:32699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32699) · [fixquat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-50) · [LMX adapter: math.lm2:32699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32699)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_46412928403c9f3d).

  <a id="reading-method-capi_46412928403c9f3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L32810)

  Поворот вектора с помощью кватерниона

  **Форма вызова [`qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L32810):**

  ```lm2
  math.linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
  ```

  **Реализация C:** [fixquat.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-142)

  Источник: [fixquat.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-55) · [LMX adapter: math.lm2:32801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32801) · [fixquat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-56) · [LMX adapter: math.lm2:32801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32801)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_adf80ad7aeb7cb19).

  <a id="reading-method-capi_adf80ad7aeb7cb19"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L33368)

  **Форма вызова [`quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L33368):**

  ```lm2
  math.linear\linmath\quat_rotate(input_r input_angle input_axis)
  ```

  **Реализация в заголовке:** [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474) · [LMX adapter: math.lm2:33360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33360)

  Источник: [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474) · [LMX adapter: math.lm2:33360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33360)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6ddda6f6d81b91bc).

  <a id="reading-method-capi_6ddda6f6d81b91bc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-linmath-quaternion-turn"></a>
  **Поворот направления на четверть оборота**

  Повернём направление (1,0,0) на 90° вокруг оси Z. Кватернион — четыре числа, которые совместно описывают пространственный поворот. Создадим его из единичной оси и угла π/2 радиан, затем применим к направлению.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathQuaternionTurn:
      return: int
      run:
          math.linear\linmath\vec3:
              axis := [0.0, 0.0, 1.0]
              direction := [1.0, 0.0, 0.0]
              turned := [0.0, 0.0, 0.0]
          rotation :math.linear\linmath\quat [0.0, 0.0, 0.0, 1.0]
          math.linear\linmath\quat_rotate(rotation 1.5707963267948966 axis)
          math.linear\quat_mul_vec3(turned rotation direction)
          standard.assert(math.fabs(turned[0]) < 1e-6)
          standard.assert(math.fabs(turned[1] - 1.0) < 1e-6)
          standard.assert(math.fabs(turned[2]) < 1e-6)
          standard.puts("turned direction = (0, 1, 0)")
          return: 0
  ```

  Направление становится (0,1,0) с учётом округления чисел float. Исходный вектор хранится отдельно от результата.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-quaternion-turn.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-quaternion-turn.lm3&lang=ru&ref=main#line-1)

<a id="family-construction"></a>
### Создание и представление

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w` | Компоненты кватерниона: векторная часть `x, y, z`, действительная часть `w`. |
| `q`, `src`, `dest` | Исходный кватернион и назначение при копировании; `identity` записывает единичный кватернион. |
| `count` | Число кватернионов в массиве для `identity_array`. |

- [`math.linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28537)

  скопировать кватернион в другой

  **Форма вызова [`glm_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28537):**

  ```lm2
  math.linear\cglm\quat_copy(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-192) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500)

  Источник: [quat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-184) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500) · [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-192) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5871231e110cde7a).

  <a id="reading-method-capi_5871231e110cde7a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28618)

  придает значение идентичности

  **Форма вызова [`glm_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28618):**

  ```lm2
  math.linear\cglm\quat_identity(input_q)
  ```

  <a id="worked-capi_17358ef8cfa21d14"></a>
  **Пример на LMX · `glm_quat_identity`**

  Посчитаем вызовы `quat_identity` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math.linear\cglm\quat_identity(q)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-101) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28603)

  Источник: [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-94) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28603) · [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-101) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28603)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17358ef8cfa21d14).

  <a id="reading-method-capi_17358ef8cfa21d14"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23521)

  создать кватернион идентификации каждого элемента данного array кватернионов

  **Форма вызова [`glm_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23521):**

  ```lm2
  math.linear\cglm\quat_identity_array(input_q input_count)
  ```

  **Реализация в заголовке:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-116) · [LMX adapter: math.lm2:23508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23508)

  Источник: [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-106) · [LMX adapter: math.lm2:23508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23508) · [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-116) · [LMX adapter: math.lm2:23508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23508)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7fab8163e303aa5).

  <a id="reading-method-capi_c7fab8163e303aa5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L23420)

  инициализирует кватернион с необработанными значениями

  **Форма вызова [`glm_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23420):**

  ```lm2
  math.linear\cglm\quat_init(input_q input_x input_y input_z input_w)
  ```

  **Реализация в заголовке:** [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-136) · [LMX adapter: math.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23401)

  Источник: [quat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-125) · [LMX adapter: math.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23401) · [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-136) · [LMX adapter: math.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c30aded8ecd0e27a).

  <a id="reading-method-capi_c30aded8ecd0e27a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L13033)

  Создать кватернион из pointer

  **Форма вызова [`glm_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13033):**

  ```lm2
  math.linear\cglm\quat_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-944) · [LMX adapter: math.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13020)

  Источник: [quat.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-936) · [LMX adapter: math.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13020) · [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-944) · [LMX adapter: math.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13020)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_55a1cd74b3cf1c10).

  <a id="reading-method-capi_55a1cd74b3cf1c10"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28511)

  **Форма вызова [`glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28511):**

  ```lm2
  math.linear\cglm\glmc_quat_copy(input_q input_dest)
  ```

  **Реализация C:** [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-43)

  Источник: [quat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-38) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28500) · [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6f07ab51703caed).

  <a id="reading-method-capi_e6f07ab51703caed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28607)

  **Форма вызова [`glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28607):**

  ```lm2
  math.linear\cglm\glmc_quat_identity(input_q)
  ```

  **Реализация C:** [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-13)

  Источник: [quat.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-18) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28603) · [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40dfe408a41be291).

  <a id="reading-method-capi_40dfe408a41be291"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23514)

  **Форма вызова [`glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23514):**

  ```lm2
  math.linear\cglm\glmc_quat_identity_array(input_q input_count)
  ```

  **Реализация C:** [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-19)

  Источник: [quat.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-22) · [LMX adapter: math.lm2:23508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23508) · [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4719f70e81633690).

  <a id="reading-method-capi_4719f70e81633690"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23410)

  **Форма вызова [`glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23410):**

  ```lm2
  math.linear\cglm\glmc_quat_init(input_q input_x input_y input_z input_w)
  ```

  **Реализация C:** [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-25)

  Источник: [quat.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-26) · [LMX adapter: math.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23401) · [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2dc97e5497c0afca).

  <a id="reading-method-capi_2dc97e5497c0afca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13026)

  **Форма вызова [`glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13026):**

  ```lm2
  math.linear\cglm\glmc_quat_make(input_src input_dest)
  ```

  **Реализация C:** [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-241)

  Источник: [quat.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-170) · [LMX adapter: math.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13020) · [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6dc85711a5405cb1).

  <a id="reading-method-capi_6dc85711a5405cb1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L23954)

  **Форма вызова [`glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L23954):**

  ```lm2
  math.linear\cglm\glms_quat_identity()
  ```

  **Реализация в заголовке:** [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-82) · [LMX adapter: math.lm2:23949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23949)

  Источник: [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-82) · [LMX adapter: math.lm2:23949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23949)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_197ffcbf357d855a).

  <a id="reading-method-capi_197ffcbf357d855a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23710)

  **Форма вызова [`glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23710):**

  ```lm2
  math.linear\cglm\glms_quat_identity_array(input_q input_count)
  ```

  **Реализация в заголовке:** [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-98) · [LMX adapter: math.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23702)

  Источник: [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-98) · [LMX adapter: math.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23702) · [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-94) · [LMX adapter: math.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23702)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_401b4032e2dfb0ed).

  <a id="reading-method-capi_401b4032e2dfb0ed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L9788)

  **Форма вызова [`glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L9788):**

  ```lm2
  math.linear\cglm\glms_quat_init(input_x input_y input_z input_w)
  ```

  **Реализация в заголовке:** [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-118) · [LMX adapter: math.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9776)

  Источник: [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-118) · [LMX adapter: math.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9776) · [quat.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-113) · [LMX adapter: math.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9776)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccee383e4a9bed80).

  <a id="reading-method-capi_ccee383e4a9bed80"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L8787)

  **Форма вызова [`glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L8787):**

  ```lm2
  math.linear\cglm\glms_quat_make(input_src)
  ```

  **Реализация в заголовке:** [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-595) · [LMX adapter: math.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8781)

  Источник: [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-595) · [LMX adapter: math.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8781) · [quat.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-590) · [LMX adapter: math.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8781)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b4e118fccd6a7ca6).

  <a id="reading-method-capi_b4e118fccd6a7ca6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L33694)

  **Форма вызова [`quat_identity`](../../docs/core_catalog/bindings/math.lm2#L33694):**

  ```lm2
  math.linear\linmath\quat_identity(input_q)
  ```

  **Реализация в заголовке:** [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449) · [LMX adapter: math.lm2:33690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33690)

  Источник: [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449) · [LMX adapter: math.lm2:33690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33690)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8bcc1fee37f014fc).

  <a id="reading-method-capi_8bcc1fee37f014fc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `q`, `r` | Два кватерниона, между которыми выполняется интерполяция. |
| `t` | Параметр интерполяции: 0 соответствует первому, 1 — второму кватерниону. |
| `dest` | Результат интерполяции; `glms_*` возвращает его значением. |

- [`math.linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23620)

  интерполирует между двумя кватернионами, используя линейную интерполяцию (LERP)

  **Форма вызова [`glm_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23620):**

  ```lm2
  math.linear\cglm\quat_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-659) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  Источник: [quat.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-648) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594) · [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-659) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fde879c02479b968).

  <a id="reading-method-capi_fde879c02479b968"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23629)

  интерполирует между двумя кватернионами, используя линейную интерполяцию (LERP)

  **Форма вызова [`glm_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23629):**

  ```lm2
  math.linear\cglm\quat_lerpc(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-674) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  Источник: [quat.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-663) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594) · [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-674) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4a32d13c23b79a8).

  <a id="reading-method-capi_e4a32d13c23b79a8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23639)

  интерполирует между двумя кватернионами, выбирая кратчайший путь вращения, используя нормализованную линейную интерполяцию (NLERP)

  **Форма вызова [`glm_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23639):**

  ```lm2
  math.linear\cglm\quat_nlerp(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-690) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  Источник: [quat.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-678) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594) · [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-690) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc1041796f792580).

  <a id="reading-method-capi_fc1041796f792580"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23648)

  интерполирует между двумя кватернионами, используя сферическую линейную интерполяцию (SLERP)

  **Форма вызова [`glm_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23648):**

  ```lm2
  math.linear\cglm\quat_slerp(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-712) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  Источник: [quat.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-701) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594) · [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-712) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c311331999ed46f4).

  <a id="reading-method-capi_c311331999ed46f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23657)

  интерполирует между двумя кватернионами, используя сферическую линейную интерполяцию (SLERP) и всегда выбирает длинный путь

  **Форма вызова [`glm_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23657):**

  ```lm2
  math.linear\cglm\quat_slerp_longest(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-757) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  Источник: [quat.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-746) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594) · [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-757) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1cd2cdfb547532ca).

  <a id="reading-method-capi_1cd2cdfb547532ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23603)

  **Форма вызова [`glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23603):**

  ```lm2
  math.linear\cglm\glmc_quat_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-169)

  Источник: [quat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-122) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594) · [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa0ec3ebea31c458).

  <a id="reading-method-capi_fa0ec3ebea31c458"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23611)

  **Форма вызова [`glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23611):**

  ```lm2
  math.linear\cglm\glmc_quat_lerpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-175)

  Источник: [quat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-126) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23594) · [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d350a94e75f00742).

  <a id="reading-method-capi_d350a94e75f00742"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23670)

  **Форма вызова [`glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23670):**

  ```lm2
  math.linear\cglm\glmc_quat_nlerp(input_q input_r input_t input_dest)
  ```

  **Реализация C:** [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-181)

  Источник: [quat.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-130) · [LMX adapter: math.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23661) · [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9463e80fb690d993).

  <a id="reading-method-capi_9463e80fb690d993"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23678)

  **Форма вызова [`glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23678):**

  ```lm2
  math.linear\cglm\glmc_quat_slerp(input_q input_r input_t input_dest)
  ```

  **Реализация C:** [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-187)

  Источник: [quat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-134) · [LMX adapter: math.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23661) · [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2e414bb6d13c8ca).

  <a id="reading-method-capi_f2e414bb6d13c8ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23686)

  **Форма вызова [`glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23686):**

  ```lm2
  math.linear\cglm\glmc_quat_slerp_longest(input_q input_r input_t input_dest)
  ```

  **Реализация C:** [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-193)

  Источник: [quat.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-138) · [LMX adapter: math.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23661) · [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4be63a38e6e90f44).

  <a id="reading-method-capi_4be63a38e6e90f44"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23746)

  **Форма вызова [`glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23746):**

  ```lm2
  math.linear\cglm\glms_quat_lerp(input_from input_to input_t)
  ```

  <a id="worked-capi_71b3229d8e8a0452"></a>
  **Пример на LMX · `glms_quat_lerp`**

  Соберём входные данные для `glms_quat_lerp` в одном описании метода.

  ```lm2
  ReadGlmsQuatLerp:
      from :math.linear\cglm\versors
      to :math.linear\cglm\versors
      t :float
      return: math.linear\cglm\versors
      run:
          return: math.linear\cglm\glms_quat_lerp(from to t)
  ```

  При вызове `run` получим значение типа `versors`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-403) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  Источник: [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-403) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738) · [quat.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-396) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_71b3229d8e8a0452).

  <a id="reading-method-capi_71b3229d8e8a0452"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23754)

  **Форма вызова [`glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23754):**

  ```lm2
  math.linear\cglm\glms_quat_lerpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-420) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  Источник: [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-420) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738) · [quat.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-413) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2261fd39ba081ea4).

  <a id="reading-method-capi_2261fd39ba081ea4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23764)

  **Форма вызова [`glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23764):**

  ```lm2
  math.linear\cglm\glms_quat_nlerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-438) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  Источник: [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-438) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738) · [quat.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-431) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8d76681b9dcc9ec).

  <a id="reading-method-capi_e8d76681b9dcc9ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23772)

  **Форма вызова [`glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23772):**

  ```lm2
  math.linear\cglm\glms_quat_slerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-455) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  Источник: [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-455) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738) · [quat.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-448) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc561607a833b8f6).

  <a id="reading-method-capi_bc561607a833b8f6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23780)

  **Форма вызова [`glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23780):**

  ```lm2
  math.linear\cglm\glms_quat_slerp_longest(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-472) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  Источник: [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-472) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738) · [quat.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-465) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23738)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7732a902f407a53b).

  <a id="reading-method-capi_7732a902f407a53b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
